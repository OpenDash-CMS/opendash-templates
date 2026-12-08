# Collection Brief: Event Summit

- **Collection Slug:** `event-summit`
- **Status:** `Ready` (`10` templates built & verified, `40/40` 4-viewport QA PASS, Visual QA `OVERALL: PASS`)
- **Target Niches:** Annual developer/design conferences, architecture & technology summits, live multi-track workshops, and creative festivals.
- **Primary Aesthetic Style:** High-Energy Typographic Poster (`ui-ux-pro-max` baseline: `Brutalism` + `Kinetic Typography` + `Event/Conference Landing`, `variance=8`, `density=6` — full-bleed **`tone: "brand"`** poster `core/banner` hero with **left-aligned** `extrabold` `display` type + white-card `core/countdown`, sharp **`none`** (`0px`) corners across cards/buttons/galleries, interactive modal `#venue-transit` via `core/popup`, tabbed Day 1–3 schedules, 2×2 speaker grid without vertical stretch bloat, and dark `contrast` 2-col summit pass pricing).
- **Reference Sources:**
  - Cross-Collection Contract: `research/DIFFERENTIATION-MATRIX.md`
  - Local Design Intelligence Baseline: `research/design-system/event-summit/MASTER.md` *(palette `#7C3AED` / `#EA580C` and Inter + Playfair Display / JetBrains Mono referenced for design-brief intelligence only; zero hardcoded hex colors or CDN links in `library/items/`)*
  - OpenDash Built-in Block Schemas: `../opendash-cms/cms/crates/opendash-server/src/builtin_blocks/*/block.json`

---

## 1. Visual Direction & Anti-Slop Guardrails

- **Core Visual Thesis (1 sentence):** Typographic poster authority built for live event logistics: edge-to-edge `brand` banner momentum anchored by live date/timezone countdowns, sharp `sm`-radius speaker portraits on a `equal_rows` 4-up grid, multi-track `core/tabs` + `spec-list` schedules, and interactive `core/popup` venue transit details.
- **Typography & Hierarchy Strategy:** Left-aligned `display` `extrabold` hero title (`tracking: "tight"`), clean monospace stage/time labels (`09:00 UTC // MAIN AUDITORIUM`), and terse editorial speaker bios.
- **Surface & Depth Rhythm:** Bold alternation across `bleed` `brand` banners, dark `contrast` keynotes/stats, and crisp `default` speaker/schedule bands.
- **Explicit Anti-Slop Bans:**
  - [x] Zero `narrow` reading bands, zero soft `xl`/`2xl`/`full` rounded pills
  - [x] Zero fabricated Fortune-500 attendee logos, invented ticket counts, or fake sponsor badges
  - [x] Zero decorative scrolling tickers; `core/countdown` paired cleanly with explicit text date & venue location

---

## 1.5. Architectural DNA & `ui-ux-pro-max` Structural Translation

### Architectural DNA (Verified Unique vs. Sibling Collections)

| Axis | Specification |
| :--- | :--- |
| **Hero Archetype** | **`bleed`** **`surface: "brand"`** poster `core/banner` (`tone: "brand"`, `bg_gradient: "brand_soft"`, `h_align: "start"`, left-aligned `extrabold` `display` title + crisp white date caption + white-tile `core/countdown` (`cards`, explicit English units) + crisp **`contrast`** **`none`** CTA buttons) -> Hero signature `('bleed', 'brand', 'banner', False, False, 'left', 'extrabold', ('contrast', 'none'))` |
| **Container Width Profile** | High-impact mix: **45% `bleed`/`full`** (`6 bleed`, `3 full`), **20% `wide`** (`4`), **35% `boxed`** (`7`) (**0% `narrow`**) |
| **Corner Grammar (`radius`)** | Sharp poster **`none`** (`0px`) across buttons, cards, banners, galleries, and `popup` modals (matching actual `core/button` & `core/card` schema enums without `'sm'`) |
| **Button Voice** | **`contrast`** primary pass registration + **`secondary`** agenda actions with sharp `radius: "none"` |
| **Dominant Surface Rhythm** | High-energy **`brand`** (`tone: "brand"`) + dark **`contrast`** + bright **`default`** alternating poster blocks |
| **Typography Voice** | Punchy **`extrabold`** hero/section leads (`align: "left"`), crisp monospace timetable labels inside `core/spec-list` |
| **Collection-Specific Bans** | ZERO `narrow` sections, ZERO `xl`/`2xl`/`full` corners, ZERO fabricated company sponsor logo walls, ZERO fake seat scarcity claims |

