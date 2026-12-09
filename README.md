# OpenDash Templates (`opendash-templates`)

Design research workspace, multi-style review framework, and portable **`CloudLibraryV1`** template collections for [OpenDash CMS](https://github.com/OpenDash-CMS/opendash-cms).

- **Authoring & Design Review Rules:** [AGENTS.md](AGENTS.md)
- **EGM Design Specifications:** [docs/designs/SITEMAP.md](docs/designs/SITEMAP.md)
- **Research Workflow & Brief Template:** [research/README.md](research/README.md) · [research/TEMPLATE-BRIEF.md](research/TEMPLATE-BRIEF.md)
- **Cloud Library Package Spec:** [library/README.md](library/README.md)

## Repository Structure

```text
opendash-templates/
├── .agents/
│   └── skills/
│       ├── README.md                    # Bundled design & EGM skill manifest
│       ├── opendash-templates-elephant/ # EGM context loader & research bridge skill
│       └── ui-ux-pro-max/               # Searchable UI/UX styles, palettes, typography & UX rules
├── AGENTS.md                            # EGM workflow, CloudLibraryV1 guardrails & 4-lens Design Review
├── README.md                            # Overview & authoring/validation/packaging quickstart
├── docs/designs/                        # EGM design specs & SITEMAP.md (linked to research/)
├── research/
│   ├── README.md                        # Collection brief, block mapping & critique workflow
│   └── TEMPLATE-BRIEF.md                # Reusable brief & 4-lens scorecard template
├── library/
│   ├── README.md                        # CloudLibraryV1 JSON & asset limits reference
│   ├── categories.json                  # 10 canonical section & page categories
│   ├── collections.json                 # Curated template collections
│   ├── items/                           # Portable CloudTemplatePackageRawV1 JSON items
│   ├── assets/                          # Self-contained .webp/.png/.jpg assets ($media:<key>)
│   └── previews/                        # Captured desktop (800w) & mobile (390w) .webp previews
├── scripts/
│   ├── check-plans.py                   # Markdown links & EGM spec gate validator
│   └── cloud_pack.py                    # Validate, compute SHA-256 assets, build feeds & Hub ZIPs
└── dist/                                # (.gitignore) Built static feeds & Hub import ZIPs
```

## Quickstart

### 1. Research & Design a Collection

Copy [research/TEMPLATE-BRIEF.md](research/TEMPLATE-BRIEF.md) to `research/<collection-slug>/brief.md`, lock the aesthetic direction and anti-slop guardrails, and map every section to portable OpenDash `core/*` blocks.

Use the bundled [`ui-ux-pro-max`](.agents/skills/ui-ux-pro-max/SKILL.md) design intelligence skill to generate a palette, font pairing, and anti-pattern baseline for each collection:

```bash
python3 .agents/skills/ui-ux-pro-max/scripts/search.py "bento saas developer tools" --design-system -p "OpenDash Bento"
```

### 2. Author Templates into `library/`

#### Option A (Recommended): Build Visually in an Isolated Studio Site & Export

Spin up a temporary OpenDash Studio site **outside** this repository (so `.sqlite` databases never enter the workspace), craft your `Pattern` (`kind: "section"`) or Builder `Page` (`kind: "page"`) visually, and export it straight into `library/`. The exporter automatically copies referenced uploads into `library/assets/`, computes `sha256` digests, rewrites local 64-hex `media_id` values into `"$media:<key>"` placeholders, and enforces `core/*` portability:

```bash
# macOS / Linux
export OPENDASH_BIN="${OPENDASH_BIN:-../opendash-cms/cms/target/debug/opendash}"
export STUDIO_SITE="${STUDIO_SITE:-/tmp/opendash-studio}"

# 1. Initialize & launch an isolated Studio site
"$OPENDASH_BIN" init "$STUDIO_SITE" --port 18890
"$OPENDASH_BIN" --site "$STUDIO_SITE" serve --port 18890 --open

# 2. Export a Pattern (pattern:<slug>) or Page (page:<slug>) into library/
"$OPENDASH_BIN" cloud-library export \
  --site-root "$STUDIO_SITE" \
  --source page:<slug> \
  --out library \
  --category landing \
  --collection bento-saas
```

```powershell
# Windows PowerShell
$OPENDASH_BIN = if ($env:OPENDASH_BIN) { $env:OPENDASH_BIN } else { "..\opendash-cms\cms\target\debug\opendash.exe" }
$STUDIO_SITE = if ($env:STUDIO_SITE) { $env:STUDIO_SITE } else { Join-Path $env:TEMP "opendash-studio" }

# 1. Initialize & launch an isolated Studio site
& $OPENDASH_BIN init $STUDIO_SITE --port 18890
& $OPENDASH_BIN --site $STUDIO_SITE serve --port 18890 --open

# 2. Export a Pattern (pattern:<slug>) or Page (page:<slug>) into library/
& $OPENDASH_BIN cloud-library export `
  --site-root $STUDIO_SITE `
  --source page:<slug> `
  --out library `
  --category landing `
  --collection bento-saas
```

#### Option B: Author or Fine-Tune JSON Directly in `library/`

Edit or create portable `CloudTemplatePackageRawV1` JSON directly at `library/items/<slug>.json`. When adding or replacing an image manually inside `library/assets/`, generate a verified `assets[]` snippet with exact `sha256` and `mime_type`:

```bash
python3 scripts/cloud_pack.py asset-entry library/assets/hero-visual.webp --title "Hero Visual" --alt "Editorial studio workspace"
```

### 3. Validate & Capture Previews (Canonical `library/` Source)

Treat `library/` (`items/`, `assets/`, `previews/`) as the canonical source of truth:

```bash
# Run built-in CLI self-tests
python3 scripts/cloud_pack.py --self-test

# Validate catalog & items (pass --allow-empty before the first item is added)
python3 scripts/cloud_pack.py check --allow-empty
python3 scripts/cloud_pack.py check

# Capture real Desktop (800w) & Mobile (390w) WebP previews via isolated OpenDash CMS
python3 ../opendash-cms/cms/scripts/capture-cloud-library-previews.py --source-dir library
```

> **Note on `dist/` Packaging & Hub Publishing:** Static `dist/` builds (`build` and `pack-zip`) are optional for now while `opendashcms.com` finalizes its Cloud Library Hub logic. Future releases are planned for agents to upload and publish templates directly from `library/` to `opendashcms.com` via Hub REST API & MCP:
>
> ```bash
> # Optional local static feed / Hub ZIP packaging
> python3 scripts/cloud_pack.py build --out dist/feed
> python3 scripts/cloud_pack.py pack-zip --all --out dist/zips
> ```
