# Collection Brief: Commerce & Hospitality

- **Collection Slug:** `commerce-hospitality`
- **Target Niches:** Flagship physical craft objects, stoneware and studio furniture editions, seasonal tasting-menu dining rooms, and boutique hospitality houses.
- **Primary Aesthetic Style:** Full-Bleed Atmospheric Storytelling & Tactile Craft (`ui-ux-pro-max` baseline: luxury hospitality + `Storytelling-Driven`, `variance=5`, `density=3` — edge-to-edge full-bleed photographic `core/banner` hero & CTA, spacious `boxed` alternating flat left/right photo stories, `xl` craft photography, `2-column` seasonal menus, and monochrome `full` pill buttons).
- **Reference Sources:**
  - Collection Catalog Entry: `library/collections.json` (`key: "commerce-hospitality"`)
  - Local Design Intelligence Baseline: `research/design-system/commerce-hospitality/MASTER.md` *(palette and font pairings used strictly as design-brief reference; zero hardcoded hex colors or external font CDNs in `library/items/`)*
  - OpenDash Built-in Block Schemas: `../opendash-cms/cms/crates/opendash-server/src/builtin_blocks/*/block.json`

---

## 1. Visual Direction & Anti-Slop Guardrails

- **Core Visual Thesis (1 sentence):** Edge-to-edge full-bleed photographic `core/banner` hero and reservation footer (`bleed: true`, dark `#0f172a` translucent scrim) framing spacious `boxed` alternating borderless `4:3` craft narratives, 2-column tasting menus (`variant: "menu"`), pottery studio notes, and monochrome `full`-pill buttons (`0` SaaS-blue accents).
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
| **Hero Archetype** | Edge-to-edge `bleed: true` full-bleed photographic `core/banner` (`craft_dining_room` + `#0f172a8c` scrim, `v_align: "end"`, centered italic eyebrow, `semibold` H1, `secondary` `full` pill CTA) |
| **Container Width Profile** | **`bleed` (`6`) + `boxed` (`14`) — ZERO `wide` sections!** Spacious `spacing_y: "xl"` throughout `boxed` chapters |
| **Corner Grammar (`radius`)** | `radius: "xl"` on `4:3` craft photography & quote/gallery frames; `radius: "full"` pill buttons; `radius: "none"` full-bleed banners |
| **Button Voice** | **ZERO SaaS-blue `primary`/`link` buttons** — `secondary` pill buttons on dark photo banners; `contrast` + `outline` `full`-pill buttons on light bands |
| **Dominant Surface Rhythm** | Warm spacious `default` & `alt` chapters (`30%` dark-scrimmed full-bleed photo `banner` framing open/close) |
| **Typography Voice** | `weight: "semibold"` headings + `italic` studio metadata tags (`<em>...</em>`) + neutral dark charcoal menu pricing (`highlight: false`) |
| **Collection-Specific Bans** | **ZERO `wide` sections**, **ZERO `primary`/`link` blue buttons**, **ZERO `core/badge`**, **ZERO `core/pricing-card`**, **ZERO countdowns, star ratings, or client logo strips** |

### `ui-ux-pro-max` → Portable `core/*` Structural Translation

| `ui-ux-pro-max` Query & Match | Design Dials (`Variance` / `Density`) | Non-Portable Spec (Reference Only) | Portable `core/*` Translation |
| :--- | :--- | :--- | :--- |
| `luxury hospitality` + `storytelling` (`--domain style` / `--domain landing`) | `Variance 5/10`, `Density 3/10` | Warm limestone + `Playfair Display SC` + `Karla` | Full-bleed `core/banner` (`bleed: true`, `bg_image`, `#0f172a8c` / `#0f172a99` dark scrim) hero & reservation banner + spacious `boxed` (`spacing_y: "xl"`) storytelling bands |
| `boutique product craft hospitality menu` (fallback to general `Storytelling-Driven` + `menu` patterns after 0-match query) | `Storytelling-Driven`, relaxed `Density 3/10` | Artisanal framing + tasting menu | Alternating `core/card` (`surface_style: "flat"`, `tone: "ghost"`, `media_position: "left"`/`"right"`, `radius: "xl"`), `core/spec-list` (`variant: "menu"`), bordered `muted` quote card, monochrome `full` pill CTAs |

