#!/usr/bin/env python3
"""Validate, package, and inspect CloudLibraryV1 template collections."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from typing import Any

SCHEMA_VERSION = 1
MAX_ITEMS = 1000
MAX_ASSETS = 24
MAX_MEDIA_BYTES = 8 * 1024 * 1024
MAX_TOTAL_ASSETS_BYTES = 48 * 1024 * 1024
MAX_ITEM_BYTES = 2 * 1024 * 1024
MAX_INDEX_BYTES = 2 * 1024 * 1024
ALLOWED_MIMES = {"image/webp", "image/png", "image/jpeg"}
EXT_TO_MIME = {
    ".webp": "image/webp",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
}
MEDIA_PROP_KEYS = frozenset({
    "image",
    "images",
    "bg_image",
    "avatar",
    "logo",
    "logo_inverse",
    "poster",
    "media",
    "media_id",
})
FORBIDDEN_CLOUD_BLOCKS = frozenset({
    "core/pattern-ref",
    "core/contact-form",
    "core/template-part",
    "core/entry-title",
    "core/entry-featured-image",
    "core/entry-meta",
    "core/entry-excerpt",
    "core/entry-terms",
    "core/entry-field",
    "core/entry-content",
    "core/entry-author-box",
    "core/entry-prev-next",
    "core/entry-related",
    "core/archive-loop",
    "core/archive-title",
    "core/archive-pagination",
    "core/taxonomy-filter",
    "core/search-results",
    "core/search-title",
    "core/menu",
    "core/site-brand",
    "core/video",
    "core/html",
    "core/toc",
    "core/breadcrumbs",
    "core/language-switcher",
    "core/archive-description",
    "core/archive-featured-image",
    "core/entry-nav",
    "core/search-form",
})

KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
BLOCK_ID_RE = re.compile(r"^[a-z0-9-]+/[a-z0-9-]+$")
ASSET_KEY_RE = re.compile(r"^[a-z0-9_-]{1,48}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
SEMVER_RE = re.compile(r"^v?\d+\.\d+\.\d+(?:[-+].+)?$")

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE_DIR = REPO_ROOT / "library"
DEFAULT_FEED_OUT = REPO_ROOT / "dist" / "feed"
DEFAULT_ZIPS_OUT = REPO_ROOT / "dist" / "zips"


def valid_slug(value: Any, max_len: int = 64) -> bool:
    return isinstance(value, str) and 1 <= len(value) <= max_len and bool(KEBAB_RE.match(value))


def valid_text_bounded(value: Any, min_chars: int, max_chars: int) -> bool:
    if not isinstance(value, str):
        return False
    count = len(value.strip())
    return min_chars <= count <= max_chars and not any(ord(c) < 32 or ord(c) == 127 for c in value)


def safe_rel_path(source_dir: Path, rel: str) -> Path:
    if not isinstance(rel, str) or not rel or rel.startswith("/") or "\\" in rel or ".." in rel.split("/"):
        raise ValueError(f"Unsafe relative asset/preview path: {rel!r}")
    root = source_dir.resolve()
    candidate = (root / rel).resolve()
    if root not in candidate.parents:
        raise ValueError(f"Path escapes source directory: {rel!r}")
    if not candidate.is_file():
        raise ValueError(f"Referenced file does not exist: {rel}")
    return candidate


def walk_blocks(blocks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for node in blocks:
        if not isinstance(node, dict):
            raise ValueError("Block node must be a JSON object.")
        out.append(node)
        children = node.get("children", [])
        if children is not None:
            if not isinstance(children, list):
                raise ValueError("Block children must be a JSON array.")
            out.extend(walk_blocks(children))
    return out


def scan_props(val: Any, prop_key: str, declared: set[str], used: set[str], block_id: str) -> None:
    if isinstance(val, str):
        if val.startswith("$media:"):
            key = val[len("$media:") :]
            if not ASSET_KEY_RE.match(key):
                raise ValueError(f"Invalid asset placeholder key '{key}' in {block_id}.")
            if key not in declared:
                raise ValueError(f"Placeholder '$media:{key}' in {block_id} missing from assets[].")
            used.add(key)
        elif prop_key in MEDIA_PROP_KEYS and SHA256_RE.match(val):
            raise ValueError(f"Leaked local 64-hex media_id '{val}' in {block_id}.{prop_key}.")
    elif isinstance(val, list):
        for item in val:
            scan_props(item, prop_key, declared, used, block_id)
    elif isinstance(val, dict):
        for k, v in val.items():
            scan_props(v, k, declared, used, block_id)


def load_catalog_taxonomy(path: Path, label: str) -> tuple[list[dict[str, Any]], set[str]]:
    if not path.is_file():
        raise ValueError(f"Missing required catalog file: {path}")
    entries = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(entries, list):
        raise ValueError(f"{path.name} must contain a JSON array.")
    keys: set[str] = set()
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError(f"{label} entries must be JSON objects.")
        key = entry.get("key")
        if not valid_slug(key, 48) or key in keys:
            raise ValueError(f"Invalid or duplicate key in {path.name}: {key!r}")
        if not valid_text_bounded(entry.get("label"), 1, 120):
            raise ValueError(f"Invalid label for {label} '{key}'.")
        keys.add(key)
    return entries, keys


def _optional_preview_file(source_dir: Path, rel: str | None, fallback_rel: str) -> tuple[str | None, Path | None]:
    if rel:
        path = safe_rel_path(source_dir, rel)
        size = path.stat().st_size
        if not (0 < size <= MAX_MEDIA_BYTES):
            raise ValueError(f"Preview '{rel}' exceeds size bounds (1B..8MiB).")
        return rel, path
    candidate = source_dir / fallback_rel
    if candidate.is_file() and candidate.stat().st_size <= MAX_MEDIA_BYTES:
        return fallback_rel, candidate.resolve()
    return None, None


def validate_and_collect(source_dir: Path, *, allow_empty: bool = False) -> dict[str, Any]:
    cats, cat_keys = load_catalog_taxonomy(source_dir / "categories.json", "category")
    cols, col_keys = load_catalog_taxonomy(source_dir / "collections.json", "collection")

    items_dir = source_dir / "items"
    item_files = sorted(p for p in items_dir.glob("*.json") if not p.name.startswith(".")) if items_dir.is_dir() else []
    if not item_files:
        if not allow_empty:
            raise ValueError(f"No template packages found in {items_dir}.")
        empty_index = {
            "schema_version": SCHEMA_VERSION,
            "generated_at": "2026-12-07T00:00:00Z",
            "categories": cats,
            "collections": cols,
            "items": [],
        }
        return {"index": empty_index, "bundles": {}, "copy_files": {}}

    if len(item_files) > MAX_ITEMS:
        raise ValueError(f"Exceeded max items ({MAX_ITEMS}).")

    seen_slugs: set[str] = set()
    index_items: list[dict[str, Any]] = []
    copy_files: dict[str, Path] = {}
    bundles: dict[str, dict[str, Any]] = {}
    generated_at = "2026-12-07T00:00:00Z"

    for item_path in item_files:
        raw_bytes = item_path.read_bytes()
        if len(raw_bytes) > MAX_ITEM_BYTES:
            raise ValueError(f"{item_path.name}: exceeds 2 MiB package limit.")
        raw = json.loads(raw_bytes.decode("utf-8"))
        if raw.get("schema_version") != SCHEMA_VERSION:
            raise ValueError(f"{item_path.name}: invalid schema_version.")

        slug = raw.get("slug")
        if not valid_slug(slug, 64) or item_path.stem != slug or slug in seen_slugs:
            raise ValueError(f"{item_path.name}: invalid or duplicate slug.")
        seen_slugs.add(slug)

        if not valid_text_bounded(raw.get("title"), 1, 200):
            raise ValueError(f"{slug}: invalid title.")
        kind = raw.get("kind")
        if kind not in ("section", "page"):
            raise ValueError(f"{slug}: kind must be 'section' or 'page'.")
        category = raw.get("category")
        if category not in cat_keys:
            raise ValueError(f"{slug}: unknown category '{category}'.")
        collection = raw.get("collection")
        if collection is not None and collection not in col_keys:
            raise ValueError(f"{slug}: unknown collection '{collection}'.")

        tags = raw.get("tags", [])
        if not isinstance(tags, list) or len(tags) > 12 or any(not isinstance(t, str) or not t.strip() for t in tags):
            raise ValueError(f"{slug}: tags must be a list of <= 12 non-empty strings.")
        desc = raw.get("description")
        if desc is not None and (not isinstance(desc, str) or len(desc) > 500):
            raise ValueError(f"{slug}: description exceeds 500 chars.")
        min_cms_version = raw.get("min_cms_version")
        if min_cms_version is not None and (not isinstance(min_cms_version, str) or not SEMVER_RE.match(min_cms_version.strip())):
            raise ValueError(f"{slug}: invalid min_cms_version '{min_cms_version}'.")

        doc = raw.get("document")
        if not isinstance(doc, dict) or doc.get("schema_version") != 1:
            raise ValueError(f"{slug}: document must declare schema_version 1.")
        blocks = doc.get("blocks")
        if not isinstance(blocks, list) or not blocks:
            raise ValueError(f"{slug}: document must contain non-empty blocks[].")

        assets = raw.get("assets", [])
        if not isinstance(assets, list) or len(assets) > MAX_ASSETS:
            raise ValueError(f"{slug}: assets[] must be a list with <= {MAX_ASSETS} items.")

        declared_keys: set[str] = set()
        item_files_map: dict[str, Path] = {}
        total_asset_bytes = 0
        for asset in assets:
            if not isinstance(asset, dict):
                raise ValueError(f"{slug}: asset entries must be JSON objects.")
            key = asset.get("key")
            if not isinstance(key, str) or not ASSET_KEY_RE.match(key) or key in declared_keys:
                raise ValueError(f"{slug}: invalid or duplicate asset key '{key}'.")
            declared_keys.add(key)
            mime = asset.get("mime_type")
            if mime not in ALLOWED_MIMES:
                raise ValueError(f"{slug}: unsupported mime_type '{mime}'.")
            asset_file = safe_rel_path(source_dir, asset.get("url", ""))
            asset_bytes = asset_file.read_bytes()
            if not (0 < len(asset_bytes) <= MAX_MEDIA_BYTES):
                raise ValueError(f"{slug}: asset '{asset.get('url')}' out of size bounds.")
            total_asset_bytes += len(asset_bytes)
            if total_asset_bytes > MAX_TOTAL_ASSETS_BYTES:
                raise ValueError(f"{slug}: total assets exceed 48 MiB.")
            if asset.get("sha256") != hashlib.sha256(asset_bytes).hexdigest():
                raise ValueError(f"{slug}: sha256 mismatch for asset '{asset['url']}'.")
            copy_files[asset["url"]] = asset_file
            item_files_map[asset["url"]] = asset_file

        used_keys: set[str] = set()
        all_nodes = walk_blocks(blocks)
        required_blocks: set[str] = set()
        for node in all_nodes:
            block_id = node.get("block_id")
            if not isinstance(block_id, str) or not BLOCK_ID_RE.match(block_id) or not block_id.startswith("core/"):
                raise ValueError(f"{slug}: non-core block '{block_id}' is not portable.")
            if block_id in FORBIDDEN_CLOUD_BLOCKS or (block_id == "core/list" and kind != "page"):
                raise ValueError(f"{slug}: forbidden block '{block_id}' for kind='{kind}'.")
            required_blocks.add(block_id)
            props = node.get("props") or {}
            if not isinstance(props, dict):
                raise ValueError(f"{slug}: props in {block_id} must be object.")
            for k, v in props.items():
                scan_props(v, k, declared_keys, used_keys, block_id)

        unused = declared_keys - used_keys
        if unused:
            raise ValueError(f"{slug}: unused declared assets {sorted(unused)}.")

        explicit_desk = raw.get("preview_url")
        explicit_mob = raw.get("mobile_preview_url")
        desk_rel, desk_path = _optional_preview_file(source_dir, explicit_desk, f"previews/{slug}.webp")
        mob_rel, mob_path = _optional_preview_file(source_dir, explicit_mob, f"previews/{slug}-mobile.webp")
        if explicit_desk and desk_path:
            copy_files[explicit_desk] = desk_path
        if explicit_mob and mob_path:
            copy_files[explicit_mob] = mob_path
        if desk_rel and desk_path:
            item_files_map[desk_rel] = desk_path
        if mob_rel and mob_path:
            item_files_map[mob_rel] = mob_path

        package_payload = {
            "schema_version": SCHEMA_VERSION,
            "slug": slug,
            "title": raw["title"],
            "kind": kind,
            "category": category,
            "collection": collection,
            "description": desc,
            "min_cms_version": min_cms_version,
            "assets": assets,
            "document": doc,
        }
        pkg_bytes = (json.dumps(package_payload, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        if len(pkg_bytes) > MAX_ITEM_BYTES:
            raise ValueError(f"{slug}: normalized package JSON exceeds 2 MiB.")

        updated_at = raw.get("updated_at")
        if isinstance(updated_at, str) and updated_at > generated_at:
            generated_at = updated_at

        catalog_item = {
            "slug": slug,
            "title": raw["title"],
            "kind": kind,
            "category": category,
            "collection": collection,
            "tags": tags,
            "description": desc,
            "preview_url": desk_rel if explicit_desk or desk_path else None,
            "mobile_preview_url": mob_rel if explicit_mob or mob_path else None,
            "item_url": f"items/{slug}.json",
            "block_count": len(all_nodes),
            "required_blocks": sorted(required_blocks),
            "min_cms_version": min_cms_version,
            "content_sha256": hashlib.sha256(pkg_bytes).hexdigest(),
            "updated_at": updated_at,
        }
        index_items.append(catalog_item)
        bundles[slug] = {
            "pkg_bytes": pkg_bytes,
            "catalog_item": catalog_item,
            "files": item_files_map,
        }

    index_obj = {
        "schema_version": SCHEMA_VERSION,
        "generated_at": generated_at,
        "categories": cats,
        "collections": cols,
        "items": index_items,
    }
    index_bytes = (json.dumps(index_obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    if len(index_bytes) > MAX_INDEX_BYTES:
        raise ValueError("Generated index.json exceeds 2 MiB.")
    return {"index": index_obj, "index_bytes": index_bytes, "bundles": bundles, "copy_files": copy_files}


def cmd_check(args: argparse.Namespace) -> int:
    source_dir = args.source_dir.resolve()
    result = validate_and_collect(source_dir, allow_empty=args.allow_empty)
    items = result["index"]["items"]
    cats = len(result["index"]["categories"])
    cols = len(result["index"]["collections"])
    if not items:
        print(f"PASS check cloud-library (empty): {cats} categories, {cols} collections, 0 items")
        return 0

    upstream_cli = REPO_ROOT.parent / "opendash-cms" / "cms" / "scripts" / "build-cloud-library.py"
    if upstream_cli.is_file() and not args.skip_upstream:
        subprocess.run(
            [sys.executable, str(upstream_cli), "--source-dir", str(source_dir), "--check"],
            check=True,
        )
    print(f"PASS check cloud-library: {len(items)} items, {cats} categories, {cols} collections")
    return 0


def cmd_build(args: argparse.Namespace) -> int:
    result = validate_and_collect(args.source_dir.resolve(), allow_empty=False)
    out_dir = args.out.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "index.json").write_bytes(result["index_bytes"])
    for slug, bundle in result["bundles"].items():
        dest = out_dir / "items" / f"{slug}.json"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(bundle["pkg_bytes"])
    for rel, src in result["copy_files"].items():
        dest = out_dir / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
    print(f"Built static CloudLibraryV1 feed in {out_dir} ({len(result['bundles'])} templates)")
    return 0


def cmd_pack_zip(args: argparse.Namespace) -> int:
    if not args.all and not args.slugs:
        raise ValueError("Specify one or more template slugs or pass --all.")
    result = validate_and_collect(args.source_dir.resolve(), allow_empty=False)
    bundles = result["bundles"]
    selected = sorted(bundles) if args.all else args.slugs
    unknown = [s for s in selected if s not in bundles]
    if unknown:
        raise ValueError(f"Unknown template slug(s): {', '.join(unknown)}")

    out_dir = args.out.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    for slug in selected:
        bundle = bundles[slug]
        zip_path = out_dir / f"{slug}.zip"
        item_meta_bytes = (json.dumps(bundle["catalog_item"], ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            zf.writestr(f"items/{slug}.json", bundle["pkg_bytes"])
            zf.writestr("item.json", item_meta_bytes)
            for rel, src_path in sorted(bundle["files"].items()):
                zf.write(src_path, rel)
        print(f"Packed {zip_path} ({zip_path.stat().st_size} bytes)")
    return 0


def cmd_asset_entry(args: argparse.Namespace) -> int:
    source_root = args.source_dir.resolve()
    asset_path = args.file.resolve()
    if not asset_path.is_file():
        raise ValueError(f"Asset file not found: {asset_path}")
    if source_root not in asset_path.parents:
        raise ValueError(f"Asset file must live inside {source_root} (e.g. {source_root / 'assets'}).")

    mime = EXT_TO_MIME.get(asset_path.suffix.lower())
    if mime not in ALLOWED_MIMES:
        raise ValueError(f"Unsupported extension '{asset_path.suffix}'. Expected .webp, .png, .jpg, or .jpeg.")
    raw = asset_path.read_bytes()
    if not (0 < len(raw) <= MAX_MEDIA_BYTES):
        raise ValueError(f"Asset size ({len(raw)} bytes) outside allowed 1B..8MiB range.")

    key = args.key or re.sub(r"[^a-z0-9_-]+", "_", asset_path.stem.lower()).strip("_-")[:48]
    if not ASSET_KEY_RE.match(key):
        raise ValueError(f"Invalid asset key '{key}'. Expected 1..48 chars of [a-z0-9_-].")

    entry: dict[str, Any] = {
        "key": key,
        "url": asset_path.relative_to(source_root).as_posix(),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "mime_type": mime,
        "filename": asset_path.name,
    }
    if args.title:
        entry["title"] = args.title
    if args.alt:
        entry["alt"] = args.alt
    print(json.dumps(entry, ensure_ascii=False, indent=2))
    return 0


class CloudPackSelfTests(unittest.TestCase):
    """Self-contained validation, build, asset-entry, and Hub ZIP tests."""

    def _seed_library(self, root: Path, *, kind: str = "section", with_preview: bool = False) -> tuple[Path, Path]:
        src = root / "library"
        (src / "items").mkdir(parents=True)
        (src / "assets").mkdir(parents=True)
        (src / "categories.json").write_text(json.dumps([{"key": "hero", "label": "Hero"}]), encoding="utf-8")
        (src / "collections.json").write_text(json.dumps([{"key": "starter", "label": "Starter"}]), encoding="utf-8")
        img_bytes = b"\x89PNG\r\n\x1a\n" + b"0" * 32
        img_path = src / "assets" / "hero.png"
        img_path.write_bytes(img_bytes)
        if with_preview:
            (src / "previews").mkdir(parents=True)
            (src / "previews" / "hero-ok.webp").write_bytes(b"RIFF\x00\x00\x00\x00WEBPVP8 ")

        pkg = {
            "schema_version": 1,
            "slug": "hero-ok",
            "title": "Hero OK",
            "kind": kind,
            "category": "hero",
            "collection": "starter",
            "tags": ["hero", "clean"],
            "description": "Portable hero sample",
            "min_cms_version": "0.1.0",
            "assets": [{
                "key": "hero",
                "url": "assets/hero.png",
                "sha256": hashlib.sha256(img_bytes).hexdigest(),
                "mime_type": "image/png",
                "filename": "hero.png",
            }],
            "document": {
                "schema_version": 1,
                "blocks": [{
                    "id": "s1",
                    "block_id": "core/section",
                    "children": [{"id": "i1", "block_id": "core/image", "props": {"image": "$media:hero"}}],
                }],
            },
        }
        (src / "items" / "hero-ok.json").write_text(json.dumps(pkg), encoding="utf-8")
        return src, img_path

    def test_empty_check_and_full_pipeline(self) -> None:
        with tempfile.TemporaryDirectory(prefix="opendash-tpl-test-") as tmp:
            root = Path(tmp)
            empty_src = root / "empty-lib"
            (empty_src / "items").mkdir(parents=True)
            (empty_src / "categories.json").write_text(json.dumps([{"key": "hero", "label": "Hero"}]), encoding="utf-8")
            (empty_src / "collections.json").write_text(json.dumps([{"key": "core", "label": "Core"}]), encoding="utf-8")
            res_empty = validate_and_collect(empty_src, allow_empty=True)
            self.assertEqual(res_empty["index"]["items"], [])

            src, img_path = self._seed_library(root, kind="page", with_preview=True)
            pkg = json.loads((src / "items" / "hero-ok.json").read_text(encoding="utf-8"))
            pkg["document"]["blocks"].append({"id": "l1", "block_id": "core/list"})
            (src / "items" / "hero-ok.json").write_text(json.dumps(pkg), encoding="utf-8")

            feed_out = root / "dist" / "feed"
            self.assertEqual(cmd_build(argparse.Namespace(source_dir=src, out=feed_out)), 0)
            self.assertTrue((feed_out / "index.json").is_file())
            self.assertTrue((feed_out / "items" / "hero-ok.json").is_file())

            zips_out = root / "dist" / "zips"
            self.assertEqual(cmd_pack_zip(argparse.Namespace(source_dir=src, out=zips_out, all=True, slugs=[])), 0)
            with zipfile.ZipFile(zips_out / "hero-ok.zip", "r") as zf:
                names = set(zf.namelist())
                self.assertIn("items/hero-ok.json", names)
                self.assertIn("item.json", names)
                self.assertIn("assets/hero.png", names)
                self.assertIn("previews/hero-ok.webp", names)
                item_meta = json.loads(zf.read("item.json").decode("utf-8"))
                self.assertEqual(item_meta["tags"], ["hero", "clean"])
                self.assertEqual(item_meta["preview_url"], "previews/hero-ok.webp")

            self.assertEqual(
                cmd_asset_entry(argparse.Namespace(source_dir=src, file=img_path, key=None, title="Hero", alt="Alt")),
                0,
            )

    def test_rejects_portability_and_asset_violations(self) -> None:
        with tempfile.TemporaryDirectory(prefix="opendash-tpl-fail-") as tmp:
            root = Path(tmp)
            src, _ = self._seed_library(root, kind="section")
            cases = [
                ("forbidden-pattern-ref", lambda p: p["document"]["blocks"].append({"id": "b", "block_id": "core/pattern-ref"})),
                ("forbidden-toc", lambda p: p["document"]["blocks"].append({"id": "t", "block_id": "core/toc"})),
                ("list-in-section", lambda p: p["document"]["blocks"].append({"id": "l", "block_id": "core/list"})),
                ("leaked-hex", lambda p: p["document"]["blocks"][0]["children"][0]["props"].update({"image": "a" * 64})),
                ("missing-placeholder", lambda p: p["document"]["blocks"][0]["children"][0]["props"].update({"image": "$media:missing"})),
                ("sha-mismatch", lambda p: p["assets"][0].update({"sha256": "0" * 64})),
            ]
            for label, mutator in cases:
                bad = root / f"bad-{label}"
                shutil.copytree(src, bad)
                pkg = json.loads((bad / "items" / "hero-ok.json").read_text(encoding="utf-8"))
                mutator(pkg)
                (bad / "items" / "hero-ok.json").write_text(json.dumps(pkg), encoding="utf-8")
                with self.assertRaises(ValueError, msg=f"Expected failure for {label}"):
                    validate_and_collect(bad, allow_empty=False)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Validate and package OpenDash CloudLibraryV1 collections.")
    parser.add_argument("--self-test", action="store_true", help="Run built-in unit tests.")
    sub = parser.add_subparsers(dest="command")

    p_check = sub.add_parser("check", help="Validate categories, collections, and template items.")
    p_check.add_argument("--source-dir", type=Path, default=DEFAULT_SOURCE_DIR)
    p_check.add_argument("--allow-empty", action="store_true", help="Pass when library/items/ has 0 items.")
    p_check.add_argument("--skip-upstream", action="store_true", help="Skip sibling build-cloud-library.py check.")

    p_build = sub.add_parser("build", help="Validate and build static CloudLibraryV1 feed directory.")
    p_build.add_argument("--source-dir", type=Path, default=DEFAULT_SOURCE_DIR)
    p_build.add_argument("--out", type=Path, default=DEFAULT_FEED_OUT)

    p_zip = sub.add_parser("pack-zip", help="Package template(s) into Hub Import Cloud ZIP bundles.")
    p_zip.add_argument("slugs", nargs="*", help="Template slugs to package.")
    p_zip.add_argument("--all", action="store_true", help="Package every template in source-dir/items/.")
    p_zip.add_argument("--source-dir", type=Path, default=DEFAULT_SOURCE_DIR)
    p_zip.add_argument("--out", type=Path, default=DEFAULT_ZIPS_OUT)

    p_asset = sub.add_parser("asset-entry", help="Compute SHA-256 and print a CloudTemplateAssetV1 JSON snippet.")
    p_asset.add_argument("file", type=Path, help="Image inside source-dir/assets/.")
    p_asset.add_argument("--source-dir", type=Path, default=DEFAULT_SOURCE_DIR)
    p_asset.add_argument("--key", type=str, default=None, help="Placeholder key for $media:<key>.")
    p_asset.add_argument("--title", type=str, default=None)
    p_asset.add_argument("--alt", type=str, default=None)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.self_test:
        res = unittest.TextTestRunner(verbosity=2).run(
            unittest.defaultTestLoader.loadTestsFromTestCase(CloudPackSelfTests)
        )
        return 0 if res.wasSuccessful() else 1
    try:
        if args.command == "check":
            return cmd_check(args)
        if args.command == "build":
            return cmd_build(args)
        if args.command == "pack-zip":
            return cmd_pack_zip(args)
        if args.command == "asset-entry":
            return cmd_asset_entry(args)
        parser.print_help()
        return 0
    except (ValueError, subprocess.CalledProcessError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
