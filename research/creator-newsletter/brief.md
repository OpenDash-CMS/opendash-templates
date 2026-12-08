# Collection Brief: Creator Newsletter

- **Collection Slug:** `creator-newsletter`
- **Status:** `Ready` (`10` templates built & verified, `40/40` 4-viewport QA PASS, Visual QA `OVERALL: PASS`)
- **Target Niches:** Independent essayists, technical newsletters, boutique podcast dispatches, solo analysts, and reader-supported publications.
- **Primary Aesthetic Style:** Quiet Single-Column Reader (`ui-ux-pro-max` baseline: `Minimalism & Swiss Style` + `E-Ink / Paper` + `Newsletter / Content First`, `variance=3`, `density=3` — **`>= 70% narrow`** reading measure + `boxed`, **0% `wide`**, **0% dark `contrast`**, `core/divider` rules, horizontal `flat` issue rows, editorial quotes, and `core/social-share` strips).
- **Reference Sources:**
  - Cross-Collection Contract: `research/DIFFERENTIATION-MATRIX.md`
  - Local Design Intelligence Baseline: `research/design-system/creator-newsletter/MASTER.md` *(palette `#18181B` / `#FAFAFA` / `#EC4899` and Libre Bodoni + Public Sans referenced for design-brief intelligence only; zero hardcoded hex colors or font CDNs in `library/items/`)*
  - OpenDash Built-in Block Schemas: `../opendash-cms/cms/crates/opendash-server/src/builtin_blocks/*/block.json`

---

## 1. Visual Direction & Anti-Slop Guardrails

- **Core Visual Thesis (1 sentence):** Calm reader-first intimacy: `narrow` single-column pacing framed by crisp `core/divider` rules, horizontal `flat` back-issue dispatch rows (`sm` cover corners), qualitative `editorial` endorsements (`rating: 0`), `core/social-share` distribution controls, and clean `contrast` pill actions.
- **Typography & Hierarchy Strategy:** Measured `semibold` `h1`/`h2` titles (`text-start`, `max_width: "prose"`), generous spacing (`spacing_y: "xl"`), zero uppercase hype badges or multi-column SaaS card chrome.
- **Surface & Depth Rhythm:** Paper-quiet `default` + light `alt` sections separated by `border: "bottom"` and `core/divider` rules (`0%` dark `contrast`, `bg_gradient: "none"`).
- **Explicit Anti-Slop Bans:**
  - [x] Zero `wide`, `full`, or `bleed` sections (`>= 70% narrow` + `boxed` only)
  - [x] Zero `core/social-follow` (renders empty unless Theme Options URLs exist — use `core/social-share`!)
  - [x] Zero `core/banner`, zero `core/pricing-card`, zero `core/badge`, zero bright `primary` SaaS blue buttons
  - [x] Zero fabricated subscriber counts or invented reader star ratings (`rating: 0` everywhere)

---

## 1.5. Architectural DNA & `ui-ux-pro-max` Structural Translation

### Architectural DNA (Verified Unique vs. Sibling Collections)

| Axis | Specification |
| :--- | :--- |
| **Hero Archetype** | **`narrow`** **`surface: "default"`** stacked single-column author manifesto (`h1` `semibold` left-aligned + intro letter + **`core/divider`** + horizontal studio desk frame + **`contrast`** **`full`** pill CTA + `core/social-share` `minimal`) -> Hero signature `('narrow', 'default', 'stacked', False, True, 'left', 'semibold', ('contrast', 'full'))` |
| **Container Width Profile** | **`0% wide`**, **84% `narrow`** (`16`), **16% `boxed`** (`3`) |
| **Corner Grammar (`radius`)** | Quiet **`sm`** on cards/photography + **`full`** pills on action buttons & `core/social-share` |
| **Button Voice** | **`contrast`** (`full` pill) + **`outline`** (`full` pill) — zero SaaS blue `primary` buttons |
| **Dominant Surface Rhythm** | Calm light paper `default` + soft `alt` separated by `core/divider` hairlines (`0%` `contrast`, `bg_gradient: "none"`) |
| **Typography Voice** | Clean editorial **`semibold`** headings aligned left (`max_width: "prose"` 65ch body measure) |
| **Collection-Specific Bans** | ZERO `wide`/`full`/`bleed` bands, ZERO `core/banner`, ZERO `core/pricing-card`, ZERO `core/badge`, ZERO `core/social-follow` |

### `ui-ux-pro-max` → Portable `core/*` Structural Translation

| `ui-ux-pro-max` Query & Match | Design Dials (`Variance` / `Density`) | Non-Portable Spec (Reference Only) | Portable `core/*` Translation |
| :--- | :--- | :--- | :--- |
| `independent author newsletter podcast digital publication` (`--design-system -p "Creator Newsletter"`) | `Variance 3/10`, `Density 3/10`, `Motion 2/10` | Paper `#FAFAFA`, ink `#09090B`, Libre Bodoni + Public Sans, spacious `48px–96px` rhythm | `narrow` (`70%+`) + `boxed`, `spacing_y: "xl"`, generous calm prose rhythm, `contrast` buttons |
| `minimalism reading typography monochrome publication` (`--domain style`) -> `minimalism-and-swiss-style` + `e-ink-paper` | No unnecessary chrome, `--shadow: none`, reading-optimized paper clarity | `#FDFBF7`/`#FAFAFA` paper contrast, `--transition: none` | `surface_style: "flat"` horizontal cards, `core/divider` rules, zero drop-shadow card walls |
| `Newsletter Content First` (`--domain landing`) -> `newsletter-content-first` | Hero (Value Prop + CTA) -> Recent Issues Archive -> Qualitative Reader Notes -> About Author | Minimal distractions, qualitative social proof | Hero stack + `divider` -> `flat` issue archive cards -> `core/testimonial` (`editorial`, `rating: 0`) -> `narrow` `separated` FAQ & centered subscribe CTA |

