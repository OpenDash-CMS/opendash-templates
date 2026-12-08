# Collection Brief: Property & Real Estate

- **Collection Slug:** `property-realestate`
- **Status:** `Ready` (`10` templates built & verified, `40/40` 4-viewport QA PASS, Visual QA `OVERALL: PASS`)
- **Target Niches:** Architectural residential developments, boutique villas, serviced lofts, interior design residences, and private commercial leasing showcases.
- **Primary Aesthetic Style:** Visual-First Architectural Gallery (`ui-ux-pro-max` baseline: `Minimalism & Swiss Style` + `Exaggerated Minimalism` + `Portfolio Grid`, `variance=7`, `density=3` — **`content_width: "full"`** `7/5` asymmetric architectural hero with sharp `0px` framing, full-width `core/slider` interior room tour, `core/gallery` (`lightbox: true`), tabbed `core/tabs` + `spec-list` floor plans/materials, and `full` edge-to-edge architectural night banner CTA).
- **Reference Sources:**
  - Cross-Collection Contract: `research/DIFFERENTIATION-MATRIX.md`
  - Local Design Intelligence Baseline: `research/design-system/property-realestate/MASTER.md` *(palette `#0F766E` / `#0369A1` and Cinzel + Josefin Sans referenced for design-brief intelligence only; zero hardcoded hex colors or CDN links in `library/items/`)*
  - OpenDash Built-in Block Schemas: `../opendash-cms/cms/crates/opendash-server/src/builtin_blocks/*/block.json`

---

## 1. Visual Direction & Anti-Slop Guardrails

- **Core Visual Thesis (1 sentence):** Architectural spatial luxury where photography commands the canvas: `content_width: "full"` `7/5` residence framing paired with sharp `0px` edges, interactive `core/slider` spatial walkthroughs, `core/gallery` lightbox inspection, and structured `core/tabs` floorplan & lease availability ledgers.
- **Typography & Hierarchy Strategy:** Controlled `medium` heading weight (`tracking: "tight"`, clean gallery labels), subtle `core/divider` rules separating inquiry copy from inline architectural specs (`sqm`, `ceiling height`, `orientation`), zero exclamation hype.
- **Surface & Depth Rhythm:** Spacious gallery `default` + cool `alt` material tabs alternating with full-width (`full` / `bleed`) photographic showcase bands.
- **Explicit Anti-Slop Bans:**
  - [x] Zero `wide` sections (`full`, `bleed`, and `boxed` only)
  - [x] Zero bright `primary` SaaS blue buttons and zero `core/pricing-card` SaaS pricing columns
  - [x] Zero `core/badge` eyebrows and zero soft `xl`/`2xl`/`full` corners (architecture demands crisp `none`/`sm` geometry)
  - [x] Zero fabricated investor yields, invented square-foot records, or unverified market claims

---

## 1.5. Architectural DNA & `ui-ux-pro-max` Structural Translation

### Architectural DNA (Verified Unique vs. Sibling Collections)

| Axis | Specification |
| :--- | :--- |
| **Hero Archetype** | **`full`** **`surface: "default"`** **`7/5`** asymmetric architectural residence split (explicit responsive gutters `20px` mobile / `40px` desktop, sharp `none` `4:3` sunlit pavilion photo on left + inquiry stack with `medium` `h1`, **`core/divider`**, inline `core/stats` sqm/ceiling ledger, and **`contrast`** **`none`** CTA on right) -> Hero signature `('full', 'default', 'split', False, True, 'left', 'medium', ('contrast', 'none'))` |
| **Container Width Profile** | **`0% wide`** (`58% boxed`, `32% full`, `11% bleed`) |
| **Corner Grammar (`radius`)** | Architectural sharp **`none`** (`0px`) on frames, galleries, banners, and buttons; crisp `sm` on inner tabs/cards |
| **Button Voice** | **`contrast`** private viewing + **`outline`** floorplan sheet (`radius: "none"`, `0px` sharp) |
| **Dominant Surface Rhythm** | Expansive white gallery **`default`** + quiet `alt` specs + `full` dramatic `contrast` photo banner CTA |
| **Typography Voice** | Restrained **`medium`** architectural titling (`align: "left"`, generous whitespace around captions) |
| **Collection-Specific Bans** | ZERO `wide` sections, ZERO `primary` SaaS blue buttons, ZERO `core/pricing-card`, ZERO `core/badge`, ZERO `xl`/`2xl`/`full` corners |

