# Bundled Agent Skills (`.agents/skills/`)

This directory holds version-controlled Antigravity / agent skills synced across macOS and Windows via `opendash-workspace`.

## Installed Skills

| Skill | Version | License | Upstream Source | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| [`opendash-templates-elephant`](opendash-templates-elephant/SKILL.md) | `1.0.0` | Internal | `opendash-templates` EGM | Context loader for `CloudLibraryV1` EGM specs, `research/` bridge, and Goldfish reviews |
| [`ui-ux-pro-max`](ui-ux-pro-max/SKILL.md) | `v2.15.0` | `MIT` | [`nextlevelbuilder/ui-ux-pro-max-skill`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) (`10228aa6ab781b803a3f3fe9e47c19344376d728`) | Local BM25 search across UI styles, industry palettes, font pairings, UX guidelines, and design-system generation |

## Quick Usage

```bash
# Generate a full collection design system into research/
python3 .agents/skills/ui-ux-pro-max/scripts/search.py \
  "bento saas developer tools" --design-system -p "OpenDash Bento" \
  --persist --output-dir research

# Query targeted UX, style, typography, or color rules during design review
python3 .agents/skills/ui-ux-pro-max/scripts/search.py "editorial typography hierarchy" --domain typography
python3 .agents/skills/ui-ux-pro-max/scripts/search.py "accessibility contrast focus" --domain ux

# Validate upstream CSV/JSON skill datasets
python3 .agents/skills/ui-ux-pro-max/scripts/validate_data.py
```

## Updating from Upstream

Re-sync from [`nextlevelbuilder/ui-ux-pro-max-skill`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) using `git -c core.autocrlf=false` sparse checkout of `.claude/skills/ui-ux-pro-max/` + `LICENSE` (omitting `scripts/tests/` and `__pycache__/`), update the commit SHA above, and run `validate_data.py` before committing.
