#!/usr/bin/env python3
"""Validate, package, and inspect CloudLibraryV1 template collections."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import zipfile
from collections import Counter
from pathlib import Path
from typing import Any

SCHEMA_VERSION = 1
MAX_ITEMS = 1000
MAX_ASSETS = 24
MAX_MEDIA_BYTES = 8 * 1024 * 1024
MAX_IMAGE_DIMENSION = 6000
MAX_IMAGE_PIXELS = 20_000_000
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


def validate_image_bounds(data: bytes, expected_mime: str | None, label: str) -> tuple[int, int]:
    """Verify WebP/PNG/JPEG container headers and enforce OpenDash CMS 6000px / 20MP bounds."""
    actual_mime: str | None = None
    dims: tuple[int, int] | None = None

    if len(data) >= 24 and data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR":
        actual_mime = "image/png"
        dims = struct.unpack_from(">II", data, 16)
    elif len(data) >= 25 and data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        actual_mime = "image/webp"
        chunk = data[12:16]
        if chunk == b"VP8 " and len(data) >= 30 and data[23:26] == b"\x9d\x01\x2a":
            w, h = struct.unpack_from("<HH", data, 26)
            dims = (w & 0x3FFF, h & 0x3FFF)
        elif chunk == b"VP8L" and data[20] == 0x2F:
            bits = int.from_bytes(data[21:25], "little")
            dims = ((bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1)
        elif chunk == b"VP8X" and len(data) >= 30:
            w = int.from_bytes(data[24:27], "little") + 1
            h = int.from_bytes(data[27:30], "little") + 1
            dims = (w, h)
    elif len(data) >= 4 and data[:2] == b"\xff\xd8":
        pos = 2
        n = len(data)
        while pos + 2 <= n:
            if data[pos] != 0xFF:
                break
            while pos < n and data[pos] == 0xFF:
                pos += 1
            if pos >= n:
                break
            marker = data[pos]
            pos += 1
            if marker in (0x00, 0x01, 0xD8) or (0xD0 <= marker <= 0xD7):
                continue
            if marker in (0xD9, 0xDA) or pos + 2 > n:
                break
            seg_len = int.from_bytes(data[pos : pos + 2], "big")
            if seg_len < 2 or pos + seg_len > n:
                break
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                if pos + 7 <= n:
                    h, w = struct.unpack_from(">HH", data, pos + 3)
                    actual_mime = "image/jpeg"
                    dims = (w, h)
                break
            pos += seg_len

    if actual_mime is None or dims is None:
        raise ValueError(f"{label}: corrupted or unrecognized image container.")
    if expected_mime is not None and actual_mime != expected_mime:
        raise ValueError(f"{label}: actual format '{actual_mime}' mismatches '{expected_mime}'.")
    w, h = dims
    if not (1 <= w <= MAX_IMAGE_DIMENSION and 1 <= h <= MAX_IMAGE_DIMENSION):
        raise ValueError(
            f"{label}: image dimensions {w}x{h} exceed OpenDash CMS {MAX_IMAGE_DIMENSION}x{MAX_IMAGE_DIMENSION} limit.",
        )
    if w * h > MAX_IMAGE_PIXELS:
        raise ValueError(
            f"{label}: image pixel count {w * h} exceeds {MAX_IMAGE_PIXELS} limit.",
        )
    return dims


def _optional_preview_file(source_dir: Path, rel: str | None, fallback_rel: str) -> tuple[str | None, Path | None]:
    if rel:
        path = safe_rel_path(source_dir, rel)
        raw = path.read_bytes()
        if not (0 < len(raw) <= MAX_MEDIA_BYTES):
            raise ValueError(f"Preview '{rel}' exceeds size bounds (1B..8MiB).")
        validate_image_bounds(raw, EXT_TO_MIME.get(path.suffix.lower()), f"preview '{rel}'")
        return rel, path
    candidate = source_dir / fallback_rel
    if candidate.is_file():
        resolved = candidate.resolve()
        raw = resolved.read_bytes()
        if len(raw) > MAX_MEDIA_BYTES:
            raise ValueError(f"Preview '{fallback_rel}' exceeds 8MiB.")
        validate_image_bounds(raw, EXT_TO_MIME.get(resolved.suffix.lower()), f"preview '{fallback_rel}'")
        return fallback_rel, resolved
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
            validate_image_bounds(asset_bytes, mime, f"{slug}: asset '{asset.get('url')}'")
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


DIVERSITY_BLOCK_KEYS = (
    "card",
    "pricing-card",
    "banner",
    "divider",
    "badge",
    "stats",
    "spec-list",
    "tabs",
    "accordion",
    "gallery",
    "slider",
    "testimonial",
    "feature-list",
    "logo-strip",
    "countdown",
)
DIVERSITY_RADIUS_DEFAULTS = {
    "core/image": "lg",
    "core/card": "theme",
    "core/banner": "2xl",
    "core/button": "theme",
    "core/gallery": "lg",
}
DIVERSITY_SURFACE_KEYS = ("default", "alt", "contrast", "brand", "surface", "glass")
DIVERSITY_WIDTH_KEYS = ("narrow", "boxed", "wide", "full", "bleed")
DIVERSITY_RADIUS_KEYS = ("none", "sm", "md", "lg", "xl", "2xl", "full", "theme")
DIVERSITY_BUTTON_KEYS = ("primary", "contrast", "secondary", "outline", "ghost", "link")


def _section_width_mode(props: dict[str, Any]) -> str:
    if props.get("bleed") is True:
        return "bleed"
    return str(props.get("content_width") or "boxed")


def _col_desktop_span(col_node: dict[str, Any]) -> int:
    span = (col_node.get("props") or {}).get("span")
    if isinstance(span, dict):
        val = span.get("desktop", 12)
        return int(val) if isinstance(val, (int, float)) else 12
    if isinstance(span, (int, float)):
        return int(span)
    return 12


def _responsive_str_val(val: Any, default: str) -> str:
    if isinstance(val, dict):
        return str(val.get("desktop") or val.get("tablet") or val.get("mobile") or default)
    if isinstance(val, str) and val:
        return val
    return default


def _has_multi_col_row(blocks: list[dict[str, Any]], *, require_image: bool = False) -> bool:
    for node in walk_blocks(blocks):
        if node.get("block_id") != "core/row":
            continue
        split_cols = [
            c
            for c in (node.get("children") or [])
            if isinstance(c, dict) and c.get("block_id") == "core/column" and _col_desktop_span(c) < 12
        ]
        if len(split_cols) < 2:
            continue
        if not require_image:
            return True
        if any(
            inner.get("block_id") == "core/image"
            for col in split_cols
            for inner in walk_blocks([col])
        ):
            return True
    return False


def _hero_signature(hero_items: list[dict[str, Any]]) -> tuple[Any, ...] | None:
    if not hero_items:
        return None
    item = sorted(hero_items, key=lambda x: str(x.get("slug", "")))[0]
    blocks = (item.get("document") or {}).get("blocks") or []
    nodes = walk_blocks(blocks)
    sec = next((n for n in nodes if n.get("block_id") == "core/section"), {})
    sec_props = sec.get("props") or {}
    width_mode = _section_width_mode(sec_props)
    surface = str(sec_props.get("surface") or "default")
    if any(n.get("block_id") == "core/banner" for n in nodes):
        layout_kind = "banner"
    elif _has_multi_col_row(blocks, require_image=True):
        layout_kind = "split"
    else:
        layout_kind = "stacked"
    has_badge = any(n.get("block_id") == "core/badge" for n in nodes)
    has_divider = any(n.get("block_id") == "core/divider" for n in nodes)
    h1 = next(
        (n for n in nodes if n.get("block_id") == "core/heading" and (n.get("props") or {}).get("level") == "h1"),
        None,
    )
    h1_props = (h1.get("props") or {}) if h1 else {}
    h1_align = _responsive_str_val(h1_props.get("align"), "left")
    h1_weight = str(h1_props.get("weight") or "bold")
    btn = next((n for n in nodes if n.get("block_id") == "core/button"), None)
    if btn:
        btn_props = btn.get("props") or {}
        primary_btn = (str(btn_props.get("variant") or "primary"), str(btn_props.get("radius") or "theme"))
    else:
        primary_btn = ("none", "none")
    return (width_mode, surface, layout_kind, has_badge, has_divider, h1_align, h1_weight, primary_btn)


def _cta_signature(cta_items: list[dict[str, Any]]) -> tuple[Any, ...] | None:
    if not cta_items:
        return None
    item = sorted(cta_items, key=lambda x: str(x.get("slug", "")))[0]
    blocks = (item.get("document") or {}).get("blocks") or []
    nodes = walk_blocks(blocks)
    sec = next((n for n in nodes if n.get("block_id") == "core/section"), {})
    sec_props = sec.get("props") or {}
    width_mode = _section_width_mode(sec_props)
    surface = str(sec_props.get("surface") or "default")
    banner = next((n for n in nodes if n.get("block_id") == "core/banner"), None)
    if banner:
        if any(n.get("block_id") == "core/countdown" for n in nodes):
            cta_mode = "banner-countdown"
        elif (banner.get("props") or {}).get("bg_image"):
            cta_mode = "banner-photo"
        else:
            cta_mode = "banner-solid"
    elif _has_multi_col_row(blocks, require_image=False):
        cta_mode = "split"
    else:
        cta_mode = "centered"
    btn = next((n for n in nodes if n.get("block_id") == "core/button"), None)
    btn_radius = str((btn.get("props") or {}).get("radius") or "theme") if btn else "no-btn"
    return (width_mode, surface, cta_mode, btn_radius)


def _faq_signature(faq_items: list[dict[str, Any]]) -> tuple[Any, ...] | None:
    if not faq_items:
        return None
    item = sorted(faq_items, key=lambda x: str(x.get("slug", "")))[0]
    blocks = (item.get("document") or {}).get("blocks") or []
    nodes = walk_blocks(blocks)
    sec = next((n for n in nodes if n.get("block_id") == "core/section"), {})
    width_mode = _section_width_mode(sec.get("props") or {})
    layout_shape = "split" if _has_multi_col_row(blocks, require_image=False) else "single"
    acc = next((n for n in nodes if n.get("block_id") == "core/accordion"), None)
    acc_style = str((acc.get("props") or {}).get("style") or "bordered") if acc else "none"
    return (width_mode, layout_shape, acc_style)


def _collection_fingerprint(col_items: list[dict[str, Any]]) -> dict[str, Any]:
    n_items = max(1, len(col_items))
    block_item_counts: Counter[str] = Counter()
    surface_counts: Counter[str] = Counter()
    width_counts: Counter[str] = Counter()
    radius_counts: Counter[str] = Counter()
    button_counts: Counter[str] = Counter()
    heading_markers: Counter[str] = Counter()
    total_sections = 0
    total_radii = 0
    total_buttons = 0
    total_headings = 0

    for item in col_items:
        nodes = walk_blocks((item.get("document") or {}).get("blocks") or [])
        item_short_blocks: set[str] = set()
        for node in nodes:
            bid = str(node.get("block_id") or "")
            short = bid.split("/", 1)[1] if "/" in bid else bid
            item_short_blocks.add(short)
            props = node.get("props") or {}

            if bid == "core/section":
                total_sections += 1
                surface_counts[str(props.get("surface") or "default")] += 1
                width_counts[_section_width_mode(props)] += 1
            elif bid == "core/heading":
                total_headings += 1
                if props.get("font_family") == "mono":
                    heading_markers["mono"] += 1
                if props.get("weight") == "normal":
                    heading_markers["weight_normal"] += 1
                if props.get("italic") is True:
                    heading_markers["italic"] += 1
                if _responsive_str_val(props.get("align"), "left") == "center":
                    heading_markers["align_center"] += 1
                if props.get("decoration") == "line_side":
                    heading_markers["decoration_line_side"] += 1
            elif bid == "core/button":
                total_buttons += 1
                variant = str(props.get("variant") or "primary")
                button_counts[variant] += 1

            if bid in DIVERSITY_RADIUS_DEFAULTS:
                if bid == "core/button" and props.get("variant") == "link":
                    continue
                total_radii += 1
                radius = str(props.get("radius") or DIVERSITY_RADIUS_DEFAULTS[bid])
                radius_counts[radius] += 1

        for key in DIVERSITY_BLOCK_KEYS:
            if key in item_short_blocks:
                block_item_counts[key] += 1

    sec_denom = max(1, total_sections)
    rad_denom = max(1, total_radii)
    btn_denom = max(1, total_buttons)
    hd_denom = max(1, total_headings)

    vec: dict[str, float] = {}
    for k in DIVERSITY_BLOCK_KEYS:
        vec[f"blk:{k}"] = block_item_counts[k] / n_items
    for k in DIVERSITY_SURFACE_KEYS:
        vec[f"surf:{k}"] = surface_counts[k] / sec_denom
    for k in DIVERSITY_WIDTH_KEYS:
        vec[f"width:{k}"] = width_counts[k] / sec_denom
    for k in DIVERSITY_RADIUS_KEYS:
        vec[f"rad:{k}"] = radius_counts[k] / rad_denom
    for k in DIVERSITY_BUTTON_KEYS:
        vec[f"btn:{k}"] = button_counts[k] / btn_denom
    for k in ("mono", "weight_normal", "italic", "align_center", "decoration_line_side"):
        vec[f"hd:{k}"] = heading_markers[k] / hd_denom

    hero_items = [i for i in col_items if i.get("category") == "hero"]
    cta_items = [i for i in col_items if i.get("category") == "cta"]
    faq_items = [i for i in col_items if i.get("category") == "faq"]
    pricing_items = [i for i in col_items if i.get("category") == "pricing"]
    pricing_uses_cards = any(
        node.get("block_id") == "core/pricing-card"
        for item in pricing_items
        for node in walk_blocks((item.get("document") or {}).get("blocks") or [])
    )

    return {
        "item_count": len(col_items),
        "section_count": total_sections,
        "width_counts": {k: width_counts[k] for k in DIVERSITY_WIDTH_KEYS},
        "surface_contrast_pct": (surface_counts["contrast"] / sec_denom) * 100.0,
        "hero_signature": _hero_signature(hero_items),
        "cta_signature": _cta_signature(cta_items),
        "faq_signature": _faq_signature(faq_items),
        "has_pricing": bool(pricing_items),
        "pricing_uses_cards": pricing_uses_cards,
        "vector": vec,
    }


def _cosine_similarity(v1: dict[str, float], v2: dict[str, float]) -> float:
    keys = set(v1) | set(v2)
    dot = sum(v1.get(k, 0.0) * v2.get(k, 0.0) for k in keys)
    norm1 = math.sqrt(sum(val * val for val in v1.values()))
    norm2 = math.sqrt(sum(val * val for val in v2.values()))
    if norm1 == 0.0 or norm2 == 0.0:
        return 0.0
    return dot / (norm1 * norm2)


def audit_diversity(source_dir: Path) -> dict[str, Any]:
    items_dir = source_dir / "items"
    item_files = sorted(p for p in items_dir.glob("*.json") if not p.name.startswith(".")) if items_dir.is_dir() else []
    grouped: dict[str, list[dict[str, Any]]] = {}
    for p in item_files:
        raw = json.loads(p.read_bytes().decode("utf-8"))
        col = raw.get("collection")
        if isinstance(col, str) and col:
            grouped.setdefault(col, []).append(raw)

    col_names = sorted(grouped)
    summaries = {col: _collection_fingerprint(grouped[col]) for col in col_names}
    if len(col_names) < 2:
        return {
            "checked": False,
            "collections": summaries,
            "pairwise_similarity": {},
            "max_similarity": 0.0,
            "max_pair": None,
            "catalog_wide_ratio": 0.0,
            "pricing_card_collections": [],
            "distinct_cta_signatures": [],
            "distinct_faq_signatures": [],
            "errors": [],
            "warnings": [],
        }

    errors: list[str] = []
    warnings: list[str] = []

    # Gate 1: Unique Hero Signatures across collections
    hero_map: dict[tuple[Any, ...], list[str]] = {}
    for col in col_names:
        sig = summaries[col]["hero_signature"]
        if sig is not None:
            hero_map.setdefault(sig, []).append(col)
    for sig, cols in hero_map.items():
        if len(cols) > 1:
            errors.append(
                f"Duplicate hero_signature across collections {', '.join(cols)}: {sig}"
            )

    # Gate 2: Container Width Diversity across >= 3 collections
    total_sections = sum(s["section_count"] for s in summaries.values())
    wide_sections = sum(s["width_counts"]["wide"] for s in summaries.values())
    wide_ratio = (wide_sections / total_sections) if total_sections > 0 else 0.0
    if len(col_names) >= 3 and total_sections > 0 and wide_ratio > 0.80:
        errors.append(
            f"Over-reliance on wide sections: {wide_sections}/{total_sections} ({wide_ratio * 100:.1f}% > 80.0%); mix boxed, narrow, or bleed layouts."
        )

    # Gate 3: Non-SaaS Pricing Variety across >= 4 collections with pricing items
    pricing_cols = [col for col in col_names if summaries[col]["has_pricing"]]
    pricing_card_cols = [col for col in pricing_cols if summaries[col]["pricing_uses_cards"]]
    if len(pricing_cols) >= 4 and (len(pricing_card_cols) / len(pricing_cols)) > 0.60:
        errors.append(
            f"Too many pricing collections use core/pricing-card ({len(pricing_card_cols)}/{len(pricing_cols)} > 60%): {', '.join(pricing_card_cols)}"
        )

    # Gate 4: CTA Archetype Variety across >= 4 collections with cta items
    cta_sigs = [summaries[col]["cta_signature"] for col in col_names if summaries[col]["cta_signature"] is not None]
    distinct_cta = list(dict.fromkeys(cta_sigs))
    if len(cta_sigs) >= 4 and len(distinct_cta) < 3:
        errors.append(
            f"Insufficient CTA archetype variety: only {len(distinct_cta)} distinct cta_signature(s) across {len(cta_sigs)} collections (need >= 3)."
        )

    # Gate 5: FAQ Archetype Variety across >= 3 collections with faq items
    faq_sigs = [summaries[col]["faq_signature"] for col in col_names if summaries[col]["faq_signature"] is not None]
    distinct_faq = list(dict.fromkeys(faq_sigs))
    if len(faq_sigs) >= 3 and len(distinct_faq) < 2:
        errors.append(
            f"Insufficient FAQ archetype variety: only {len(distinct_faq)} distinct faq_signature across {len(faq_sigs)} collections (need >= 2)."
        )

    # Gate 6: Pairwise Structural Cosine Similarity
    pairwise: dict[str, float] = {}
    max_sim = 0.0
    max_pair: tuple[str, str] | None = None
    for idx, col_a in enumerate(col_names):
        for col_b in col_names[idx + 1 :]:
            sim = _cosine_similarity(summaries[col_a]["vector"], summaries[col_b]["vector"])
            pairwise[f"{col_a} vs {col_b}"] = round(sim, 4)
            if sim > max_sim:
                max_sim = sim
                max_pair = (col_a, col_b)
            if sim > 0.90:
                errors.append(
                    f"Structural cloning detected between '{col_a}' and '{col_b}': cosine similarity {sim:.3f} (> 0.900)."
                )

    return {
        "checked": True,
        "collections": summaries,
        "pairwise_similarity": pairwise,
        "max_similarity": max_sim,
        "max_pair": max_pair,
        "catalog_wide_ratio": wide_ratio,
        "pricing_card_collections": pricing_card_cols,
        "distinct_cta_signatures": distinct_cta,
        "distinct_faq_signatures": distinct_faq,
        "errors": errors,
        "warnings": warnings,
    }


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
    if not args.skip_diversity:
        div = audit_diversity(source_dir)
        if div["errors"]:
            bullet_errors = "\n  - ".join(div["errors"])
            raise ValueError(f"Cross-collection structural diversity gate failed:\n  - {bullet_errors}")
        if div["checked"]:
            print(
                f"PASS diversity audit: {len(div['collections'])} collections, max pairwise similarity {div['max_similarity']:.3f}"
            )
    print(f"PASS check cloud-library: {len(items)} items, {cats} categories, {cols} collections")
    return 0


def cmd_diversity(args: argparse.Namespace) -> int:
    source_dir = args.source_dir.resolve()
    div = audit_diversity(source_dir)
    cols = div["collections"]
    if not div["checked"]:
        print(f"Collection Structural Diversity Matrix: skipped ({len(cols)} collection(s) with items).")
        return 0

    print("Collection Structural Diversity Matrix:")
    for col, info in cols.items():
        wc = info["width_counts"]
        widths = f"n={wc['narrow']},b={wc['boxed']},w={wc['wide']},f={wc['full']},bl={wc['bleed']}"
        pricing_mode = "pricing-card" if info["pricing_uses_cards"] else ("custom/spec" if info["has_pricing"] else "none")
        print(
            f"  - {col:21} | contrast={info['surface_contrast_pct']:4.1f}% | widths({widths}) | pricing={pricing_mode:12} | hero={info['hero_signature']} | cta={info['cta_signature']} | faq={info['faq_signature']}"
        )
    print("Pairwise Structural Cosine Similarity:")
    for pair, sim in div["pairwise_similarity"].items():
        flag = "FAIL (>0.900)" if sim > 0.90 else "OK"
        print(f"  - {pair:44} : {sim:.3f} [{flag}]")
    if div["errors"]:
        print("FAIL diversity gates:", file=sys.stderr)
        for err in div["errors"]:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print(
        f"PASS diversity audit: {len(cols)} collections, wide={div['catalog_wide_ratio'] * 100:.1f}%, max_sim={div['max_similarity']:.3f}"
    )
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
    validate_image_bounds(raw, mime, f"asset '{asset_path.name}'")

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
        img_bytes = (
            b"\x89PNG\r\n\x1a\n"
            b"\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89"
        )
        img_path = src / "assets" / "hero.png"
        img_path.write_bytes(img_bytes)
        if with_preview:
            (src / "previews").mkdir(parents=True)
            (src / "previews" / "hero-ok.webp").write_bytes(
                b"RIFF\x1a\x00\x00\x00WEBPVP8L\x0e\x00\x00\x00/\x00\x00\x00\x00\x07\x10\x11\x11\x88\x88\xfe\x07\x00",
            )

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

            bad_dim = root / "bad-oversized-preview"
            shutil.copytree(src, bad_dim)
            (bad_dim / "previews").mkdir(exist_ok=True)
            (bad_dim / "previews" / "hero-ok-mobile.webp").write_bytes(
                b"RIFF\x1e\x00\x00\x00WEBPVP8X\n\x00\x00\x00\x00\x00\x00\x00\x85\x01\x00p\x17\x00\x00\x00\x00\x00",
            )
            with self.assertRaisesRegex(ValueError, "6000x6000"):
                validate_and_collect(bad_dim, allow_empty=False)

    def _seed_diversity_item(
        self,
        src: Path,
        col: str,
        slug: str,
        cat: str,
        blocks: list[dict[str, Any]],
    ) -> None:
        pkg = {
            "schema_version": 1,
            "slug": slug,
            "title": slug,
            "kind": "section",
            "category": cat,
            "collection": col,
            "tags": [cat],
            "description": slug,
            "min_cms_version": "0.1.0",
            "assets": [
                {
                    "key": "hero",
                    "url": "assets/hero.png",
                    "sha256": hashlib.sha256((src / "assets" / "hero.png").read_bytes()).hexdigest(),
                    "mime_type": "image/png",
                    "filename": "hero.png",
                }
            ]
            if any("$media:hero" in json.dumps(b) for b in blocks)
            else [],
            "document": {"schema_version": 1, "blocks": blocks},
        }
        (src / "items" / f"{slug}.json").write_text(json.dumps(pkg), encoding="utf-8")

    def test_diversity_rejects_cloned_collections(self) -> None:
        with tempfile.TemporaryDirectory(prefix="opendash-div-clone-") as tmp:
            root = Path(tmp)
            src, _ = self._seed_library(root)
            (src / "items" / "hero-ok.json").unlink()
            cols = ["col-a", "col-b", "col-c", "col-d"]
            for c in cols:
                self._seed_diversity_item(
                    src,
                    c,
                    f"{c}-hero",
                    "hero",
                    [
                        {
                            "id": "s1",
                            "block_id": "core/section",
                            "props": {"content_width": "wide", "surface": "default"},
                            "children": [
                                {"id": "bd", "block_id": "core/badge", "props": {"text": "NEW"}},
                                {
                                    "id": "r1",
                                    "block_id": "core/row",
                                    "children": [
                                        {
                                            "id": "c1",
                                            "block_id": "core/column",
                                            "props": {"span": {"desktop": 6}},
                                            "children": [
                                                {"id": "h1", "block_id": "core/heading", "props": {"level": "h1", "text": "Hi"}},
                                                {"id": "b1", "block_id": "core/button", "props": {"cta": {"url": "/a", "label": "Go"}, "variant": "primary"}},
                                            ],
                                        },
                                        {
                                            "id": "c2",
                                            "block_id": "core/column",
                                            "props": {"span": {"desktop": 6}},
                                            "children": [
                                                {"id": "i1", "block_id": "core/image", "props": {"image": "$media:hero"}},
                                            ],
                                        },
                                    ],
                                },
                            ],
                        }
                    ],
                )
                self._seed_diversity_item(
                    src,
                    c,
                    f"{c}-pricing",
                    "pricing",
                    [
                        {
                            "id": "s2",
                            "block_id": "core/section",
                            "props": {"content_width": "wide"},
                            "children": [{"id": "pc", "block_id": "core/pricing-card", "props": {"name": "Pro"}}],
                        }
                    ],
                )
                self._seed_diversity_item(
                    src,
                    c,
                    f"{c}-cta",
                    "cta",
                    [
                        {
                            "id": "s3",
                            "block_id": "core/section",
                            "props": {"content_width": "wide", "surface": "contrast"},
                            "children": [{"id": "bc", "block_id": "core/button", "props": {"cta": {"url": "/a", "label": "Go"}}}],
                        }
                    ],
                )
                self._seed_diversity_item(
                    src,
                    c,
                    f"{c}-faq",
                    "faq",
                    [
                        {
                            "id": "s4",
                            "block_id": "core/section",
                            "props": {"content_width": "wide"},
                            "children": [{"id": "ac", "block_id": "core/accordion", "props": {"style": "bordered"}}],
                        }
                    ],
                )
            div = audit_diversity(src)
            self.assertTrue(div["errors"])
            joined = "\n".join(div["errors"])
            self.assertIn("Duplicate hero_signature", joined)
            self.assertIn("Over-reliance on wide", joined)
            self.assertIn("core/pricing-card", joined)
            self.assertIn("Structural cloning detected", joined)

    def test_diversity_accepts_distinct_collections(self) -> None:
        with tempfile.TemporaryDirectory(prefix="opendash-div-ok-") as tmp:
            root = Path(tmp)
            src, _ = self._seed_library(root)
            (src / "items" / "hero-ok.json").unlink()
            specs = [
                ("saas", "wide", "default", True, "pricing-card", "banner-countdown", "separated", "2xl", "primary"),
                ("ops", "wide", "contrast", False, "spec-list", "banner-solid", "minimal", "sm", "secondary"),
                ("print", "boxed", "default", False, "spec-list", "centered", "minimal", "none", "contrast"),
                ("craft", "bleed", "alt", False, "spec-list", "banner-photo", "bordered", "xl", "outline"),
            ]
            for idx, (col, w, surf, use_badge, p_blk, cta_kind, faq_style, rad, btn_var) in enumerate(specs):
                hero_children: list[dict[str, Any]] = []
                if use_badge:
                    hero_children.append({"id": "bd", "block_id": "core/badge", "props": {"text": "NEW"}})
                if cta_kind == "banner-photo":
                    hero_children.append({
                        "id": "bn",
                        "block_id": "core/banner",
                        "props": {"bg_image": "$media:hero", "radius": "none"},
                        "children": [
                            {"id": "h1", "block_id": "core/heading", "props": {"level": "h1", "text": col, "align": "center", "weight": "semibold"}},
                            {"id": "bt", "block_id": "core/button", "props": {"cta": {"url": "/a", "label": "Go"}, "variant": btn_var, "radius": "full"}},
                        ],
                    })
                elif idx == 2:
                    hero_children.extend([
                        {"id": "h1", "block_id": "core/heading", "props": {"level": "h1", "text": col, "align": "center", "weight": "normal"}},
                        {"id": "dv", "block_id": "core/divider", "props": {}},
                        {"id": "im", "block_id": "core/image", "props": {"image": "$media:hero", "radius": rad}},
                        {"id": "bt", "block_id": "core/button", "props": {"cta": {"url": "/a", "label": "Go"}, "variant": btn_var, "radius": rad}},
                    ])
                else:
                    hero_children.extend([
                        {"id": "h1", "block_id": "core/heading", "props": {"level": "h1", "text": col, "font_family": "mono" if col == "ops" else "heading", "decoration": "line_side" if col == "ops" else "none"}},
                        {"id": "st", "block_id": "core/stats", "props": {}} if col == "ops" else {"id": "tx", "block_id": "core/text", "props": {"content": "<p>Copy</p>"}},
                        {"id": "im", "block_id": "core/image", "props": {"image": "$media:hero", "radius": rad}},
                        {"id": "bt", "block_id": "core/button", "props": {"cta": {"url": "/a", "label": "Go"}, "variant": btn_var, "radius": rad}},
                    ])
                sec_props = {"bleed": True, "surface": "contrast"} if w == "bleed" else {"content_width": w, "surface": surf}
                self._seed_diversity_item(src, col, f"{col}-hero", "hero", [{"id": "s1", "block_id": "core/section", "props": sec_props, "children": hero_children}])

                p_node = {"id": "p1", "block_id": f"core/{p_blk}", "props": {"variant": "menu" if col == "craft" else ("table" if col == "ops" else "specs")}} if p_blk == "spec-list" else {"id": "p1", "block_id": "core/pricing-card", "props": {"name": "Pro"}}
                self._seed_diversity_item(src, col, f"{col}-pricing", "pricing", [{"id": "s2", "block_id": "core/section", "props": {"content_width": "boxed" if col in ("print", "craft") else "wide", "surface": surf}, "children": [p_node]}])

                if cta_kind == "banner-countdown":
                    cta_nodes = [{"id": "bn", "block_id": "core/banner", "props": {"radius": "2xl"}, "children": [{"id": "cd", "block_id": "core/countdown", "props": {}}, {"id": "bt", "block_id": "core/button", "props": {"cta": {"url": "/a", "label": "Go"}, "radius": "lg"}}]}]
                elif cta_kind == "banner-solid":
                    cta_nodes = [{"id": "bn", "block_id": "core/banner", "props": {"tone": "brand", "radius": "md"}, "children": [{"id": "bt", "block_id": "core/button", "props": {"cta": {"url": "/a", "label": "Go"}, "variant": "contrast", "radius": "md"}}]}]
                elif cta_kind == "banner-photo":
                    cta_nodes = [{"id": "bn", "block_id": "core/banner", "props": {"bg_image": "$media:hero", "radius": "none"}, "children": [{"id": "bt", "block_id": "core/button", "props": {"cta": {"url": "/a", "label": "Go"}, "variant": "secondary", "radius": "full"}}]}]
                else:
                    cta_nodes = [{"id": "dv", "block_id": "core/divider", "props": {}}, {"id": "bt", "block_id": "core/button", "props": {"cta": {"url": "/a", "label": "Go"}, "variant": "contrast", "radius": "none"}}]
                self._seed_diversity_item(src, col, f"{col}-cta", "cta", [{"id": "s3", "block_id": "core/section", "props": {"content_width": "narrow" if col == "print" else "boxed", "surface": surf}, "children": cta_nodes}])

                faq_nodes = (
                    [{"id": "r2", "block_id": "core/row", "children": [{"id": "c1", "block_id": "core/column", "props": {"span": {"desktop": 5}}}, {"id": "c2", "block_id": "core/column", "props": {"span": {"desktop": 7}}, "children": [{"id": "ac", "block_id": "core/accordion", "props": {"style": faq_style}}]}]}]
                    if col == "craft"
                    else [{"id": "ac", "block_id": "core/accordion", "props": {"style": faq_style}}]
                )
                self._seed_diversity_item(src, col, f"{col}-faq", "faq", [{"id": "s4", "block_id": "core/section", "props": {"content_width": "narrow" if col == "print" else "boxed"}, "children": faq_nodes}])

            div = audit_diversity(src)
            self.assertEqual(div["errors"], [], f"Unexpected diversity errors: {div['errors']}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Validate and package OpenDash CloudLibraryV1 collections.")
    parser.add_argument("--self-test", action="store_true", help="Run built-in unit tests.")
    sub = parser.add_subparsers(dest="command")

    p_check = sub.add_parser("check", help="Validate categories, collections, and template items.")
    p_check.add_argument("--source-dir", type=Path, default=DEFAULT_SOURCE_DIR)
    p_check.add_argument("--allow-empty", action="store_true", help="Pass when library/items/ has 0 items.")
    p_check.add_argument("--skip-upstream", action="store_true", help="Skip sibling build-cloud-library.py check.")
    p_check.add_argument("--skip-diversity", action="store_true", help="Skip cross-collection structural diversity gate.")

    p_div = sub.add_parser("diversity", help="Print structural diversity metrics across collections.")
    p_div.add_argument("--source-dir", type=Path, default=DEFAULT_SOURCE_DIR)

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
        if args.command == "diversity":
            return cmd_diversity(args)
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