### `ui-ux-pro-max` → Portable `core/*` Structural Translation

| `ui-ux-pro-max` Query & Match | Design Dials (`Variance` / `Density`) | Non-Portable Spec (Reference Only) | Portable `core/*` Translation |
| :--- | :--- | :--- | :--- |
| `conference summit festival event live schedule` (`--design-system -p "Event Summit"`) | `Variance 8/10`, `Density 6/10`, `Motion 7/10` | Excitement purple `#7C3AED` + orange `#EA580C`, sharp high-contrast poster framing | `surface: "brand"` + `core/banner` (`tone: "brand"`), bold typography contrast, sharp `radius: "sm"` everywhere |
| `bold kinetic typography poster editorial event` (`--domain style`) -> `kinetic-typography` + `brutalism` | Type-as-hero poster hierarchy, high contrast, reduced-motion static fallback | Oversized hero type + sharp poster lines | `size: "display"`, `weight: "extrabold"`, left-aligned poster copy (`h_align: "start"`), zero motion dependency (`prefers-reduced-motion` safe native blocks) |
| `event conference registration countdown speakers` (`--domain landing`) -> `event-conference-landing` | Hero (date/location/countdown) -> Speakers grid -> Agenda/schedule -> Venue/Passes -> Register CTA | Explicit deadline text, keyboard-accessible agenda tabs & modal | `core/countdown` + static text date/venue, 4-col speaker grid (`equal_rows: true`), `core/tabs` + `spec-list` multi-day tracks, `core/popup` (`#venue-transit`), `core/pricing-card` passes, `bleed` `brand` banner CTA |

---

## 2. Built Template Matrix (`section` & `page`)

| Slug | Kind (`section` \| `page`) | Category | Verified `core/*` Blocks Used | Assets (`$media:<key>`) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `summit-hero-poster` | `section` | `hero` | `core/section` (`bleed`, `brand`), `core/banner` (`tone: "brand"`, `h_align: "start"`, `bg_image`), `core/heading` (`display`, `extrabold`), `core/text` (`tone: "default"`), `core/countdown` (`cards`, `Days`/`Hours`/`Mins`/`Secs`), `core/stack`, `core/button` (`contrast`, `none`) | `summit_auditorium_stage` | `Ready` |
| `summit-speakers-lineup` | `section` | `social-proof` | `core/section` (`boxed`), `core/stack`, `core/heading`, `core/text`, `core/row` (`v_align: "stretch"`, natural row heights across photo vs icon rows), `core/column`, `core/card` (`16:9` top photos & `solid` icon cards, `radius: "none"`) | `summit_auditorium_stage`, `summit_workshop_table` | `Ready` |
| `summit-features-tracks` | `section` | `features` | `core/section` (`wide`), `core/stack`, `core/heading`, `core/text`, `core/tabs` (`boxed`), `core/tab-panel`, `core/spec-list` | *(none — 0 assets)* | `Ready` |
| `summit-pricing-passes` | `section` | `pricing` | `core/section` (`boxed`, `contrast`, `text_scheme: "light"`), `core/stack`, `core/heading`, `core/text`, `core/row` (2-col), `core/column`, `core/pricing-card` | *(none — 0 assets)* | `Ready` |
| `summit-specs-venue` | `section` | `specs` | `core/section` (`full`, `contrast`), `core/row`, `core/column`, `core/image` (`sm`), `core/stack`, `core/heading`, `core/text`, `core/spec-list` (`cards`), `core/button` (`none`), `core/popup` (`#venue-transit`) | `summit_venue_atrium` | `Ready` |
| `summit-faq-logistics` | `section` | `faq` | `core/section` (`wide`), `core/row`, `core/column`, `core/stack`, `core/heading`, `core/text`, `core/accordion` (`minimal`), `core/accordion-item` | *(none — 0 assets)* | `Ready` |
| `summit-gallery-moments` | `section` | `gallery` | `core/section` (`boxed`), `core/stack`, `core/heading`, `core/gallery` (`columns: {"desktop":"3","tablet":"2","mobile":"1"}`, `radius: "none"`, `lightbox: true`) | `summit_auditorium_stage`, `summit_workshop_table`, `summit_venue_atrium` | `Ready` |
| `summit-cta-register` | `section` | `cta` | `core/section` (`bleed`, `brand`), `core/banner` (`tone: "brand"`, `content_layout: "split"`, `h_align: "start"`, `radius: "none"`), `core/stack`, `core/heading`, `core/text`, `core/button` (`contrast`, `none`) | *(none — 0 assets)* | `Ready` |
| `summit-conference-flagship` | `page` | `landing` | `core/section`, `core/banner`, `core/heading`, `core/text`, `core/countdown`, `core/stack`, `core/button`, `core/row`, `core/column`, `core/card`, `core/tabs`, `core/tab-panel`, `core/spec-list`, `core/pricing-card`, `core/accordion`, `core/accordion-item`, `core/popup` | `summit_auditorium_stage`, `summit_workshop_table`, `summit_venue_atrium` | `Ready` |
| `summit-workshop-series` | `page` | `landing` | `core/section`, `core/banner`, `core/heading`, `core/text`, `core/countdown`, `core/row`, `core/column`, `core/spec-list`, `core/gallery`, `core/pricing-card`, `core/popup`, `core/button` | `summit_auditorium_stage`, `summit_workshop_table`, `summit_venue_atrium` | `Ready` |

