# Collection Brief: Nonprofit Impact

- **Collection Slug:** `nonprofit-impact`
- **Status:** `Ready` (`10` templates built & verified, `40/40` 4-viewport QA PASS, Visual QA `OVERALL: PASS`)
- **Target Niches:** Climate conservation initiatives, watershed & forestry foundations, civic transparency programs, and community impact nonprofits.
- **Primary Aesthetic Style:** Grounded Transparency Documentary (`ui-ux-pro-max` baseline: `Organic Biophilic` + `Accessible & Ethical` + `Trust & Authority + Conversion`, `variance=5`, `density=5` — **`boxed`** mission-first stacked hero with **3-column `core/stats` transparency bar ABOVE a wide `16:9` field documentary photo**, accessible `md` corners, 2-col embedded `spec-list` giving cards, high-contrast audited allocation ledger, `core/slider` field stories, and boxed centered dark `contrast` partner CTA).
- **Reference Sources:**
  - Cross-Collection Contract: `research/DIFFERENTIATION-MATRIX.md`
  - Local Design Intelligence Baseline: `research/design-system/nonprofit-impact/MASTER.md` *(palette `#059669` / `#ECFDF5` and Fira Code + Fira Sans referenced for design-brief intelligence only; zero hardcoded hex colors or CDN links in `library/items/`)*
  - OpenDash Built-in Block Schemas: `../opendash-cms/cms/crates/opendash-server/src/builtin_blocks/*/block.json`

---

## 1. Visual Direction & Anti-Slop Guardrails

- **Core Visual Thesis (1 sentence):** Documentary civic credibility where transparency leads the fold: left-aligned `boxed` mission statement + audited sample impact metrics sitting immediately above a grounded `16:9` field photograph (`md` radius), paired with `core/feature-list` program pillars, `core/spec-list` fund breakdown ledgers, and accessible `>= 44×44px` participation paths.
- **Typography & Hierarchy Strategy:** Straightforward `bold` sans display (`align: "left"`), high-clarity metric callouts (`Fira Code`-inspired clean numerical alignment), and plain accessible prose (`min 16px` equivalent body, `>= 4.5:1` / `7:1`-minded contrast pairs).
- **Surface & Depth Rhythm:** Grounded `default` + calm `alt` sections alongside `bleed` `contrast` annual telemetry bands (**`0% wide`**).
- **Explicit Anti-Slop Bans:**
  - [x] Zero `wide` sections (`boxed` and `bleed` only)
  - [x] Zero `core/pricing-card` SaaS comparison tables and zero `core/badge` promo tags
  - [x] Zero greenwashing claims, fake partner logo walls, or invented financial audits — every annual-report percentage and metric is framed honestly as customizable starter template placeholder data

---

## 1.5. Architectural DNA & `ui-ux-pro-max` Structural Translation

### Architectural DNA (Verified Unique vs. Sibling Collections)

| Axis | Specification |
| :--- | :--- |
| **Hero Archetype** | **`boxed`** **`surface: "default"`** stacked mission + **top 3-col `core/stats` bar ABOVE a `16:9` `md`-radius field documentary photo** (`h1` `bold` left-aligned, **`primary`** **`md`** CTA) -> Hero signature `('boxed', 'default', 'stacked', False, False, 'left', 'bold', ('primary', 'md'))` |
| **Container Width Profile** | **`0% wide`** (~80% `boxed`, ~20% `bleed`) |
| **Corner Grammar (`radius`)** | Documentary grounded **`md`** (`6px`–`8px`) across buttons, cards, photos, and banners |
| **Button Voice** | Accessible **`primary`** action + **`outline`** annual report download (`radius: "md"`) |
| **Dominant Surface Rhythm** | High-trust `default` + `alt` alternating with grounded `bleed` `contrast` annual accountability band |
| **Typography Voice** | High-contrast accessible **`bold`** headings aligned left (`text-start`) with clear tabular accountability figures |
| **Collection-Specific Bans** | ZERO `wide` sections, ZERO `core/pricing-card`, ZERO `core/badge`, ZERO fabricated verified impact numbers without starter scope |

