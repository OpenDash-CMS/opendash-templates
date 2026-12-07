# OpenDash Templates (`opendash-templates`)

Design research workspace, multi-style review framework, and portable **`CloudLibraryV1`** template collections for [OpenDash CMS](https://github.com/OpenDash-CMS/opendash-cms).

- **Authoring & Design Review Rules:** [AGENTS.md](AGENTS.md)
- **Research Workflow & Brief Template:** [research/README.md](research/README.md) · [research/TEMPLATE-BRIEF.md](research/TEMPLATE-BRIEF.md)
- **Cloud Library Package Spec:** [library/README.md](library/README.md)

## Repository Structure

```text
opendash-templates/
├── .agents/
│   └── skills/
│       ├── README.md                # Bundled design skill manifest & upstream tracking
│       └── ui-ux-pro-max/           # Searchable UI/UX styles, palettes, typography & UX rules
├── AGENTS.md                        # CloudLibraryV1 guardrails & 4-lens Design Review gates
├── README.md                        # Overview & authoring/validation/packaging quickstart
├── research/
│   ├── README.md                    # Collection brief, block mapping & critique workflow
│   └── TEMPLATE-BRIEF.md            # Reusable brief & 4-lens scorecard template
├── library/
│   ├── README.md                    # CloudLibraryV1 JSON & asset limits reference
│   ├── categories.json              # 10 canonical section & page categories
│   ├── collections.json             # Curated template collections
│   ├── items/                       # Portable CloudTemplatePackageRawV1 JSON items
│   ├── assets/                      # Self-contained .webp/.png/.jpg assets ($media:<key>)
│   └── previews/                    # Captured desktop (800w) & mobile (390w) .webp previews
├── scripts/
│   └── cloud_pack.py                # Validate, compute SHA-256 assets, build feeds & Hub ZIPs
└── dist/                            # (.gitignore) Built static feeds & Hub import ZIPs
```

## Quickstart

### 1. Research & Design a Collection

Copy [research/TEMPLATE-BRIEF.md](research/TEMPLATE-BRIEF.md) to `research/<collection-slug>/brief.md`, lock the aesthetic direction and anti-slop guardrails, and map every section to portable OpenDash `core/*` blocks.

Use the bundled [`ui-ux-pro-max`](.agents/skills/ui-ux-pro-max/SKILL.md) design intelligence skill to generate a palette, font pairing, and anti-pattern baseline for each collection:

```bash
python3 .agents/skills/ui-ux-pro-max/scripts/search.py "bento saas developer tools" --design-system -p "OpenDash Bento"
```

### 2. Export from Studio or Author into `library/`

Use your sibling OpenDash binary (`OPENDASH_BIN` or `../opendash-cms/cms/target/debug/opendash`) to export a pattern or page crafted in Studio directly into `library/`:

```bash
# macOS / Linux
export OPENDASH_BIN="${OPENDASH_BIN:-../opendash-cms/cms/target/debug/opendash}"
"$OPENDASH_BIN" cloud-library export \
  --source page:<slug> \
  --out library \
  --category landing \
  --collection bento-saas
```

```powershell
# Windows PowerShell
$OPENDASH_BIN = if ($env:OPENDASH_BIN) { $env:OPENDASH_BIN } else { "..\opendash-cms\cms\target\debug\opendash.exe" }
& $OPENDASH_BIN cloud-library export `
  --source page:<slug> `
  --out library `
  --category landing `
  --collection bento-saas
```

To generate a verified `assets[]` JSON entry for a manually added image inside `library/assets/`:

```bash
python3 scripts/cloud_pack.py asset-entry library/assets/hero-visual.webp --title "Hero Visual" --alt "Editorial studio workspace"
```

### 3. Validate, Capture Previews & Package

```bash
# Run built-in CLI self-tests
python3 scripts/cloud_pack.py --self-test

# Validate catalog & items (pass --allow-empty before the first item is added)
python3 scripts/cloud_pack.py check --allow-empty
python3 scripts/cloud_pack.py check

# Capture real Desktop (800w) & Mobile (390w) WebP previews via isolated OpenDash CMS
python3 ../opendash-cms/cms/scripts/capture-cloud-library-previews.py --source-dir library

# Build static feed (index.json + items/ + assets/ + previews/)
python3 scripts/cloud_pack.py build --out dist/feed

# Package individual .zip bundles ready for OpenDash Hub "Import Cloud ZIP"
python3 scripts/cloud_pack.py pack-zip --all --out dist/zips
```
