# Collection Brief: Token-First Starter

- **Collection Slug:** `token-first-starter`
- **Target Niches:** Open-source & B2B software platforms, product engineering teams, technical documentation portals, and clean company/studio sites needing universal, theme-agnostic building blocks.
- **Primary Aesthetic Style:** Minimalism & Swiss Architectural Grid (`ui-ux-pro-max` baseline: `variance=3`, `density=4` — disciplined 12-column proportions, crisp typographic hierarchy, semantic surface alternation, zero decorative clutter).
- **Reference Sources:**
  - Local Design Intelligence Baseline: `research/design-system/token-first-starter/MASTER.md` *(palette/font pairs used strictly as design-brief reference; zero external font/CDN imports in `library/items/`)*
  - OpenDash Built-in Block Schemas: `../opendash-cms/cms/crates/opendash-server/src/builtin_blocks/*/block.json`

---

## 1. Visual Direction & Anti-Slop Guardrails

- **Core Visual Thesis (1 sentence):** Clean Swiss-grid structural foundations where hierarchy comes strictly from typographic scale jumps, generous vertical rhythm (`spacing_y: "lg" | "xl"`), and semantic surface alternation (`default` -> `alt` -> `contrast`) — adapting effortlessly to any active OpenDash theme's `--od-*` tokens without hardcoded color overrides.
- **Typography & Hierarchy Strategy:**
  - **Page Lead (`h1`):** Single `core/heading` (`level: "h1"`, `size: "5xl"` or `"4xl"`, `weight: "bold"`, `tracking: "tight"`, `line_height: "tight"`) reserved strictly for the Hero or top-of-page opener.
  - **Section Leads (`h2`):** `core/heading` (`level: "h2"`, `size: "3xl"`, `weight: "bold"`) paired with `core/text` (`font_size: "lg"` or default, `tone: "lead" | "muted"`, `max_width: "prose"` enforcing a `60–75ch` reading measure).
  - **Sub-items (`h3`):** `size: "xl"` or `"lg"`, `weight: "semibold"`.
  - **Eyebrow Restraint:** Limit `core/badge` (`variant: "subtle" | "outline"`) to genuine metadata cues (e.g., release version in Hero or recommended plan tag in Pricing) — never stamp a `sparkles` badge above every section.
- **Surface & Depth Rhythm:**
  - Alternate full-bleed band surfaces cleanly across multi-section pages: `default` (with subtle `bg_gradient: "surface_fade"` or `"brand_soft"` on Hero only) -> `default` with `border: "both"` (Stats Ledger) -> `alt` (Workflow / Pricing) -> `default` (Specs / FAQ) -> `contrast` (Final CTA).
  - Avoid nested card-in-card borders: place `core/feature-list`, `core/spec-list`, and `core/accordion` directly inside `core/column` containers rather than wrapping them inside extra bordered `core/card` shells.
- **Explicit Anti-Slop Bans:**
  - [x] Zero hardcoded `bg_color` / raw hex overrides on sections or typography — 100% semantic `--od-*` token inheritance
  - [x] Zero gratuitous purple/blue neon gradients, floating glassmorphism pills, or emoji icons
  - [x] Zero triple-nested card borders or repetitive centered 3-column icon-tile grids on consecutive sections
  - [x] Zero `lorem ipsum` or fabricated star ratings, invented customer portraits/reviews, fake enterprise logo walls, or unverified KPI claims

---

## 2. Planned Template Matrix (`section` & `page`)

> **Namespace Note:** Uses the `token-*` slug prefix so every package is self-identifying and avoids colliding with early prototype items in `../opendash-cms/cms/cloud-library/items/`. Six of the eight sections require **0 images**, proving pure token-first resilience before media is added.

| Slug | Kind (`section` \| `page`) | Category | Verified `core/*` Blocks Used | Assets (`$media:<key>`) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `token-hero-split` | `section` | `hero` | `core/section`, `core/row` (`grid_12` `7/5`), `core/column`, `core/stack`, `core/badge`, `core/heading` (`h1`), `core/text`, `core/button`, `core/image` | `starter_workspace_ui` | `Ready` |
| `token-features-asymmetric` | `section` | `features` | `core/section`, `core/row` (`grid_12` `4/8`), `core/column`, `core/stack`, `core/heading` (`h2`), `core/text`, `core/button`, `core/feature-list` (`columns: 2`) | *(none — 0 assets)* | `Ready` |
| `token-workflow-tabs` | `section` | `features` | `core/section` (`surface: "alt"`), `core/stack`, `core/heading` (`h2`), `core/text`, `core/tabs`, `core/tab-panel`, `core/row` (`6/6`), `core/column`, `core/spec-list`, `core/image` | `starter_workspace_ui`, `starter_workflow_diagram`, `starter_publish_preview` | `Ready` |
| `token-stats-ledger` | `section` | `stats` | `core/section` (`border: "both"`), `core/row` (`grid_12` `7/5`), `core/column`, `core/heading` (`h2`), `core/text`, `core/stats` (`columns: 4`) | *(none — 0 assets)* | `Ready` |
| `token-specs-architecture` | `section` | `specs` | `core/section`, `core/stack`, `core/heading` (`h2`), `core/text`, `core/row` (`equal` `2`), `core/column`, `core/spec-list` | *(none — 0 assets)* | `Ready` |
| `token-pricing-tiers` | `section` | `pricing` | `core/section` (`surface: "alt"`), `core/stack`, `core/heading` (`h2`), `core/text`, `core/row` (`equal` `3`), `core/column`, `core/pricing-card` | *(none — 0 assets)* | `Ready` |
| `token-faq-split` | `section` | `faq` | `core/section`, `core/row` (`grid_12` `4/8`), `core/column`, `core/stack`, `core/heading` (`h2`), `core/text`, `core/button`, `core/accordion`, `core/accordion-item` | *(none — 0 assets)* | `Ready` |
| `token-cta-contrast` | `section` | `cta` | `core/section` (`surface: "contrast"`, `spacing_y: "xl"`), `core/row` (`grid_12` `8/4`), `core/column`, `core/stack`, `core/heading` (`h2`), `core/text`, `core/button` | *(none — 0 assets)* | `Ready` |
| `token-product-landing` | `page` | `landing` | Composes `h1` Split Hero -> Stats Ledger -> Asymmetric Capabilities -> Workflow Tabs -> Collection Milestones (`core/spec-list` `cards` `2`-col) -> 3-Tier Pricing -> Split FAQ -> Contrast CTA | `starter_workspace_ui`, `starter_workflow_diagram`, `starter_publish_preview` | `Ready` |
| `token-studio-overview` | `page` | `landing` | Composes `h1` Architectural Overview Hero -> Core Design Principles (`core/card` `equal` `3`-col) -> Specification Matrix (`core/spec-list` `specs` `equal` `2`-col) -> Multi-Viewport QA Standard (`core/image` + `core/feature-list`) -> Focus Tracks (`core/spec-list` `table`) -> Contrast CTA *(0 fake avatars/reviews)* | `starter_workspace_ui`, `starter_publish_preview` | `Ready` |

