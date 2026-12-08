# Collection Brief: Editorial Studio

- **Collection Slug:** `editorial-studio`
- **Target Niches:** Independent design practices, architectural and cultural studios, boutique publishing houses, exhibition monographs, and longform editorial journals.
- **Primary Aesthetic Style:** Swiss Monochrome Print Monograph (`ui-ux-pro-max` baseline: `editorial-grid-magazine` + `portfolio-grid`, `variance=6`, `density=3` — **0 `wide` sections**, **strictly `radius: "none"` (`0px`)**, `normal` heading weight + italic notes, pure monochrome `contrast`/`outline` actions, hairline `core/divider` print rules).
- **Reference Sources:**
  - Collection Catalog Entry: `library/collections.json` (`key: "editorial-studio"`)
  - Local Design Intelligence Baseline: `research/design-system/editorial-studio/MASTER.md` *(palette and font pairings used strictly as design-brief reference; zero hardcoded hex colors or external font CDNs in `library/items/`)*
  - OpenDash Built-in Block Schemas: `../opendash-cms/cms/crates/opendash-server/src/builtin_blocks/*/block.json`

---

## 1. Visual Direction & Anti-Slop Guardrails

- **Core Visual Thesis (1 sentence):** Pure print-inspired monochrome typography: centered `boxed` display masthead over a sharp `0px` limestone plate, `3/9` hairline practice ledger, `narrow` longform essays & centered paper-alt callout CTA, zero badges, zero SaaS-blue accents, and commissioning engagements rendered via hairline `spec-list`.
- **Explicit Anti-Slop Bans:**
  - [x] Zero hardcoded color/font overrides or external CDN links in `library/items/`
  - [x] Zero repetitive cross-collection hero/CTA/FAQ cloning (enforced via `scripts/cloud_pack.py diversity` & side-by-side contact sheets)
  - [x] Zero triple-nested card borders or identical 3-up icon boxes across consecutive bands
  - [x] Zero `lorem ipsum`, fabricated star ratings, fake testimonials, compliance seals, or unverified KPI claims

---

## 1.5. Architectural DNA & `ui-ux-pro-max` Structural Translation

### Architectural DNA (Verified Unique vs. Sibling Collections)

| Axis | Specification |
| :--- | :--- |
| **Hero Archetype** | Centered `boxed` Swiss monograph masthead (`h1` `normal` weight, `line-height: "none"`, centered `0px` `contrast`/`outline` buttons, `1px` `core/divider`, `0px` `16:9` plate + caption) |
| **Container Width Profile** | **100% `boxed` (`12`) & `narrow` (`8`) — ZERO `wide` sections!** |
| **Corner Grammar (`radius`)** | **Strictly `radius: "none"` (`0px`)** across ALL images, galleries, cards, and buttons |
| **Button Voice** | **ZERO SaaS-blue `primary`/`link` buttons** — pure monochrome `contrast` + `outline` with `radius: "none"` |
| **Dominant Surface Rhythm** | Paper-light `default` + subtle `alt` framed with `border: "both"`/`"bottom"` and `core/divider` hairlines (`bg_gradient: "none"` everywhere, `0%` dark sections) |
| **Typography Voice** | `weight: "normal"` / `"medium"` headings, `italic` colophon/subcopy notes, strict `65ch` prose measure (`max_width: "prose"`), neutral charcoal `spec-list` values (`highlight: false`) |
| **Collection-Specific Bans** | **ZERO `wide` sections**, **ZERO border-radius (`none` only)**, **ZERO `primary`/`link` blue buttons**, **ZERO `core/badge`**, **ZERO `core/pricing-card`**, **ZERO fabricated star ratings** |

### `ui-ux-pro-max` → Portable `core/*` Structural Translation

| `ui-ux-pro-max` Query & Match | Design Dials (`Variance` / `Density`) | Non-Portable Spec (Reference Only) | Portable `core/*` Translation |
| :--- | :--- | :--- | :--- |
| `editorial magazine typography monograph minimalist` (`--domain style`) -> `editorial-grid-magazine` | `Variance 6/10`, `Density 3/10` | Ink/paper `#FFFFFF`/`#000000` + Inter / Playfair Display | **0 `wide` sections** (`12 boxed`, `8 narrow`), `radius: "none"` everywhere, `spacing_y: "xl"`, `weight: "normal"` headings, `core/divider` hairline print rules |
| `editorial portfolio gallery storytelling` (`--domain landing`) -> `portfolio-grid` | Masthead > Plate Gallery > Philosophy/Index > Commission Inquiry | Zero chrome SaaS shadows | Centered print CTA (`narrow`, `alt`, `border: "both"`), `core/testimonial` `variant: "editorial"` (`rating: 0`), `3/9` flat practice card + `8/4` commissioning `spec-list` + `0px` hairline card |

---

## 2. Planned Template Matrix (`section` & `page`)