---

## 2. Planned Template Matrix (`section` & `page`)

| Slug | Kind (`section` \| `page`) | Category | Verified `core/*` Blocks Used | Assets (`$media:<key>`) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `craft-boutique-hospitality` | `page` | `landing` | `core/section`, `core/banner`, `core/stack`, `core/text`, `core/heading`, `core/button`, `core/divider`, `core/spec-list`, `core/card`, `core/row`, `core/column`, `core/image`, `core/gallery` | `craft_dining_room`, `craft_flagship_object`, `craft_atelier_detail` | `Ready` |
| `craft-cta-reservation` | `section` | `cta` | `core/section`, `core/banner`, `core/stack`, `core/text`, `core/heading`, `core/button` | `craft_atelier_detail` | `Ready` |
| `craft-faq-concierge` | `section` | `faq` | `core/section`, `core/row`, `core/column`, `core/card`, `core/text`, `core/heading`, `core/button`, `core/accordion`, `core/accordion-item` | *(none — 0 assets)* | `Ready` |
| `craft-features-spaces` | `section` | `features` | `core/section`, `core/stack`, `core/text`, `core/heading`, `core/card`, `core/button` | `craft_flagship_object`, `craft_atelier_detail` | `Ready` |
| `craft-flagship-edition` | `page` | `landing` | `core/section`, `core/banner`, `core/stack`, `core/text`, `core/heading`, `core/button`, `core/card`, `core/row`, `core/column`, `core/image`, `core/spec-list`, `core/gallery`, `core/accordion`, `core/accordion-item` | `craft_dining_room`, `craft_flagship_object`, `craft_atelier_detail` | `Ready` |
| `craft-gallery-tactile` | `section` | `gallery` | `core/section`, `core/stack`, `core/text`, `core/heading`, `core/gallery` | `craft_flagship_object`, `craft_atelier_detail`, `craft_dining_room` | `Ready` |
| `craft-hero-flagship` | `section` | `hero` | `core/section`, `core/banner`, `core/stack`, `core/text`, `core/heading`, `core/button` | `craft_dining_room` | `Ready` |
| `craft-menu-seasonal` | `section` | `specs` | `core/section`, `core/stack`, `core/text`, `core/heading`, `core/divider`, `core/spec-list` | *(none — 0 assets)* | `Ready` |
| `craft-pricing-experiences` | `section` | `pricing` | `core/section`, `core/row`, `core/column`, `core/stack`, `core/text`, `core/heading`, `core/spec-list`, `core/button`, `core/image`, `core/card` | `craft_flagship_object` | `Ready` |
| `craft-specs-provenance` | `section` | `specs` | `core/section`, `core/row`, `core/column`, `core/image`, `core/stack`, `core/text`, `core/heading`, `core/spec-list` | `craft_atelier_detail` | `Ready` |

---

## 3. Shared Asset Manifest (`library/assets/`)

| `$media:<key>` | Target Path | Aspect Ratio & Size | Accessible `alt` |
| :--- | :--- | :--- | :--- |
| `craft_flagship_object` | ``library/assets/craft-flagship-object.webp`` | `1600×1200` (`4:3`) | `Hand-turned stoneware carafe and brass pour-over vessel arranged on honed limestone in natural daylight` |
| `craft_atelier_detail` | ``library/assets/craft-atelier-detail.webp`` | `1600×1200` (`4:3`) | `Close-up material study of unglazed stoneware texture, woven flax linen, and hand-planed walnut joinery` |
| `craft_dining_room` | ``library/assets/craft-dining-room.webp`` | `1600×1200` (`4:3`) | `Intimate boutique dining room with limewashed plaster walls, solid oak tables, and stoneware serviceware` |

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
