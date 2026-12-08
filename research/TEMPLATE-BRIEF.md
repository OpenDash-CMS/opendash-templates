# Collection Brief: `<Collection Title>`

- **Collection Slug:** `<collection-slug>`
- **Target Niches:** `<e.g., AI Developer Tools, Boutique Hospitality, Editorial Agency>`
- **Primary Aesthetic Style:** `<e.g., Swiss Grid, Warm Vintage Craft, Dark Neo-Editorial, Bento SaaS>`
- **Reference Sources:** `<Stitch project ID / Mobbin flow / Figma URL / Live inspiration>`

---

## 1. Visual Direction & Anti-Slop Guardrails

- **Core Visual Thesis (1 sentence):** `<What makes this collection recognizable in 3 seconds?>`
- **Typography & Hierarchy Strategy:** `<Scale jump from display h1/h2 to body, tracking, measure 60–75ch>`
- **Surface & Depth Rhythm:** `<How surfaces alternate: default -> muted -> contrast -> brand_soft without nested card soup>`
- **Explicit Anti-Slop Bans:**
  - [ ] No gratuitous purple/blue SaaS gradients or generic floating glassmorphism pills
  - [ ] No triple-nested card borders or repetitive 3-column icon-tile grids on every section
  - [ ] No `lorem ipsum` or fabricated star ratings, review counts, client logos, or KPI benchmarks
  - [ ] No badge-eyebrow + arrow-CTA template cloning across unrelated niches

---

## 1.5. Architectural DNA & `ui-ux-pro-max` Structural Translation

### Architectural DNA (Must Be Unique vs. Sibling Collections)

| Axis | Specification |
| :--- | :--- |
| **Hero Archetype** | `<e.g., Centered radial spotlight stage / Full-bleed banner / Centered print masthead>` |
| **Container Width Profile** | `<Distribution of narrow / boxed / wide / bleed — avoid 100% wide cloning>` |
| **Corner Grammar (`radius`)** | `<none / sm-md / lg / xl-2xl / full>` |
| **Button Voice** | `<variant + radius — reserve primary SaaS buttons for SaaS collections>` |
| **Dominant Surface Rhythm** | `<light-first / contrast-first / paper+hairlines / full-bleed photo bands>` |
| **Typography Voice** | `<weight, font_family (heading/body/mono), italic, decoration, align>` |
| **Collection-Specific Bans** | `<Elements explicitly forbidden in this collection to preserve distinctness>` |

### `ui-ux-pro-max` → Portable `core/*` Structural Translation

| `ui-ux-pro-max` Query & Match | Design Dials (`Variance` / `Density`) | Non-Portable Spec (Reference Only) | Portable `core/*` Translation |
| :--- | :--- | :--- | :--- |
| `<e.g., --domain style / --domain landing>` | `<e.g., Variance 6/10, Density 3/10>` | `<Hex colors, Google Font names (never put in JSON)>` | `<section content_width/bleed/spacing_y, radius, card surface_style, divider/banner/spec-list choices>` |

---

## 2. Planned Template Matrix (`section` & `page`)

| Slug | Kind (`section` \| `page`) | Category | `core/*` Blocks Used | Assets (`$media:<key>`) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `<slug-1>` | `section` | `hero` | `<archetype-specific blocks>` | `hero_visual` | `Planned` |
| `<slug-2>` | `page` | `landing` | `<multi-band composition matching DNA>` | `hero_visual`, `feature_visual` | `Planned` |

---

## 3. Portable Block & Token Notes

- **Token-First Props:** Rely on semantic `surface`, `spacing_y`, `content_width`, and theme token mappings (`--od-*`) so every template adapts cleanly across active OpenDash themes.
- **Portability Verification:**
  - [ ] Zero blocks from `FORBIDDEN_CLOUD_BLOCKS` (`core/pattern-ref`, `core/contact-form`, `core/menu`, `core/entry-*`, `core/toc`, etc.)
  - [ ] `core/list` used only inside `kind: "page"` items
  - [ ] All assets `<= 8 MiB` (`image/webp`, `image/png`, `image/jpeg`), `<= 24` per item, descriptive `alt` text set

---

## 4. 4-Lens Design Review Scorecard

| Lens | Focus Criteria | Pass / Notes |
| :--- | :--- | :--- |
| **A. Aesthetic Cohesion** | Distinct style voice, intentional restraint, zero AI clichés, passes `cloud_pack.py diversity` & side-by-side silhouette QA | `[ ]` |
| **B. Hierarchy & Rhythm** | Single focal point per band, crisp contrast between display & body, balanced `grid_12` spans | `[ ]` |
| **C. Responsive & A11y** | `0px` overflow at `1440px`, `1024px`, `390px`, `320px`; WCAG `>= 4.5:1` contrast; `>= 44×44px` targets | `[ ]` |
| **D. Multi-Theme & CMS Fit** | Imports cleanly via `/api/admin/cloud-library/import`, survives theme switching, crisp `800w` & `390w` `.webp` previews | `[ ]` |
