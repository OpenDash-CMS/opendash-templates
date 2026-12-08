# Collection Brief: Wellness Clinic

- **Collection Slug:** `wellness-clinic`
- **Status:** `Ready` (`10` templates built & verified, `40/40` 4-viewport QA PASS, Visual QA `OVERALL: PASS`)
- **Target Niches:** Modern family medical clinics, holistic dental studios, physiotherapy & preventive care practices, and integrative wellness centers.
- **Primary Aesthetic Style:** Calm Soft-UI Clinical Clarity (`ui-ux-pro-max` baseline: `Neumorphism` + `Soft UI Evolution`, `variance=4`, `density=4` — **0% `wide` sections**, **0% dark `contrast` bands**, image-left `5/7` `surface: "alt"` clinic hero, clean un-underlined `semibold` display H1, soft `xl` image/card corners + `full` pill `outline`/`secondary` CTAs).
- **Reference Sources:**
  - Cross-Collection Contract: `research/DIFFERENTIATION-MATRIX.md`
  - Local Design Intelligence Baseline: `research/design-system/wellness-clinic/MASTER.md` *(palette `#0891B2` / `#059669` / `#ECFEFF` and Figtree + Noto Sans fonts recorded strictly as design-brief intelligence; zero hardcoded hex colors or CDN links in `library/items/`)*
  - OpenDash Built-in Block Schemas: `../opendash-cms/cms/crates/opendash-server/src/builtin_blocks/*/block.json`

---

## 1. Visual Direction & Anti-Slop Guardrails

- **Core Visual Thesis (1 sentence):** Reassuring, daylight-bright clinical hospitality: `boxed`/`narrow` geometry only, calm `alt`-surface openings paired with **image-left** photography (`xl` rounded corners), `core/feature-list` care checklists, transparent `core/spec-list` fee schedules, and split `bordered` pre-visit FAQ accordions.
- **Typography & Hierarchy Strategy:** Approachable `semibold` section headlines (`size: "3xl"`, `underline` accent on hero lead), relaxed clinical prose (`max_width: "prose"` at ~65ch line measure), clear `h1` → `h2` → `h3` hierarchy with zero uppercase hype kickers.
- **Surface & Depth Rhythm:** Light `alt` (`surface_fade`) alternating smoothly with crisp `default` sections; gentle `bordered` or subtle `elevated` cards (`radius: "xl"`); zero harsh dark bands.
- **Explicit Anti-Slop Bans:**
  - [x] Zero `wide` sections (**`boxed` and `narrow` only**)
  - [x] Zero dark `surface: "contrast"` sections (`0%` dark bands)
  - [x] Zero `core/pricing-card` SaaS comparison columns and zero `core/badge` promo pills
  - [x] Zero fabricated patient reviews, invented 5-star ratings, or unverified medical outcome promises

---

## 1.5. Architectural DNA & `ui-ux-pro-max` Structural Translation

### Architectural DNA (Verified Unique vs. Sibling Collections)

| Axis | Specification |
| :--- | :--- |
| **Hero Archetype** | **`boxed`** **`surface: "alt"`** **`5/7` image-LEFT** split hero (`4:3` daylight clinic room photo `radius: "xl"` on left; calm un-underlined `semibold` `h1`, approachable subcopy, `outline` + `secondary` `full` pill CTAs on right) -> Hero signature `('boxed', 'alt', 'split', False, False, 'left', 'semibold', ('outline', 'full'))` |
| **Container Width Profile** | **`0% wide`** (100% `boxed` sections across the 10-template kit) |
| **Corner Grammar (`radius`)** | Soft **`xl`** across cards, clinical rooms, and team portraits; **`full`** pills for buttons |
| **Button Voice** | **`outline`** primary appointments + **`secondary`** visit guides with `radius: "full"` (no bright `primary` SaaS buttons) |
| **Dominant Surface Rhythm** | Calm **`alt`**-first (`bg_gradient: "surface_fade"`) alternating with `default`; `0%` dark `contrast` surfaces |
| **Typography Voice** | Warm **`semibold`** weight (`tracking: "normal"`), crisp multi-line `h1` without descender-cutting underline, unhurried clinical clarity |
| **Collection-Specific Bans** | ZERO `wide` sections, ZERO `contrast` bands, ZERO `core/pricing-card`, ZERO `core/badge`, ZERO `rating > 0` patient star reviews |