---

## 3. Slot-Driven Asset Plan (`Layout-First -> Assets Second`)

Following the **Layout-First, Slot-Driven Assets** workflow, all 10 templates share just **3 cohesive `.webp` visuals** created only after the Studio layout skeletons confirm exact slot geometry:

| `$media:<key>` | Target Path | Aspect Ratio & Size | Surface Context | Visual Brief & Accessible `alt` |
| :--- | :--- | :--- | :--- | :--- |
| `starter_workspace_ui` | `library/assets/starter-workspace-ui.webp` | `16:9` (`1600×900`, `72.5 KiB`) | `default` & `alt` (neutral hairline frame, no harsh white halo) | Clean Swiss wireframe/UI schematic of the OpenDash Studio block canvas & token inspector. **Alt:** `"OpenDash Studio visual block tree, 12-column canvas, and semantic design token inspector"` |
| `starter_workflow_diagram` | `library/assets/starter-workflow-diagram.webp` | `16:9` (`1600×900`, `51.8 KiB`) | `alt` & `default` | Architectural schematic showing authoring -> validation -> multi-theme token rendering pipeline. **Alt:** `"Architectural diagram mapping one portable Core block AST across light, editorial, and dark theme tokens"` |
| `starter_publish_preview` | `library/assets/starter-publish-preview.webp` | `16:9` (`1600×900`, `37.2 KiB`) | `alt` & `default` | Responsive desktop and mobile viewport split verification preview card. **Alt:** `"Synchronized desktop 1440px and mobile 390px viewport layout verification schematic"` |

---

## 4. Portable Block & Token Notes

- **Token-First Props:** Rely exclusively on semantic `surface` (`default`, `alt`, `contrast`), `spacing_y` (`md`, `lg`, `xl`), `content_width` (`boxed`, `wide`), `border` (`none`, `top`, `bottom`, `both`), and `tone` (`primary`, `neutral`, `lead`, `muted`) so every template adapts cleanly across active OpenDash themes.
- **Portability Verification:**
  - [x] Zero blocks from `FORBIDDEN_CLOUD_BLOCKS` (`core/pattern-ref`, `core/contact-form`, `core/template-part`, `core/entry-*`, `core/archive-*`, `core/taxonomy-filter`, `core/search-*`, `core/menu`, `core/site-brand`, `core/video`, `core/html`, `core/toc`, `core/breadcrumbs`, `core/language-switcher`)
  - [x] Zero `core/list` query dependencies; portable `core/spec-list` and `core/card` replace dynamic queries so both `page` starters render self-contained out of the box
  - [x] All assets `<= 8 MiB` (`image/webp`, `<= 72.5 KiB` each), `<= 3` per item (`<= 24` cap), `0` orphan keys, descriptive `alt` text set

---

## 5. 4-Lens Design Review Scorecard

| Lens | Focus Criteria | Pass / Notes |
| :--- | :--- | :--- |
| **A. Aesthetic Cohesion** | Distinct Swiss architectural voice, restrained badges, zero AI clichés or fake social proof | `[x] Verified — Swiss grid discipline, semantic surfaces only, zero hex/lorem/fake social proof` |
| **B. Hierarchy & Rhythm** | Single focal point per band, crisp `h1` -> `h2` -> body jump, `60–75ch` prose measure, balanced `grid_12` spans | `[x] Verified — single h1 in heroes/pages, h2–h3 downstream, 65ch prose measure, clean 7/5, 4/8, 6/6, 8/4 splits` |
| **C. Responsive & A11y** | `0px` overflow at `1440px`, `1024px`, `390px`, `320px`; WCAG `>= 4.5:1` contrast; `>= 44×44px` targets | `[x] Verified — 40/40 checks 0px overflow; size="lg" CTAs >= 44px tall; see review-notes.md` |
| **D. Multi-Theme & CMS Fit** | `cloud_pack.py check` pass, isolated `/api/admin/cloud-library/import` pass, crisp `800w` & `390w` `.webp` previews | `[x] Verified — cloud_pack.py + upstream check pass, 20 WebP previews wired, CLI export round-trip OK` |
