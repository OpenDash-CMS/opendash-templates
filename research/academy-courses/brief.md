# Collection Brief: Academy Courses

- **Collection Slug:** `academy-courses`
- **Status:** `Ready` (`10` templates built & verified, `40/40` 4-viewport QA PASS, Visual QA `OVERALL: PASS`)
- **Target Niches:** Cohort-based technical bootcamps, structured certification academies, skill-building workshops, and corporate L&D learning programs.
- **Primary Aesthetic Style:** Modular Structured Curriculum (`ui-ux-pro-max` baseline: `Minimalism` + `Bento Box Grid` + `Pricing-Focused Landing`, `variance=6`, `density=6` — crisp `lg` corners, `surface: "alt"` + `bg_gradient: "brand_soft"` hero with `core/badge` + `core/countdown` + syllabus card, `core/tabs` + `core/accordion` week-by-week modules, `core/slider` capstone carousel, and 3-tier tuition `core/pricing-card` grid).
- **Reference Sources:**
  - Cross-Collection Contract: `research/DIFFERENTIATION-MATRIX.md`
  - Local Design Intelligence Baseline: `research/design-system/academy-courses/MASTER.md` *(palette `#0D9488` / `#EA580C` / `#F0FDFA` referenced for design intelligence only; zero hardcoded hex colors or font CDNs in `library/items/`)*
  - OpenDash Built-in Block Schemas: `../opendash-cms/cms/crates/opendash-server/src/builtin_blocks/*/block.json`

---

## 1. Visual Direction & Anti-Slop Guardrails

- **Core Visual Thesis (1 sentence):** Structured educational clarity from enrollment to capstone: a `wide` `brand_soft` cohort hero with `core/countdown`, interactive tabbed multi-week syllabus breakdowns, 3-up `core/slider` capstone project showcases, and transparent 3-tier tuition cards (`Self-Paced`, `Live Cohort`, `Team Sponsorship`).
- **Typography & Hierarchy Strategy:** Confident `bold` `h1`/`h2` headings (`tracking: "tight"`), clean monospace module/week prefixes where helpful in syllabus headings, and high-scanability curriculum descriptions.
- **Surface & Depth Rhythm:** ~50% `wide` / ~50% `boxed` pacing alternating `alt` (`brand_soft`) hero/outcomes with clean `default` syllabus/pricing and a high-contrast `boxed` cohort enrollment countdown banner.
- **Explicit Anti-Slop Bans:**
  - [x] Zero `bleed` hero banners, zero `radius: "none"` brutalist frames, zero `full` pill buttons
  - [x] Zero fabricated salary-bump %, invented job-placement rates, or fake star ratings
  - [x] Zero repeated identical 3-up SaaS icon cards — alternate `core/tabs` + `core/accordion`, `core/slider`, and `core/feature-list`

---

## 1.5. Architectural DNA & `ui-ux-pro-max` Structural Translation

### Architectural DNA (Verified Unique vs. Sibling Collections)

| Axis | Specification |
| :--- | :--- |
| **Hero Archetype** | **`wide`** **`surface: "alt"`** (`bg_gradient: "brand_soft"`) split cohort hero (`badge` `subtle`/`primary` enrollment term + `h1` `bold` left-aligned + `core/countdown` with explicit English unit labels + `contrast` `lg` CTA on left; `16:9` curriculum workspace card on right) -> Hero signature `('wide', 'alt', 'stacked', True, False, 'left', 'bold', ('contrast', 'lg'))` |
| **Container Width Profile** | Balanced **~50% `wide`** + **~50% `boxed`** (no `bleed`) |
| **Corner Grammar (`radius`)** | Consistent **`lg`** across cards, buttons, tabs, and classroom visuals |
| **Button Voice** | **`contrast`** primary enroll + **`outline`** syllabus download (`radius: "lg"`) |
| **Dominant Surface Rhythm** | Tinted `alt` (`brand_soft`) + crisp `default` + focused `boxed` `contrast` enrollment countdown CTA |
| **Typography Voice** | Crisp **`bold`** headings (`tracking: "tight"`), `text-start` hierarchy built for curriculum tables and week outlines |
| **Collection-Specific Bans** | ZERO `bleed` heroes, ZERO `none` or `full` radii, ZERO fabricated placement guarantees or fake `rating > 0` badges |

