# Cloud Library Source Directory (`library/`)

This directory stores portable **OpenDash CMS `CloudLibraryV1`** template sources ready for validation, static feed builds (`index.json`), real CMS preview capture, and Hub `.zip` packaging (`Import Cloud ZIP`).

## Directory Contract

```text
library/
├── categories.json               # Canonical CloudCatalogCategoryV1[] array
├── collections.json              # Curated CloudCatalogCollectionV1[] collections
├── items/
│   └── <slug>.json               # Portable CloudTemplatePackageRawV1 (file stem == slug)
├── assets/
│   └── <asset>.{webp,png,jpg}    # Self-contained images referenced via "$media:<key>"
└── previews/
    ├── <slug>.webp               # Desktop render preview (800w WebP)
    └── <slug>-mobile.webp        # Mobile render preview (390w WebP)
```

## Item Schema (`items/<slug>.json`)

Every file in `items/` follows `CloudTemplatePackageRawV1` plus catalog index fields:

```json
{
  "schema_version": 1,
  "slug": "hero-split-token",
  "title": "Split Hero & Product Visual",
  "kind": "section",
  "category": "hero",
  "collection": "token-first-starter",
  "tags": ["hero", "split", "saas"],
  "description": "Two-column hero combining badge, headline, intro copy, dual CTAs, and sideloaded visual.",
  "preview_url": "previews/hero-split-token.webp",
  "mobile_preview_url": "previews/hero-split-token-mobile.webp",
  "min_cms_version": "0.1.0",
  "updated_at": "2026-12-07T00:00:00Z",
  "assets": [
    {
      "key": "hero_visual",
      "url": "assets/hero-visual.webp",
      "sha256": "<64-hex>",
      "mime_type": "image/webp",
      "filename": "hero-visual.webp",
      "title": "Product Visual",
      "alt": "Descriptive alt text for accessibility"
    }
  ],
  "document": {
    "schema_version": 1,
    "blocks": []
  }
}
```

## Strict `CloudLibraryV1` Limits & Rules

- **Core-Only Portability:** Every `block_id` in `document.blocks` must start with `core/`. Never use `FORBIDDEN_CLOUD_BLOCKS` (such as `core/pattern-ref`, `core/contact-form`, `core/template-part`, `core/entry-*`, `core/archive-*`, `core/menu`, `core/site-brand`, `core/video`, `core/html`, `core/toc`, `core/breadcrumbs`, `core/language-switcher`, `core/search-*`). `core/list` is permitted **only** when `kind == "page"`.
- **Media Placeholders:** Reference bundled assets exclusively via `"$media:<key>"` (`^[a-z0-9_-]{1,48}$`). Every declared key in `assets[]` must be used in `document`, every `"$media:<key>"` in `document` must exist in `assets[]`, and no raw 64-hex local `media_id` may leak into media props (`image`, `images`, `bg_image`, `avatar`, `logo`, `logo_inverse`, `poster`, `media`, `media_id`).
- **Asset & Payload Bounds:**
  - `<= 1,000` items per catalog index
  - `<= 24` assets per item (`assets[]`)
  - `<= 8 MiB` per asset (`image/webp`, `image/png`, `image/jpeg` only)
  - `<= 48 MiB` total assets per item
  - `<= 2 MiB` per item JSON (`items/<slug>.json`) and catalog `index.json`
- **No Unused Assets or Unverified Digests:** Generate `assets[]` snippets with `python3 scripts/cloud_pack.py asset-entry <file>` so `sha256` and `mime_type` stay exact.

## Packaging & Future Hub Publishing

`library/` is the canonical source of truth. Local `dist/` packaging (`build` / `pack-zip`) is optional while `opendashcms.com` completes its Cloud Library Hub logic — future workflows will let agents upload and publish templates directly from `library/` via Hub API & MCP. When an offline Hub bundle is needed manually, run `python3 scripts/cloud_pack.py pack-zip <slug> --out dist/zips` (or `--all`) to create `dist/zips/<slug>.zip` containing `items/<slug>.json`, `item.json` (preserving `tags` and `preview_url`/`mobile_preview_url`), referenced `assets/*`, and available `previews/*`.
