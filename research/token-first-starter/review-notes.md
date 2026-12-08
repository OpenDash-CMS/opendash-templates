# 4-Lens Review & QA Notes: `token-first-starter`

- **Collection:** `token-first-starter` (`10` portable `CloudLibraryV1` packages: `8` standalone `section` items + `2` full `page` items)
- **Verification Environment:** Isolated temporary OpenDash site via `opendash.exe` (`OPENDASH_SITE_ROOT` + `OPENDASH_DB_PATH` in `tempfile.TemporaryDirectory`, ephemeral port, zero workspace `.sqlite` or `/dist/` residue), Playwright Chromium, `scripts/cloud_pack.py check`, and `../opendash-cms/cms/scripts/build-cloud-library.py --check`.

---

## 1. 4-Lens Design Review Summary

### Lens A — Aesthetic Cohesion & Anti-Slop
- **Swiss Architectural Voice:** All 10 templates follow a crisp `grid_12` and `equal` multi-column rhythm using semantic surface alternation (`default` -> `alt` -> `contrast`) and hairline borders (`border: "bottom"` / `"both"` / `"top"`).
- **Token-First Discipline:** Zero raw hex color strings (`#[0-9a-fA-F]{3,8}`) across all 10 JSON files; zero hardcoded `bg_color` overrides; `cta_variant: "secondary"` used on the `tone: "contrast"` pricing card (`Enterprise Dedicated`) rather than `"contrast"`.
- **Content Honesty & Restraint:** Zero `lorem ipsum`, zero fake user testimonials/avatars/star ratings, zero fabricated logo walls. Eyebrow `core/badge` is restrained to hero leads (`token-hero-split`, `token-product-landing`, `token-studio-overview`), omitting badge spam on downstream sections.

### Lens B — Typography, Hierarchy & Spatial Rhythm
- **Heading Outline:** `h1` count is strictly `1` on `token-hero-split`, `token-product-landing`, and `token-studio-overview`, and `0` (`h2 >= 1`) on the 7 downstream sections (`token-cta-contrast`, `token-faq-split`, `token-features-asymmetric`, `token-pricing-tiers`, `token-specs-architecture`, `token-stats-ledger`, `token-workflow-tabs`). Inside `token-studio-overview`, card headings step cleanly to `h3`.
- **Measure & Proportions:** Prose blocks use `max_width: "prose"` (`65ch`), paired with `7/5`, `4/8`, `6/6`, and `8/4` asymmetric `grid_12` rows and `2`/`3`-column `equal` grids (`stack_below: "lg"`).
- **Self-Contained Page Composition:** Avoided `core/list` query dependencies; used `core/spec-list` (`specs`, `cards`, `table`) and `core/card` so both `page` starters render complete on empty workspaces. In `token-workflow-tabs` and `token-product-landing`, `core/tabs` and `core/spec-list` (`table`) sit directly inside `core/section` rather than nested inside flex `core/stack` containers, preventing mobile flex `min-width` overflow.