### `ui-ux-pro-max` → Portable `core/*` Structural Translation

| `ui-ux-pro-max` Query & Match | Design Dials (`Variance` / `Density`) | Non-Portable Spec (Reference Only) | Portable `core/*` Translation |
| :--- | :--- | :--- | :--- |
| `online education cohort bootcamp course platform` (`--design-system -p "Academy Courses"`) | `Variance 6/10`, `Density 6/10`, `Motion 5/10` | Teal `#0D9488`, orange `#EA580C`, mint `#F0FDFA`, `12px` cards | `surface: "alt"` + `bg_gradient: "brand_soft"`, structured `lg` radius everywhere, balanced `50% wide` / `50% boxed` rhythm |
| `education learning structured modular clean` (`--domain style`) -> `bento-box-grid` + `flat-design` | Modular varied blocks, clear icon markers, `16px` grid gaps | Clean card elevation + flat icon modules | `core/tabs` + `core/accordion` modular curriculum tracks, `core/feature-list` (`cards` variant), `core/slider` (`slides_per_view: {desktop: "3", tablet: "2", mobile: "1"}`) |
| `Pricing-Focused Landing` (`--domain landing`) -> `pricing-focused-landing` | Hero value prop -> Pricing cards (3 tiers) -> Syllabus breakdown -> FAQ -> Final CTA | Tier highlight for recommended cohort plan | `core/pricing-card` (`featured: true` on `Live Cohort`), transparent `core/spec-list` prerequisite ledger, `wide` single-column `bordered` FAQ, `boxed` `contrast` `banner` with `countdown` |

---

## 2. Built Template Matrix (`section` & `page`)

| Slug | Kind (`section` \| `page`) | Category | Verified `core/*` Blocks Used | Assets (`$media:<key>`) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `academy-hero-cohort` | `section` | `hero` | `core/section`, `core/row`, `core/column`, `core/stack`, `core/badge` (`subtle`/`primary`), `core/heading`, `core/text`, `core/countdown` (explicit `Days`/`Hours`/`Mins`/`Secs`), `core/button`, `core/card` | `academy_studio_workshop` | `Ready` |
| `academy-features-syllabus` | `section` | `features` | `core/section`, `core/stack`, `core/heading`, `core/text`, `core/tabs`, `core/tab-panel`, `core/accordion`, `core/accordion-item` | *(none — 0 assets)* | `Ready` |
| `academy-projects-slider` | `section` | `gallery` | `core/section`, `core/stack`, `core/heading`, `core/text`, `core/slider` (`slides_per_view: {"desktop":"3","tablet":"2","mobile":"1"}`), `core/slide`, `core/card` | `academy_studio_workshop`, `academy_capstone_sprint`, `academy_mentor_critique` | `Ready` |
| `academy-outcomes-quotes` | `section` | `social-proof` | `core/section`, `core/stack`, `core/heading`, `core/text`, `core/row` (`equal_rows: true`), `core/column`, `core/feature-list`, `core/testimonial` (`rating: 0`) | *(none — 0 assets)* | `Ready` |
| `academy-pricing-tuition` | `section` | `pricing` | `core/section`, `core/stack`, `core/heading`, `core/text`, `core/row`, `core/column`, `core/pricing-card` | *(none — 0 assets)* | `Ready` |
| `academy-specs-prerequisites` | `section` | `specs` | `core/section`, `core/row`, `core/column`, `core/stack`, `core/heading`, `core/text`, `core/spec-list`, `core/feature-list` | *(none — 0 assets)* | `Ready` |
| `academy-faq-enrollment` | `section` | `faq` | `core/section` (`wide`), `core/stack`, `core/heading`, `core/text`, `core/accordion` (`bordered`), `core/accordion-item`, `core/button` | *(none — 0 assets)* | `Ready` |
| `academy-cta-deadline` | `section` | `cta` | `core/section` (`boxed`, `alt`), `core/banner` (`tone: "surface"`, `bg_gradient: "brand_soft"`, `text_scheme: "dark"`, `split`, `radius: "lg"`), `core/stack`, `core/heading`, `core/text`, `core/countdown` (`cards`), `core/button` (`contrast`, `lg`) | *(none — 0 assets)* | `Ready` |
| `academy-bootcamp-flagship` | `page` | `landing` | `core/section`, `core/row`, `core/column`, `core/stack`, `core/badge`, `core/heading`, `core/text`, `core/countdown`, `core/button`, `core/tabs`, `core/tab-panel`, `core/accordion`, `core/accordion-item`, `core/slider`, `core/slide`, `core/pricing-card`, `core/banner` | `academy_studio_workshop`, `academy_capstone_sprint`, `academy_mentor_critique` | `Ready` |
| `academy-course-catalog` | `page` | `landing` | `core/section`, `core/row`, `core/column`, `core/stack`, `core/heading`, `core/text`, `core/badge`, `core/countdown`, `core/button`, `core/card`, `core/feature-list`, `core/testimonial` (`rating: 0`), `core/spec-list`, `core/pricing-card`, `core/banner` | `academy_studio_workshop` | `Ready` |