### `ui-ux-pro-max` → Portable `core/*` Structural Translation

| `ui-ux-pro-max` Query & Match | Design Dials (`Variance` / `Density`) | Non-Portable Spec (Reference Only) | Portable `core/*` Translation |
| :--- | :--- | :--- | :--- |
| `luxury real estate architectural villa interior property` (`--design-system -p "Property Realestate"`) | `Variance 7/10`, `Density 3/10`, `Motion 4/10` | Cinzel + Josefin Sans elegance, `3/10` spacious density, architectural restraint | `content_width: "full"` + `boxed`, `spacing_y: "xl"`, generous caption breathing room, zero dense clutter |
| `minimalism swiss flat clean grid` (`--domain style`) -> `minimalism-and-swiss-style` *(retried after off-topic `skeuomorphism`)* | `border-radius: 0px`, `--shadow: none`, clean grid structure | `--border-radius: 0px`, crisp gallery lines | Strictly `radius: "none"` (`0px`) on images, galleries, banners, and buttons; clean `1px` `core/divider` rules |
| `real estate property showcase visual gallery` (`--domain landing`) -> `portfolio-grid` | Visuals first -> Spatial gallery -> Materials/Plans -> Private Viewing CTA | Large photo frames, zero decorative noise | `core/slider` (`hero_single`) spatial room tour + `core/gallery` (`lightbox: true`) + `core/tabs` floor plans + `core/banner` (`full`, `contrast`, `bg_image`) |

---

## 2. Built Template Matrix (`section` & `page`)

| Slug | Kind (`section` \| `page`) | Category | Verified `core/*` Blocks Used | Assets (`$media:<key>`) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `property-hero-residence` | `section` | `hero` | `core/section` (`full` + explicit responsive `padding`), `core/row`, `core/column`, `core/image` (`radius: "none"`), `core/stack`, `core/heading` (`medium`), `core/text`, `core/divider`, `core/stats`, `core/button` (`contrast`, `none`) | `property_exterior_facade` | `Ready` |
| `property-tour-slider` | `section` | `gallery` | `core/section` (`bleed`), `core/stack`, `core/heading`, `core/slider` (`slides_per_view: "1"`), `core/slide`, `core/image`, `core/text` | `property_living_pavilion`, `property_kitchen_stone`, `property_courtyard_pool` | `Ready` |
| `property-features-materials` | `section` | `features` | `core/section` (`boxed`), `core/stack`, `core/heading`, `core/gallery` (`columns: {"desktop":"3","tablet":"2","mobile":"1"}`, `lightbox: true`, `radius: "none"`), `core/divider`, `core/feature-list` (`simple`) | `property_living_pavilion`, `property_kitchen_stone`, `property_courtyard_pool` | `Ready` |
| `property-specs-floorplans` | `section` | `specs` | `core/section` (`boxed`, `alt`), `core/stack`, `core/heading`, `core/tabs`, `core/tab-panel`, `core/spec-list` | *(none — 0 assets)* | `Ready` |
| `property-stats-spatial` | `section` | `stats` | `core/section` (`boxed`), `core/stack`, `core/heading` (`h2`), `core/stats` | *(none — 0 assets)* | `Ready` |
| `property-pricing-units` | `section` | `pricing` | `core/section` (`boxed`), `core/stack`, `core/heading`, `core/spec-list` (`variant: "table"` full-width), `core/card` (`radius: "none"`), `core/row`, `core/column`, `core/button` (`contrast`, `none`) | *(none — 0 assets)* | `Ready` |
| `property-faq-leasing` | `section` | `faq` | `core/section` (`boxed`), `core/stack`, `core/heading`, `core/accordion` (`minimal`), `core/accordion-item` | *(none — 0 assets)* | `Ready` |
| `property-cta-viewing` | `section` | `cta` | `core/section` (`full`, `contrast`), `core/banner` (`contrast`, `bg_image`, `radius: "none"`, `h_align: "start"`), `core/stack`, `core/heading`, `core/text`, `core/button` (`secondary`, `none`) | `property_courtyard_pool` | `Ready` |
| `property-residence-showcase` | `page` | `landing` | `core/section`, `core/row`, `core/column`, `core/image`, `core/stack`, `core/heading`, `core/text`, `core/divider`, `core/stats`, `core/slider`, `core/slide`, `core/gallery`, `core/feature-list`, `core/tabs`, `core/tab-panel`, `core/spec-list`, `core/accordion`, `core/accordion-item`, `core/banner` | `property_exterior_facade`, `property_living_pavilion`, `property_kitchen_stone`, `property_courtyard_pool` | `Ready` |
| `property-villa-collection` | `page` | `landing` | `core/section`, `core/row`, `core/column`, `core/image`, `core/stack`, `core/heading`, `core/text`, `core/divider`, `core/stats`, `core/gallery`, `core/feature-list`, `core/spec-list`, `core/card`, `core/banner`, `core/button` | `property_exterior_facade`, `property_living_pavilion`, `property_kitchen_stone`, `property_courtyard_pool` | `Ready` |

