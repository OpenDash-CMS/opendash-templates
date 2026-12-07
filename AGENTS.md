# Agent Guidelines for `opendash-templates`

This repository hosts design research, collection briefs, and portable **`CloudLibraryV1`** template packages for [OpenDash CMS](https://github.com/OpenDash-CMS/opendash-cms). Review [README.md](README.md), [library/README.md](library/README.md), and [research/README.md](research/README.md) before authoring templates.

## 1. `CloudLibraryV1` Portability & Honesty Guardrails

- **Core-Only Portable Blocks:** Every node in `document.blocks` must use `core/*` blocks. Never include site-bound or unsafe blocks in `FORBIDDEN_CLOUD_BLOCKS` (`core/pattern-ref`, `core/contact-form`, `core/template-part`, `core/entry-*`, `core/archive-*`, `core/taxonomy-filter`, `core/search-*`, `core/menu`, `core/site-brand`, `core/video`, `core/html`, `core/toc`, `core/breadcrumbs`, `core/language-switcher`). `core/list` is permitted **only** when `kind == "page"`.
- **Token-First Cross-Theme Design:** Prefer semantic Core props (`surface`, `spacing_y`, `content_width`, `tone`, `variant`, `bg_gradient`) over brittle inline overrides so templates adapt gracefully across any installed OpenDash theme.
- **Strict Media & Asset Contract:**
  - Reference bundled images solely via `"$media:<key>"` (`^[a-z0-9_-]{1,48}$`) matching `assets[].key`.
  - Keep every `assets[]` entry used (`0` orphan assets), `<= 24` assets per template, `<= 8 MiB` per file (`image/webp`, `image/png`, `image/jpeg`), `<= 48 MiB` total assets per item, and `<= 2 MiB` per item JSON.
  - Never leak 64-hex local `media_id` strings or reference external image/font/CSS CDNs.
- **Content Honesty:** Never use `lorem ipsum`, fake user reviews, invented star ratings, fabricated client logo walls, or unverified KPI claims. Write domain-authentic copy or clearly scoped starter placeholders.

## 2. Multi-Style Design Review & Live QA Gates

Every template or collection under `library/items/` should be reviewed through four lenses before shipping:

1. **Lens A — Aesthetic Cohesion & Anti-Slop:** Lock an explicit visual style in `research/<collection-slug>/brief.md` before building. Reject generic AI tropes (unmotivated purple gradients, triple-nested card wrappers, repetitive 3-up icon boxes on every band, badge-eyebrow + arrow-CTA spam).
2. **Lens B — Typography, Hierarchy & Spatial Rhythm:** Maintain one primary focal point per section, proper heading outline (`h1` reserved for hero/page lead; `h2`–`h4` for downstream sections), comfortable prose measure (`60–75ch`), and responsive `grid_12` spans (`desktop`, `tablet`, `mobile`, `stack_below`).
3. **Lens C — 4-Viewport Responsive & Accessibility Floor:** Confirm `0px` horizontal overflow (`scrollWidth <= innerWidth`) across `1440×900`, `1024×768`, `390×844`, and `320×568`, WCAG `>= 4.5:1` text contrast, `>= 44×44px` interactive targets, and descriptive `alt` text on every `assets[]` entry.
4. **Lens D — Validation, Isolated Import & Real Preview Capture:**
   - Run `python3 scripts/cloud_pack.py check` (or `--allow-empty` on an empty catalog) and resolve all errors.
   - Test `POST /api/admin/cloud-library/import` or Hub ZIP import (`dist/zips/<slug>.zip`) only against an **isolated temporary site** (`--site <temp_dir>` on an ephemeral port — never touch shared live/demo databases).
   - Capture real desktop (`800w`) and mobile (`390w`) `.webp` previews with `../opendash-cms/cms/scripts/capture-cloud-library-previews.py --source-dir library` before packing final releases.

## 3. Artifact & Git Hygiene

- Never commit `/dist/`, `*.zip`, raw Stitch HTML exports, expiring signed Stitch download URLs, credentials, bearer tokens, `.sqlite`/`.db` files, runtime logs, or machine-specific absolute paths.
- Keep `git diff --check` clean (LF endings, zero trailing whitespace) on every commit.

## 4. Binary & Schema Discovery

- **OpenDash CLI:** Resolve via `OPENDASH_BIN` or sibling checkout (`../opendash-cms/cms/target/debug/opendash` on macOS/Linux, `..\opendash-cms\cms\target\debug\opendash.exe` on Windows).
- **Schema Probe:** Run `"$OPENDASH_BIN" docs --ai` (or inspect `opendash://docs/ai`, `opendash://blocks/digest`, `opendash://schemas/builder`) before authoring new block layouts, and export Studio drafts with `"$OPENDASH_BIN" cloud-library export`.
- **Authoring Skills:** Install `opendash-theme-kit` from `../opendash-cms/cms/packages/opendash-theme-kit` when authoring/reviewing OpenDash UI outside `opendash-cms`.

### Bundled Design Intelligence (`.agents/skills/ui-ux-pro-max`)

- **Collection Design System Briefs:** Generate structured moodboard/design-system specs into `research/` before authoring templates:
  ```bash
  python3 .agents/skills/ui-ux-pro-max/scripts/search.py "<niche> <style>" --design-system -p "<Collection Name>" --persist --output-dir research
  ```
- **Targeted Design Review Lookups:** Query domain rules (`style`, `color`, `typography`, `ux`, `landing`) during 4-lens critiques:
  ```bash
  python3 .agents/skills/ui-ux-pro-max/scripts/search.py "<query>" --domain <style|color|typography|ux|landing>
  ```
- **OpenDash Portability Bridge:** Use `ui-ux-pro-max` font pairings, hex palettes, and layout patterns as design-brief intelligence only — never paste external `fonts.googleapis.com` or CDN links into `library/items/`, and always translate layouts into portable `core/*` block props and `"$media:<key>"` local assets.