---

## 3. Shared Asset Manifest (`library/assets/`)

| `$media:<key>` | Target Path | Aspect Ratio, Size & Weight | Verified Accessible `alt` |
| :--- | :--- | :--- | :--- |
| `academy_studio_workshop` | `library/assets/academy-studio-workshop.webp` | `1600×900` (`16:9`) — `118.5 KiB` | `Contemporary cohort workshop studio featuring pale birch tables, pin-up boards, and clean overhead skylight illumination` |
| `academy_capstone_sprint` | `library/assets/academy-capstone-sprint.webp` | `1600×900` (`16:9`) — `90.3 KiB` | `Daylight tabletop study of blank grid sketchbooks, brushed aluminum calipers, and tactile studio models on oak` |
| `academy_mentor_critique` | `library/assets/academy-mentor-critique.webp` | `1600×900` (`16:9`) — `127.3 KiB` | `Quiet study alcove with acoustic wool wall panels, light ash bookshelves, and warm reading desk illumination` |

---

## 4. Portable Block & Token Notes

- **Token-First Discipline:** Tuition tiers highlight recommended plans via native `featured: true` (`ring-2 ring-od-primary`), and cohort dates render through built-in `core/countdown` using valid ISO dates cleanly styled under reduced motion.
- **Portability Verification:**
  - [x] Zero `FORBIDDEN_CLOUD_BLOCKS` and zero `core/social-follow`
  - [x] Slider responsive props (`slides_per_view: {"desktop": "3", "tablet": "2", "mobile": "1"}`) verified at `320px` and `390px` with `0px` overflow
  - [x] All tuition schedules, week breakdowns, and capstone descriptions realistic and self-consistent
  - [x] `academy-cta-deadline` light `surface` + `brand_soft` banner pairs `text_scheme: "dark"` with `core/countdown` (`variant: "cards"`) for `>= 4.5:1` contrast and clear silhouette differentiation from dark `bento-cta-countdown`

---

## 5. 4-Lens Design Review Scorecard

| Lens | Focus Criteria | Status |
| :--- | :--- | :--- |
| **A. Aesthetic Cohesion** | Modular syllabus aesthetic distinct from SaaS Bento & dark Enterprise; passes `cloud_pack.py diversity` + Visual QA (`OVERALL: PASS`) | `[x] Verified` |
| **B. Hierarchy & Rhythm** | `wide` (`brand_soft`) + `boxed` balance, scannable tabs/accordions, single focal point per band | `[x] Verified` |
| **C. Responsive & A11y** | `40/40` checks `0px` overflow across `1440×900`, `1024×768`, `390×844`, `320×568`; explicit English `countdown` units | `[x] Verified` |
| **D. Multi-Theme & CMS Fit** | Imports cleanly via `/api/admin/cloud-library/import` with crisp `800w` & `390w` `.webp` previews | `[x] Verified` |