| Slug | Kind (`section` \| `page`) | Category | Verified `core/*` Blocks Used | Assets (`$media:<key>`) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `editorial-agency-portfolio` | `page` | `landing` | `core/section`, `core/stack`, `core/text`, `core/heading`, `core/button`, `core/divider`, `core/image`, `core/row`, `core/column`, `core/gallery`, `core/card`, `core/spec-list` | `editorial_monolith_study`, `editorial_plate_01`, `editorial_plate_02`, `editorial_plate_03` | `Ready` |
| `editorial-cta-inquiry` | `section` | `cta` | `core/section`, `core/stack`, `core/text`, `core/heading`, `core/divider`, `core/button` | *(none — 0 assets)* | `Ready` |
| `editorial-faq-commissions` | `section` | `faq` | `core/section`, `core/stack`, `core/text`, `core/heading`, `core/divider`, `core/accordion`, `core/accordion-item`, `core/button` | *(none — 0 assets)* | `Ready` |
| `editorial-features-practice` | `section` | `features` | `core/section`, `core/row`, `core/column`, `core/stack`, `core/text`, `core/heading`, `core/divider`, `core/card` | `editorial_plate_01` | `Ready` |
| `editorial-gallery-curated` | `section` | `gallery` | `core/section`, `core/row`, `core/column`, `core/text`, `core/heading`, `core/divider`, `core/gallery` | `editorial_plate_01`, `editorial_plate_02`, `editorial_plate_03` | `Ready` |
| `editorial-hero-monolith` | `section` | `hero` | `core/section`, `core/stack`, `core/text`, `core/heading`, `core/button`, `core/divider`, `core/image` | `editorial_monolith_study` | `Ready` |
| `editorial-journal-monograph` | `page` | `landing` | `core/section`, `core/stack`, `core/text`, `core/heading`, `core/button`, `core/divider`, `core/image`, `core/testimonial`, `core/row`, `core/column`, `core/gallery`, `core/accordion`, `core/accordion-item` | `editorial_monolith_study`, `editorial_plate_01`, `editorial_plate_02`, `editorial_plate_03` | `Ready` |
| `editorial-pricing-retainer` | `section` | `pricing` | `core/section`, `core/text`, `core/heading`, `core/divider`, `core/row`, `core/column`, `core/spec-list`, `core/card`, `core/button` | *(none — 0 assets)* | `Ready` |
| `editorial-specs-index` | `section` | `specs` | `core/section`, `core/row`, `core/column`, `core/stack`, `core/text`, `core/heading`, `core/spec-list` | *(none — 0 assets)* | `Ready` |
| `editorial-thesis-quote` | `section` | `social-proof` | `core/section`, `core/stack`, `core/heading`, `core/divider`, `core/testimonial`, `core/text` | *(none — 0 assets)* | `Ready` |

---

## 3. Shared Asset Manifest (`library/assets/`)

| `$media:<key>` | Target Path | Aspect Ratio & Size | Accessible `alt` |
| :--- | :--- | :--- | :--- |
| `editorial_monolith_study` | ``library/assets/editorial-monolith-study.webp`` | `1600×900` (`16:9`) | `Sunlit architectural limestone pavilion and travertine colonnade bathed in directional daylight` |
| `editorial_plate_01` | ``library/assets/editorial-plate-01.webp`` | `1600×1200` (`4:3`) | `Linen-bound architectural monograph open to a typographic grid spread on honed limestone` |
| `editorial_plate_02` | ``library/assets/editorial-plate-02.webp`` | `1600×1200` (`4:3`) | `Quiet gallery interior with plastered arches and framed archival architectural prints under skylight` |
| `editorial_plate_03` | ``library/assets/editorial-plate-03.webp`` | `1600×1200` (`4:3`) | `Tactile studio material composition of raw travertine, brushed brass, and uncoated archival paper` |

---

## 4. Portable Block & Token Notes

- **Token-First Discipline:** All templates compose solely valid `core/*` blocks referencing `--od-*` semantic theme variables and local `$media:<key>` assets (`<= 8 MiB` cap, `0` orphan keys).
- **Portability Verification (`[x] Verified`):**
  - [x] Zero blocks from `FORBIDDEN_CLOUD_BLOCKS` and zero `core/list` query dependencies
  - [x] Verified schema compliance (`FieldType::Icon` strings, valid `stack_below` enums, valid 8-hex `bg_overlay` scrims where used)
  - [x] Verified `cloud_pack.py check` + `cloud_pack.py diversity` + `40/40` live 4-viewport QA

---

## 5. 4-Lens Design Review Scorecard

| Lens | Focus Criteria | Pass / Notes |
| :--- | :--- | :--- |
| **A. Aesthetic Cohesion** | Distinct silhouette voice, adherence to Architectural DNA & collection bans | `[x] Passed — see review-notes.md` |
| **B. Hierarchy & Rhythm** | Single `h1` in hero/landing, crisp type voice, `65ch` prose measure, balanced responsive columns | `[x] Passed — see review-notes.md` |
| **C. Responsive & A11y** | `0px` overflow at `1440×900`, `1024×768`, `390×844`, `320×568`; WCAG `>= 4.5:1` contrast; `>= 44×44px` targets | `[x] Passed — see review-notes.md` |
| **D. Multi-Theme & CMS Fit** | `cloud_pack.py check` & `diversity` pass, isolated CMS import pass, side-by-side contact-sheet QA `OVERALL: PASS` | `[x] Passed — see review-notes.md` |
