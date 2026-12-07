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

## 2. Planned Template Matrix (`section` & `page`)

| Slug | Kind (`section` \| `page`) | Category | `core/*` Blocks Used | Assets (`$media:<key>`) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `<slug-1>` | `section` | `hero` | `core/section`, `core/row`, `core/column`, `core/heading`, `core/text`, `core/button`, `core/image` | `hero_visual` | `Planned` |
| `<slug-2>` | `page` | `landing` | `core/section`, `core/bento-grid`, `core/pricing-card`, `core/faq` | `hero_visual`, `bento_main` | `Planned` |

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
| **A. Aesthetic Cohesion** | Distinct style voice, intentional restraint, zero AI clichés | `[ ]` |
| **B. Hierarchy & Rhythm** | Single focal point per band, crisp contrast between display & body, balanced `grid_12` spans | `[ ]` |
| **C. Responsive & A11y** | `0px` overflow at `1440px`, `1024px`, `390px`, `320px`; WCAG `>= 4.5:1` contrast; `>= 44×44px` targets | `[ ]` |
| **D. Multi-Theme & CMS Fit** | Imports cleanly via `/api/admin/cloud-library/import`, survives theme switching, crisp `800w` & `390w` `.webp` previews | `[ ]` |