### `ui-ux-pro-max` → Portable `core/*` Structural Translation

| `ui-ux-pro-max` Query & Match | Design Dials (`Variance` / `Density`) | Non-Portable Spec (Reference Only) | Portable `core/*` Translation |
| :--- | :--- | :--- | :--- |
| `nonprofit climate civic organization impact transparency` (`--design-system -p "Nonprofit Impact"`) | `Variance 5/10`, `Density 5/10`, `Motion 3/10` | Nature green `#059669`, mint `#ECFDF5`, Fira Code + Fira Sans, calm reveal | `boxed` + `bleed` (`0% wide`), grounded `md` corners (`8px`), calm transition rhythm |
| `trust editorial documentary clean accessible` (`--domain style`) -> `accessible-and-ethical` + `editorial-grid-magazine` | `4.5:1`+ / `7:1` contrast mindset, `44×44px` hit targets, clear semantic flow | Explicit focus outlines, `16px+` readable body, documentary grid | Left-aligned semantic `h1 -> h2 -> h3`, large `lg` `md`-radius buttons, `core/feature-list` (`simple`) & `core/spec-list` clean rows |
| `Storytelling + Trust` (`--domain landing`) -> `trust-authority-conversion` | Hero (mission/credibility) -> Proof (stats & transparent allocation) -> Field Programs -> Clear Action CTA | Proof right near hero, transparent ledger | Top `core/stats` bar inside Hero -> `equal_rows: true` field program cards -> audited `spec-list` allocation -> `boxed`/`alt` solid `banner` CTA |

---

## 2. Built Template Matrix (`section` & `page`)

| Slug | Kind (`section` \| `page`) | Category | Verified `core/*` Blocks Used | Assets (`$media:<key>`) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `impact-hero-mission` | `section` | `hero` | `core/section` (`boxed`), `core/stack`, `core/heading` (`bold`, left), `core/text`, `core/button` (`primary`, `md`), `core/stats`, `core/image` (`16:9`, `md`) | `impact_watershed_restoration` | `Ready` |
| `impact-features-programs` | `section` | `features` | `core/section` (`boxed`, `alt`), `core/stack`, `core/heading`, `core/text`, `core/feature-list` (`simple`), `core/row` (`equal_rows: true`), `core/column`, `core/card` (`md`) | `impact_community_solar`, `impact_field_researchers` | `Ready` |
| `impact-stories-slider` | `section` | `social-proof` | `core/section` (`boxed`), `core/stack`, `core/heading`, `core/slider` (`slides_per_view: {"desktop":"2","tablet":"1","mobile":"1"}`), `core/slide`, `core/testimonial` (`rating: 0`) | *(none — 0 assets)* | `Ready` |
| `impact-stats-annual` | `section` | `stats` | `core/section` (`bleed`, `contrast`), `core/stack`, `core/heading`, `core/text`, `core/stats` (`divided`) | *(none — 0 assets)* | `Ready` |
| `impact-pricing-giving` | `section` | `pricing` | `core/section` (`boxed`), `core/stack`, `core/heading`, `core/text`, `core/row`, `core/column`, `core/card` (`md`), `core/spec-list`, `core/button` (`md`) | *(none — 0 assets)* | `Ready` |
| `impact-specs-allocation` | `section` | `specs` | `core/section` (`boxed`, `alt`), `core/stack`, `core/heading`, `core/text`, `core/spec-list` | *(none — 0 assets)* | `Ready` |
| `impact-faq-governance` | `section` | `faq` | `core/section` (`boxed`), `core/stack`, `core/heading`, `core/accordion` (`separated`), `core/accordion-item` | *(none — 0 assets)* | `Ready` |
| `impact-cta-partner` | `section` | `cta` | `core/section` (`boxed`, `default`), `core/banner` (`tone: "contrast"`, `text_scheme: "light"`, `content_layout: "stacked"`, `h_align: "center"`, `radius: "md"`), `core/stack`, `core/heading`, `core/text` (`tone: "default"`), `core/button` (`primary`, `md`) | *(none — 0 assets)* | `Ready` |
| `impact-climate-initiative` | `page` | `landing` | `core/section`, `core/stack`, `core/heading`, `core/text`, `core/button`, `core/stats`, `core/image`, `core/row` (`equal_rows: true`), `core/column`, `core/card`, `core/feature-list`, `core/spec-list`, `core/accordion`, `core/accordion-item`, `core/banner` | `impact_watershed_restoration`, `impact_community_solar`, `impact_field_researchers` | `Ready` |
| `impact-annual-report` | `page` | `landing` | `core/section`, `core/stack`, `core/heading`, `core/text`, `core/stats` (`divided`), `core/spec-list`, `core/slider`, `core/slide`, `core/testimonial` (`rating: 0`), `core/button`, `core/banner` | `impact_watershed_restoration` | `Ready` |