### `ui-ux-pro-max` → Portable `core/*` Structural Translation

| `ui-ux-pro-max` Query & Match | Design Dials (`Variance` / `Density`) | Non-Portable Spec (Reference Only) | Portable `core/*` Translation |
| :--- | :--- | :--- | :--- |
| `healthcare dental clinic wellness calm medical` (`--design-system -p "Wellness Clinic"`) | `Variance 4/10`, `Density 4/10`, `Motion 3/10` | Cyan `#0891B2`, health green `#059669`, mint `#ECFEFF`, Figtree + Noto Sans, subtle shadow depth | `boxed`/`narrow` widths (`spacing_y: "xl"`), `surface: "alt"` + `bg_gradient: "surface_fade"`, gentle `radius: "xl"` cards/images (`surface_style: "bordered"`), calm daylight pacing |
| `soft ui calm medical clean healthcare` (`--domain style`) -> `soft-ui-evolution` + `fluent-2` | Softer multi-layer shadows, WCAG `>= 4.5:1` contrast, `12px+` corners | `--border-radius: 10px..16px`, accessible pastels | `radius: "xl"` cards (`tone: "default"` / `"muted"`), `core/row` (`equal_rows: true`) practitioner grid, generous whitespace without noisy borders |
| `Conversion + Trust` (`--domain landing`) -> `trust-authority-conversion` | Hero -> Proof/Credentials -> Services/Fees -> Pre-Visit FAQ -> Booking CTA | Calm conversion without countdown scarcity | `core/feature-list` (`cards` & `compact`), transparent `core/spec-list` visit fees & hours (`highlight: false`), `core/accordion` (`style: "bordered"`), split `boxed`/`alt` booking CTA |

---

## 2. Built Template Matrix (`section` & `page`)

| Slug | Kind (`section` \| `page`) | Category | Verified `core/*` Blocks Used | Assets (`$media:<key>`) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `clinic-hero-welcome` | `section` | `hero` | `core/section`, `core/row`, `core/column`, `core/image`, `core/stack`, `core/heading`, `core/text`, `core/button` | `clinic_reception_daylight` | `Ready` |
| `clinic-features-care` | `section` | `features` | `core/section`, `core/stack`, `core/heading`, `core/text`, `core/feature-list` (`cards`) | *(none — 0 assets)* | `Ready` |
| `clinic-team-practitioners` | `section` | `social-proof` | `core/section`, `core/stack`, `core/heading`, `core/text`, `core/row` (`equal_rows: true`), `core/column`, `core/card`, `core/testimonial` (`rating: 0`) | `clinic_practitioner_portrait`, `clinic_therapy_suite` | `Ready` |
| `clinic-stats-access` | `section` | `stats` | `core/section` (`boxed`), `core/stack`, `core/heading`, `core/text`, `core/stats` | *(none — 0 assets)* | `Ready` |
| `clinic-pricing-treatments` | `section` | `pricing` | `core/section`, `core/stack`, `core/heading`, `core/text`, `core/spec-list` (`cards` 2-col), `core/card`, `core/row`, `core/column`, `core/button` | *(none — 0 assets)* | `Ready` |
| `clinic-faq-visits` | `section` | `faq` | `core/section`, `core/row`, `core/column`, `core/stack`, `core/heading`, `core/text`, `core/button`, `core/accordion`, `core/accordion-item` | *(none — 0 assets)* | `Ready` |
| `clinic-gallery-sanctuary` | `section` | `gallery` | `core/section`, `core/stack`, `core/heading`, `core/text`, `core/gallery` (`columns: {"desktop":"3","tablet":"2","mobile":"1"}`, `radius: "xl"`, `lightbox: true`) | `clinic_reception_daylight`, `clinic_therapy_suite`, `clinic_treatment_detail` | `Ready` |
| `clinic-cta-appointment` | `section` | `cta` | `core/section` (`boxed`, `alt`), `core/card` (`elevated`, `xl`), `core/row`, `core/column`, `core/stack`, `core/heading`, `core/text`, `core/button` (`radius: "full"`) | *(none — 0 assets)* | `Ready` |
| `clinic-family-practice` | `page` | `landing` | `core/section`, `core/row`, `core/column`, `core/stack`, `core/heading`, `core/text`, `core/button`, `core/image`, `core/feature-list`, `core/spec-list`, `core/gallery`, `core/card`, `core/accordion`, `core/accordion-item` | `clinic_reception_daylight`, `clinic_practitioner_portrait`, `clinic_therapy_suite`, `clinic_treatment_detail` | `Ready` |
| `clinic-dental-wellness` | `page` | `landing` | `core/section`, `core/row`, `core/column`, `core/stack`, `core/heading`, `core/text`, `core/button`, `core/image`, `core/stats`, `core/gallery`, `core/spec-list`, `core/card` | `clinic_reception_daylight`, `clinic_therapy_suite`, `clinic_treatment_detail` | `Ready` |