### Lens C — 4-Viewport Responsive & Accessibility Floor
- **40/40 Overflow & Render Pass:** All 10 templates returned HTTP `200` with `0px` horizontal overflow (`scrollWidth <= innerWidth`), all `<img>` elements loaded (`img.complete && img.naturalWidth > 0`), exact expected `h1`/`h2` counts, and zero console/page errors across `1440×900`, `1024×768`, `390×844`, and `320×568`. *(Note: the isolated server returns `404` for Chromium's default `/favicon.ico` probe on initial origin load; zero template asset, CSS, JS, or page requests failed.)*
- **Interactive Targets:** All standalone `core/button` blocks (`size: "lg"` inside `wrap: true` row stacks), `core/tabs` triggers, and `core/accordion-item` headers exceed `44×44px` (`min_w = 128.7px`). Built-in `core/pricing-card` CTA anchors (`Download Binary`, `Start Team Trial`, `Contact Engineering`) render at `270–414px × 40–42px` because `core/pricing-card` does not expose a `button_size` prop in the engine schema.
- **Visual Inspection Notes:** Re-captured `800w` desktop (`token-product-landing.webp`) and `390w` mobile (`token-features-asymmetric-mobile.webp`, `token-workflow-tabs-mobile.webp`) previews using rebuilt `opendash.exe` (CMS PR `#733`) verified crisp typography, readable contrast on `default`/`alt`/`contrast` bands, and consistent `px-4 sm:px-6 lg:px-8` horizontal gutters on `boxed` and `wide` (`max-w-screen-2xl`) sections under `canvas` layout.

### Lens D — Validation, Isolated Import & Real Preview Capture
- **Static & Upstream Schema Validation:** `python -u scripts/cloud_pack.py check` and `../opendash-cms/cms/scripts/build-cloud-library.py --check` pass (`10 items, 10 categories, 5 collections`), plus `python scripts/cloud_pack.py --self-test` (`2` unit tests OK).
- **Isolated Import & Publication:** All 10 items imported cleanly via `POST /api/admin/cloud-library/import` (`mode: "create_draft_page"`, `page_layout_key: "canvas"`) and published with `0` leaked 64-hex `media_id` values.
- **Studio CLI Export Round-Trip:** `opendash.exe cloud-library export --site-root <tmp> --source page:<landing_slug> --out <export_dir> --category landing --collection token-first-starter --json` returned `ok: true`, `slug: "token-product-landing"`, `kind: "page"`, `assets: 3`, and passed `cloud_pack.py check --source-dir <export_dir> --skip-upstream`.

---

## 2. Shared Media Asset Inventory (`library/assets/`)

All 3 shared `.webp` assets are `1600×900` (`16:9`), referenced solely via `"$media:<key>"` with `0` orphan keys.

| Key | File | Dimensions | Size | SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| `starter_workspace_ui` | `library/assets/starter-workspace-ui.webp` | `1600×900` | `74,216 B` (`72.5 KiB`) | `fa12269aa1f877015e11f73eba33b492ee311fde84352587278c076b96fe0ceb` |
| `starter_workflow_diagram` | `library/assets/starter-workflow-diagram.webp` | `1600×900` | `53,032 B` (`51.8 KiB`) | `b01e8924ba6890be85464603ccd324e605ff85b27e88726f4f59b49dd2c344e7` |
| `starter_publish_preview` | `library/assets/starter-publish-preview.webp` | `1600×900` | `38,072 B` (`37.2 KiB`) | `9a306d92c5c62ac67c03c6491216abfb38fe9e300b950212b45d89e1509b4db4` |

---

## 3. Captured Real `.webp` Previews (`library/previews/`)

Captured from live isolated OpenDash CMS renders via `capture-cloud-library-previews.py` (`800w` desktop, `390w` mobile; `1,052,850 B` / `1,028.2 KiB` across all 20 files) and wired into each `library/items/<slug>.json` via `preview_url` and `mobile_preview_url`.

| Slug | Desktop Preview (`previews/<slug>.webp`) | Mobile Preview (`previews/<slug>-mobile.webp`) | JSON Size | Nodes |
| :--- | :--- | :--- | :--- | :--- |
| `token-cta-contrast` | `800×500` — `8,066 B` (`7.9 KiB`) | `390×780` — `13,346 B` (`13.0 KiB`) | `5,017 B` | `10` |
| `token-faq-split` | `800×500` — `16,258 B` (`15.9 KiB`) | `390×899` — `33,558 B` (`32.8 KiB`) | `8,141 B` | `17` |
| `token-features-asymmetric` | `800×500` — `16,690 B` (`16.3 KiB`) | `390×873` — `34,788 B` (`34.0 KiB`) | `6,519 B` | `10` |
| `token-hero-split` | `800×500` — `15,378 B` (`15.0 KiB`) | `390×831` — `22,400 B` (`21.9 KiB`) | `6,776 B` | `12` |
| `token-pricing-tiers` | `800×500` — `25,836 B` (`25.2 KiB`) | `390×1655` — `52,216 B` (`51.0 KiB`) | `9,515 B` | `12` |
| `token-product-landing` | `800×2805` — `134,698 B` (`131.5 KiB`) | `390×7000` — `230,244 B` (`224.8 KiB`) | `56,563 B` | `97` |
| `token-specs-architecture` | `800×500` — `27,682 B` (`27.0 KiB`) | `390×1228` — `56,858 B` (`55.5 KiB`) | `7,571 B` | `10` |
| `token-stats-ledger` | `800×500` — `12,818 B` (`12.5 KiB`) | `390×916` — `23,236 B` (`22.7 KiB`) | `4,563 B` | `7` |
| `token-studio-overview` | `800×2068` — `97,048 B` (`94.8 KiB`) | `390×5238` — `177,352 B` (`173.2 KiB`) | `34,567 B` | `64` |
| `token-workflow-tabs` | `800×500` — `20,438 B` (`20.0 KiB`) | `390×1016` — `33,940 B` (`33.1 KiB`) | `16,564 B` | `23` |

---

## 4. 4-Viewport Live QA Matrix (`40/40` Passed)

All 10 templates verified across `1440×900`, `1024×768`, `390×844`, and `320×568` (`HTTP 200`, `0px` horizontal overflow, zero broken images, zero non-favicon errors):

| Slug | `1440×900` | `1024×768` | `390×844` | `320×568` | Headings (`h1` / `h2`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `token-cta-contrast` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=0`, `h2=1` |
| `token-faq-split` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=0`, `h2=1` |
| `token-features-asymmetric` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=0`, `h2=1` |
| `token-hero-split` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=1`, `h2=0` |
| `token-pricing-tiers` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=0`, `h2=1` |
| `token-product-landing` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=1`, `h2=7` |
| `token-specs-architecture` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=0`, `h2=1` |
| `token-stats-ledger` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=0`, `h2=1` |
| `token-studio-overview` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=1`, `h2=5` |
| `token-workflow-tabs` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=0`, `h2=1` |