---

## 3. Shared Asset Manifest (`library/assets/`)

| `$media:<key>` | Target Path | Aspect Ratio, Size & Weight | Verified Accessible `alt` |
| :--- | :--- | :--- | :--- |
| `impact_watershed_restoration` | `library/assets/impact-watershed-restoration.webp` | `1600×900` (`16:9`) — `305.4 KiB` | `Morning documentary view of restored terraced watershed valley with clear stream wetlands, riparian saplings, and soft mist` |
| `impact_community_solar` | `library/assets/impact-community-solar.webp` | `1600×1200` (`4:3`) — `377.4 KiB` | `Rural timber-and-steel community pavilion topped with matte solar canopy beside landscaped rainwater bioswale terraces` |
| `impact_field_researchers` | `library/assets/impact-field-researchers.webp` | `1600×1200` (`4:3`) — `304.1 KiB` | `Documentary tabletop of brass ecological soil corer, pressed botanical fern specimen, wordless topographic map, and water sample jar` |

---

## 4. Portable Block & Token Notes

- **Surface & Text Legibility (`impact-cta-partner` & `impact-stats-annual`):** `impact-stats-annual` uses `core/stats variant="divided"` (`bg-od-surface` light cards inside dark `contrast` section), while `impact-cta-partner` uses a centered dark `contrast` `core/banner` (`text_scheme: "light"`, white `text tone="default"`, `primary` `md` button) inside a `boxed`/`default` section for strong contrast and distinct CTA silhouette.
- **Portability Verification:**
  - [x] Zero `FORBIDDEN_CLOUD_BLOCKS` and zero `core/social-follow`
  - [x] Zero `wide` sections (`boxed` & `bleed` only)
  - [x] All allocation ratios, hectarage, and program figures phrased transparently as illustrative annual-report placeholders

---

## 5. 4-Lens Design Review Scorecard

| Lens | Focus Criteria | Status |
| :--- | :--- | :--- |
| **A. Aesthetic Cohesion** | Documentary transparency lead with stats above wide photo; `diversity` + Visual QA (`OVERALL: PASS`) | `[x] Verified` |
| **B. Hierarchy & Rhythm** | Accessible `boxed` pacing, crisp `spec-list` allocation tables, equal-height `2×2` dispatches | `[x] Verified` |
| **C. Responsive & A11y** | `40/40` checks `0px` overflow across all 4 viewports; `>= 4.5:1` contrast on dark contrast & stat surfaces | `[x] Verified` |
| **D. Multi-Theme & CMS Fit** | Imports cleanly via `/api/admin/cloud-library/import` with crisp `800w` & `390w` `.webp` previews | `[x] Verified` |