---

## 3. Shared Asset Manifest (`library/assets/`)

| `$media:<key>` | Target Path | Aspect Ratio, Size & Weight | Verified Accessible `alt` |
| :--- | :--- | :--- | :--- |
| `clinic_reception_daylight` | `library/assets/clinic-reception-daylight.webp` | `1600×1200` (`4:3`) — `155.3 KiB` | `Sunlit modern holistic clinic reception lounge with pale oak seating, acoustic plaster walls, and indoor greenery` |
| `clinic_therapy_suite` | `library/assets/clinic-therapy-suite.webp` | `1600×1200` (`4:3`) — `150.8 KiB` | `Calm clinical consultation suite with sheer linen curtains, pale timber cabinetry, and diffused north daylight` |
| `clinic_treatment_detail` | `library/assets/clinic-treatment-detail.webp` | `1600×1200` (`4:3`) — `107.6 KiB` | `Editorial composition of matte ceramic vessels, folded linen towels, and clear amber glass bottles on honed travertine` |
| `clinic_practitioner_portrait` | `library/assets/clinic-practitioner-portrait.webp` | `1200×1200` (`1:1`) — `68.5 KiB` | `Architectural clinic corridor with vertical pale oak slats, fluted frosted glass partitions, and dappled daylight` |

*(No synthetic human faces required — architectural sanctuary photography + tactile clinical still life keeps previews realistic and timeless.)*

---

## 4. Portable Block & Token Notes

- **Token-First Discipline:** All templates use semantic `surface`, `tone`, `spacing_y`, `content_width`, `radius`, and `--od-*` variables cleanly so any healthcare or general OpenDash theme adapts naturally.
- **Portability Verification:**
  - [x] Zero `FORBIDDEN_CLOUD_BLOCKS` and zero `core/social-follow`
  - [x] `core/list` restricted cleanly; all sections use strictly portable `core/*` primitives
  - [x] All sample clinical fees, hours, and room stats labeled clearly as representative clinic schedule placeholders
  - [x] `equal_rows: true` enabled on multi-column homogeneous 1:1 suite cards (`clinic-team-practitioners`)

---

## 5. 4-Lens Design Review Scorecard

| Lens | Focus Criteria | Status |
| :--- | :--- | :--- |
| **A. Aesthetic Cohesion** | Matches Soft-UI calm daylight DNA; passes `cloud_pack.py diversity` & side-by-side Visual QA (`OVERALL: PASS`) | `[x] Verified` |
| **B. Hierarchy & Rhythm** | Balanced `boxed` widths (`0% wide`), clear `h1 -> h2 -> h3`, clean un-underlined hero H1, relaxed prose measure | `[x] Verified` |
| **C. Responsive & A11y** | `40/40` checks `0px` overflow at `1440×900`, `1024×768`, `390×844`, `320×568`; `>= 4.5:1` contrast; `>= 44×44px` targets | `[x] Verified` |
| **D. Multi-Theme & CMS Fit** | Imports via `/api/admin/cloud-library/import` cleanly with crisp `800w` & `390w` `.webp` previews (`cloud_pack.py check` PASS) | `[x] Verified` |