---

## 3. Shared Asset Manifest (`library/assets/`)

| `$media:<key>` | Target Path | Aspect Ratio, Size & Weight | Verified Accessible `alt` |
| :--- | :--- | :--- | :--- |
| `property_exterior_facade` | `library/assets/property-exterior-facade.webp` | `1600×1200` (`4:3`) — `325.0 KiB` | `Contemporary board-formed concrete and cedar villa facade framed by tall cypress trees and dry-stone pathway at golden hour` |
| `property_living_pavilion` | `library/assets/property-living-pavilion.webp` | `1600×900` (`16:9`) — `194.3 KiB` | `Sunlit double-height living pavilion with blackened steel floor-to-ceiling glazing, travertine stone floor, and low linen sofa` |
| `property_kitchen_stone` | `library/assets/property-kitchen-stone.webp` | `1600×1200` (`4:3`) — `120.8 KiB` | `Sculptural honed travertine kitchen island paired with rift-cut white oak cabinetry and brushed bronze fixtures in daylight` |
| `property_courtyard_pool` | `library/assets/property-courtyard-pool.webp` | `1600×900` (`16:9`) — `100.4 KiB` | `Architectural dusk courtyard overlooking mirror-still reflecting pool and warmly illuminated limestone colonnade` |

---

## 4. Portable Block & Token Notes

- **Spatial Gallery Precision:** `core/banner` photo overlay uses `#0f172a8c` dark scrim for WCAG `>= 4.5:1` white headline legibility over architectural evening photography; `core/gallery` keeps `lightbox: true` and zero rounded borders (`radius: "none"`).
- **Portability Verification:**
  - [x] Zero `FORBIDDEN_CLOUD_BLOCKS` and zero `core/social-follow`
  - [x] Zero `wide` sections (`full`, `bleed`, and `boxed` only)
  - [x] Architectural sqm figures, unit schedules, and completion notes framed clearly as sample property starter entries
  - [x] `property-hero-residence` declares explicit responsive section `padding` (`20px` mobile horizontal gutters) so `content_width: "full"` avoids edge-flush text on `390w`/`320w`

---

## 5. 4-Lens Design Review Scorecard

| Lens | Focus Criteria | Status |
| :--- | :--- | :--- |
| **A. Aesthetic Cohesion** | Crisp `0px` architectural gallery showcase distinct from Editorial Studio & Hospitality (`diversity` + Visual QA `OVERALL: PASS`) | `[x] Verified` |
| **B. Hierarchy & Rhythm** | `full` visual breathing room with clean gutters, full-width tabular schedule, scannable tabbed specs, `h2` landmark in `property-stats-spatial` | `[x] Verified` |
| **C. Responsive & A11y** | `40/40` checks `0px` overflow at 4 viewports including `core/slider` & `full` `7/5` split (`320×568` clean!) | `[x] Verified` |
| **D. Multi-Theme & CMS Fit** | Imports cleanly via `/api/admin/cloud-library/import` with crisp `800w` & `390w` `.webp` previews | `[x] Verified` |
