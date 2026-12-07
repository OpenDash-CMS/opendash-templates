# Template Research Workspace (`research/`)

Use this directory to research visual styles, benchmark patterns, map OpenDash `core/*` blocks, and record multi-lens design critiques before authoring JSON packages in `library/items/`.

## Suggested Structure

```text
research/
├── README.md                     # Research workflow and hygiene rules
├── TEMPLATE-BRIEF.md             # Copy-ready collection & design review template
└── <collection-slug>/
    ├── brief.md                  # Target persona, aesthetic direction, block & token mapping
    ├── review-notes.md           # Findings from 4-lens critique & 4-viewport visual QA
    └── refs/                     # Local reference screenshots (.webp/.png, optional)
```

## Authoring Workflow

1. **Define Collection Brief:** Copy `research/TEMPLATE-BRIEF.md` to `research/<collection-slug>/brief.md`. Lock the niche, visual style, typography rhythm, surface alternation, and planned `section` vs `page` matrix before touching JSON.
2. **Verify `core/*` Capabilities:** Probe live block schemas from the sibling OpenDash binary (`"$OPENDASH_BIN" docs --ai`) or `opendash://blocks/digest` instead of guessing block IDs or props.
3. **Design & Author:** Build templates visually in an isolated OpenDash Studio site and export via `"$OPENDASH_BIN" cloud-library export`, or author portable `CloudLibraryV1` JSON directly into `library/items/<slug>.json`.
4. **Critique & Capture Previews:** Run static validation (`python3 scripts/cloud_pack.py check`), capture real desktop/mobile `.webp` previews in an isolated CMS instance, and log the 4-lens Design Review scorecard in `review-notes.md`.

## Hygiene Rules

- Never commit raw Google Stitch HTML exports or expiring signed download URLs.
- Never include real credentials, bearer tokens, `.sqlite` databases, or fabricated metrics/testimonials in briefs or templates.
