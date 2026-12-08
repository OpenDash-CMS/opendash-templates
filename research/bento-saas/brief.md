# Collection Brief: Bento SaaS

- **Collection Slug:** `bento-saas`
- **Target Niches:** Developer infrastructure platforms, AI/API tooling, observability dashboards, release-driven SaaS products, and technical product launches.
- **Primary Aesthetic Style:** Centered Product Stage + 2D Asymmetric Bento Showcase (`ui-ux-pro-max` baseline: `bento-grid-showcase`, `variance=8`, `density=5` — elevated `2xl` rounded Bento modules, `radial_spotlight` centered product stage, interactive pill tabs, and split launch countdown banner).
- **Reference Sources:**
  - Collection Catalog Entry: `library/collections.json` (`key: "bento-saas"`)
  - Local Design Intelligence Baseline: `research/design-system/bento-saas/MASTER.md` *(palette and font pairings used strictly as design-brief reference; zero hardcoded hex colors or external font CDNs in `library/items/`)*
  - OpenDash Built-in Block Schemas: `../opendash-cms/cms/crates/opendash-server/src/builtin_blocks/*/block.json`

---

## 1. Visual Direction & Anti-Slop Guardrails

- **Core Visual Thesis (1 sentence):** Centered radial-spotlight hero (`stacked` product stage) opening into an asymmetric 2D Bento mosaic (`core/row` + nested `equal` sub-row + horizontal `media_position: "right"` tile), pill tabs, `3-up` SaaS `core/pricing-card` tiers, separated disclosure FAQ cards, and a split `contrast_glow` countdown banner.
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
| **Hero Archetype** | Centered stacked `radial_spotlight` product stage (`h1` centered `extrabold`, wide `16:9` console frame below dual `lg`-radius buttons) |
| **Container Width Profile** | `wide` (`16` sections) for Bento canvas, tabs, pricing, landings + `boxed` (`5` sections) for standards marquee & single-column FAQ |
| **Corner Grammar (`radius`)** | `radius: "2xl"` across images, cards, and banners; `radius: "lg"` buttons |
| **Button Voice** | `primary` + `outline` on light (`secondary` alongside `primary` on dark countdown banner), `radius: "lg"`, `variant: "link"` FAQ docs link |
| **Dominant Surface Rhythm** | Light-first (`default` -> `alt` with `brand_soft` accent) punctuated by `tone: "contrast"` & `tone: "brand"` Bento cells and dark countdown banner (`0%` dark full sections) |
| **Typography Voice** | `weight: "extrabold"` display hero, `bold` centered `h2`, `semibold` tile headers |
| **Collection-Specific Bans** | No SaaS 6/6 split hero (owned by `token-first-starter`), no `radius: "none"`, no `core/divider` print rules |

### `ui-ux-pro-max` → Portable `core/*` Structural Translation

| `ui-ux-pro-max` Query & Match | Design Dials (`Variance` / `Density`) | Non-Portable Spec (Reference Only) | Portable `core/*` Translation |
| :--- | :--- | :--- | :--- |
| `bento grid developer saas product` (`--domain landing`) -> `bento-grid-showcase` | `Variance 8/10`, `Density 5/10` | Card bg `#F5F5F7` / glass tokens + Inter | `core/card` `surface_style: "elevated"` / `"bordered"`, nested 2D Bento mosaic (`span` `5` left contrast tile + `7` right 2-col row over horizontal tile), `radius: "2xl"` |
| `event conference launch countdown` (`--domain landing`) | Hero radial spotlight + launch window | Vibrant accent glow hex | `core/section` `bg_gradient: "radial_spotlight"` hero + `core/banner` (`tone: "contrast"`, `bg_gradient: "contrast_glow"`, `content_layout: "split"`) + `core/countdown` (`variant: "pills"`) |

---

## 2. Planned Template Matrix (`section` & `page`)

| Slug | Kind (`section` \| `page`) | Category | Verified `core/*` Blocks Used | Assets (`$media:<key>`) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `bento-capabilities-mosaic` | `section` | `features` | `core/section`, `core/stack`, `core/heading`, `core/text`, `core/row`, `core/column`, `core/card` | `bento_telemetry_card`, `bento_edge_routing` | `Ready` |
| `bento-cta-countdown` | `section` | `cta` | `core/section`, `core/banner`, `core/stack`, `core/badge`, `core/heading`, `core/text`, `core/button`, `core/countdown` | *(none — 0 assets)* | `Ready` |
| `bento-developer-suite` | `page` | `landing` | `core/section`, `core/stack`, `core/badge`, `core/heading`, `core/text`, `core/button`, `core/image`, `core/row`, `core/column`, `core/card`, `core/stats`, `core/spec-list`, `core/accordion`, `core/accordion-item`, `core/banner`, `core/countdown` | `bento_command_surface`, `bento_telemetry_card`, `bento_edge_routing` | `Ready` |
| `bento-faq-developer` | `section` | `faq` | `core/section`, `core/stack`, `core/heading`, `core/text`, `core/accordion`, `core/accordion-item`, `core/button` | *(none — 0 assets)* | `Ready` |
| `bento-hero-spotlight` | `section` | `hero` | `core/section`, `core/stack`, `core/badge`, `core/heading`, `core/text`, `core/button`, `core/image` | `bento_command_surface` | `Ready` |
| `bento-metrics-velocity` | `section` | `stats` | `core/section`, `core/stack`, `core/heading`, `core/text`, `core/stats`, `core/row`, `core/column`, `core/card` | *(none — 0 assets)* | `Ready` |
| `bento-pricing-matrix` | `section` | `pricing` | `core/section`, `core/stack`, `core/heading`, `core/text`, `core/row`, `core/column`, `core/pricing-card` | *(none — 0 assets)* | `Ready` |
| `bento-product-launch` | `page` | `landing` | `core/section`, `core/stack`, `core/badge`, `core/heading`, `core/text`, `core/button`, `core/image`, `core/logo-strip`, `core/row`, `core/column`, `core/card`, `core/tabs`, `core/tab-panel`, `core/spec-list`, `core/pricing-card`, `core/accordion`, `core/accordion-item`, `core/banner`, `core/countdown` | `bento_command_surface`, `bento_telemetry_card`, `bento_edge_routing` | `Ready` |
| `bento-standards-strip` | `section` | `social-proof` | `core/section`, `core/heading`, `core/logo-strip` | *(none — 0 assets)* | `Ready` |
| `bento-workflow-tabs` | `section` | `features` | `core/section`, `core/stack`, `core/heading`, `core/text`, `core/tabs`, `core/tab-panel`, `core/row`, `core/column`, `core/image`, `core/card`, `core/spec-list` | `bento_command_surface`, `bento_edge_routing`, `bento_telemetry_card` | `Ready` |

---

## 3. Shared Asset Manifest (`library/assets/`)

| `$media:<key>` | Target Path | Aspect Ratio & Size | Accessible `alt` |
| :--- | :--- | :--- | :--- |
| `bento_command_surface` | ``library/assets/bento-command-surface.webp`` | `1600×900` (`16:9`) | `Developer command surface showing branch deploy queue, schema diff panel, and token-aligned controls` |
| `bento_telemetry_card` | ``library/assets/bento-telemetry-card.webp`` | `1600×900` (`16:9`) | `Distributed trace waterfall and latency percentile readout card for edge API monitoring` |
| `bento_edge_routing` | ``library/assets/bento-edge-routing.webp`` | `1600×900` (`16:9`) | `Multi-region edge routing schematic illustrating stateless worker nodes and WAL replica sync` |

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