---

## 3. Shared Asset Manifest (`library/assets/`)

| `$media:<key>` | Target Path | Aspect Ratio, Size & Weight | Verified Accessible `alt` |
| :--- | :--- | :--- | :--- |
| `summit_auditorium_stage` | `library/assets/summit-auditorium-stage.webp` | `1600×900` (`16:9`) — `149.6 KiB` | `Architectural concrete auditorium bathed in directional warm-white stage lighting beams over dark tiered seating` |
| `summit_workshop_table` | `library/assets/summit-workshop-table.webp` | `1200×1200` (`1:1`) — `158.6 KiB` | `Cast-concrete workshop studio with oiled oak roundtable, blank sketchbooks, and sculptural black task lamps` |
| `summit_venue_atrium` | `library/assets/summit-venue-atrium.webp` | `1600×900` (`16:9`) — `141.6 KiB` | `Double-height contemporary industrial exhibition atrium with exposed steel trusses and sunlit limestone walkways` |

---

## 4. Portable Block & Token Notes

- **Interactive Native Blocks (`core/popup` + `core/tabs` + `core/countdown`):** Uses native `<dialog>` popup IDs (`#venue-transit`), zero inline scripts, accessible ESC/backdrop close, and explicit UTC/local timezone dates alongside `core/countdown`.
- **Portability Verification:**
  - [x] Zero `FORBIDDEN_CLOUD_BLOCKS` and zero `core/social-follow`
  - [x] Zero overlapping slug or hero/CTA/FAQ signature with all 10 sibling collections
  - [x] Sharp `radius: "none"` poster geometry (`core/button` & `core/card` schemas use `'none'` instead of `'sm'`), `core/spec-list variant="cards"` inside dark `contrast` sections, and white `cards` countdown tiles on hero banner

---

## 5. 4-Lens Design Review Scorecard

| Lens | Focus Criteria | Status |
| :--- | :--- | :--- |
| **A. Aesthetic Cohesion** | Bold poster voice with dark `contrast` 2-col passes & left `brand` banner; Visual QA (`OVERALL: PASS`) | `[x] Verified` |
| **B. Hierarchy & Rhythm** | `h1` display jump, clear track tabs, balanced 2×2 speakers without Row 2 height bloat | `[x] Verified` |
| **C. Responsive & A11y** | `40/40` checks `0px` overflow across 4 viewports including `#venue-transit` popup & `>= 4.5:1` contrast on dark sections | `[x] Verified` |
| **D. Multi-Theme & CMS Fit** | Imports cleanly via `/api/admin/cloud-library/import` with crisp `800w` & `390w` `.webp` previews | `[x] Verified` |