---

## 2. Built Template Matrix (`section` & `page`)

| Slug | Kind (`section` \| `page`) | Category | Verified `core/*` Blocks Used | Assets (`$media:<key>`) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `creator-hero-manifesto` | `section` | `hero` | `core/section` (`narrow`), `core/stack`, `core/heading`, `core/text`, `core/divider`, `core/image`, `core/button` (`contrast`, `full`), `core/social-share` (`minimal`) | `creator_desk_journal` | `Ready` |
| `creator-issues-archive` | `section` | `features` | `core/section` (`boxed`), `core/stack`, `core/heading`, `core/card` (`flat`, `media_position: "left"`, `radius: "none"`), `core/divider` | `creator_desk_journal`, `creator_print_zines` | `Ready` |
| `creator-social-quotes` | `section` | `social-proof` | `core/section` (`narrow`), `core/stack`, `core/heading`, `core/testimonial` (`editorial`, `rating: 0`), `core/social-share` (`pill`) | *(none — 0 assets)* | `Ready` |
| `creator-stats-cadence` | `section` | `stats` | `core/section` (`narrow`, `alt`), `core/stack`, `core/heading`, `core/text`, `core/stats` | *(none — 0 assets)* | `Ready` |
| `creator-pricing-patronage` | `section` | `pricing` | `core/section` (`narrow`), `core/stack`, `core/heading`, `core/text`, `core/spec-list` (`specs`), `core/divider`, `core/row`, `core/column`, `core/button` (`contrast`, `full`) | *(none — 0 assets)* | `Ready` |
| `creator-specs-formats` | `section` | `specs` | `core/section` (`narrow`), `core/stack`, `core/heading` (`h2`), `core/spec-list` | *(none — 0 assets)* | `Ready` |
| `creator-faq-membership` | `section` | `faq` | `core/section` (`narrow`), `core/stack`, `core/heading`, `core/accordion` (`separated`), `core/accordion-item` | *(none — 0 assets)* | `Ready` |
| `creator-cta-subscribe` | `section` | `cta` | `core/section` (`narrow`, `default`), `core/stack`, `core/heading`, `core/text`, `core/divider`, `core/button` (`contrast`, `full`), `core/social-share` | *(none — 0 assets)* | `Ready` |
| `creator-newsletter-home` | `page` | `landing` | `core/section`, `core/stack`, `core/heading`, `core/text`, `core/divider`, `core/image`, `core/button`, `core/card`, `core/testimonial` (`rating: 0`), `core/spec-list`, `core/accordion`, `core/accordion-item`, `core/social-share` | `creator_desk_journal`, `creator_print_zines` | `Ready` |
| `creator-podcast-dispatch` | `page` | `landing` | `core/section`, `core/row`, `core/column`, `core/stack`, `core/heading`, `core/text`, `core/divider`, `core/image`, `core/spec-list`, `core/stats`, `core/button`, `core/social-share` | `creator_desk_journal`, `creator_microphone_studio` | `Ready` |

---

## 3. Shared Asset Manifest (`library/assets/`)

| `$media:<key>` | Target Path | Aspect Ratio, Size & Weight | Verified Accessible `alt` |
| :--- | :--- | :--- | :--- |
| `creator_desk_journal` | `library/assets/creator-desk-journal.webp` | `1600×900` (`16:9`) — `74.1 KiB` | `Quiet sunlit walnut writer desk beside a steel-mullioned window with open blank linen journal, fountain pen, and espresso cup` |
| `creator_microphone_studio` | `library/assets/creator-microphone-studio.webp` | `1600×1200` (`4:3`) — `80.0 KiB` | `Warm acoustic podcast nook with matte black studio condenser microphone, white oak desk, and ribbed sand felt panels` |
| `creator_print_zines` | `library/assets/creator-print-zines.webp` | `1600×1200` (`4:3`) — `201.5 KiB` | `Overhead still life of stacked minimalist linen-bound essay volumes and uncoated cotton paper signatures on off-white stone` |

---

## 4. Portable Block & Token Notes

- **Social Block Safety:** Uses solely `core/social-share` (`render: "native"`, client share links always visible cleanly without needing configured site options).
- **Portability Verification:**
  - [x] Zero `FORBIDDEN_CLOUD_BLOCKS` and zero `core/social-follow` (`core/social-share` verified rendering `Copy link` in English `en` site locale)
  - [x] Zero `wide`/`bleed` bands; `84%` `narrow` reading column density
  - [x] Sample schedule dates, patronage tiers, and cadence stats cleanly presented as realistic starter copy

---

## 5. 4-Lens Design Review Scorecard

| Lens | Focus Criteria | Status |
| :--- | :--- | :--- |
| **A. Aesthetic Cohesion** | Quiet single-column reader aesthetic distinct from monochrome `0px` Editorial Studio & SaaS (`diversity` + Visual QA `OVERALL: PASS`) | `[x] Verified` |
| **B. Hierarchy & Rhythm** | `narrow` (`65ch`) prose comfort, crisp `divider` cadence, `narrow` patronage ledger, clean `h2` landmark in `creator-specs-formats` | `[x] Verified` |
| **C. Responsive & A11y** | `40/40` checks `0px` overflow across `1440×900`, `1024×768`, `390×844`, `320×568` | `[x] Verified` |
| **D. Multi-Theme & CMS Fit** | Imports cleanly via `/api/admin/cloud-library/import` with crisp `800w` & `390w` `.webp` previews | `[x] Verified` |
