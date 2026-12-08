# Collection Brief: Enterprise Platform

- **Collection Slug:** `enterprise-platform`
- **Target Niches:** Enterprise cloud infrastructure providers, developer security platforms, zero-trust runtime teams, sovereign/VPC hosting services, and technical trust centers.
- **Primary Aesthetic Style:** Dark-First Zero-Trust Ops Console & Technical Ledger (`ui-ux-pro-max` baseline: `dark-mode-oled` + `real-time-operations-landing` + `trust-authority-conversion`, `variance=4`, `density=6` — `75%` dark `contrast` sections framing inlaid white spec tables, `line_side` heading rails, and `mono` subheadings).
- **Reference Sources:**
  - Collection Catalog Entry: `library/collections.json` (`key: "enterprise-platform"`)
  - Local Design Intelligence Baseline: `research/design-system/enterprise-platform/MASTER.md` *(palette and font pairings used strictly as design-brief reference; zero hardcoded hex colors or external font CDNs in `library/items/`)*
  - OpenDash Built-in Block Schemas: `../opendash-cms/cms/crates/opendash-server/src/builtin_blocks/*/block.json`

---

## 1. Visual Direction & Anti-Slop Guardrails

- **Core Visual Thesis (1 sentence):** Authoritative dark-first engineering architecture (`75%` `surface: "contrast"`) combining `SYS-XX` bold section kickers, `decoration: "line_side"` headings, `font_family: "mono"` module headers, crisp `sm`/`md` corners, inlaid divided SLA bars, responsive compliance tables, sovereign deployment cards (zero `pricing-card`), and a sharp `md`-radius brand action bar.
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
| **Hero Archetype** | Dark `contrast` (`contrast_glow`) 6/6 split with `SYS-01` kicker, `line_side` display H1, `sm` diagram, and 4-column inlaid `divided` SLA ledger below |
| **Container Width Profile** | `wide` tight operational grids (`100% wide` sections, tight `spacing_y: "md"`/`"lg"` density) |
| **Corner Grammar (`radius`)** | Crisp `sm` diagram frames and `md` cards/banners/buttons |
| **Button Voice** | `primary` + `secondary` on dark hero (`contrast` + `secondary` inside `tone: "brand"` action banner), `radius: "md"` |
| **Dominant Surface Rhythm** | **Dark/contrast-first** (`75.0%` `surface: "contrast"` + `text_scheme: "light"`, alternating selectively with light `alt` bordered governance/table bands) |
| **Typography Voice** | `weight: "bold"` with `decoration: "line_side"` major headings + `font_family: "mono"` card/module headings + bold uppercase `SYS-XX` kickers (no `<code>` pills) |
| **Collection-Specific Bans** | **ZERO `core/badge` pills**, **ZERO `core/pricing-card` SaaS 3-ups**, **ZERO compliance seals** (ISO/SOC2 badge claims) or client logos |

### `ui-ux-pro-max` → Portable `core/*` Structural Translation

| `ui-ux-pro-max` Query & Match | Design Dials (`Variance` / `Density`) | Non-Portable Spec (Reference Only) | Portable `core/*` Translation |
| :--- | :--- | :--- | :--- |
| `enterprise dark infrastructure security operations` (`--domain style`) -> `dark-mode-oled` | `Variance 4/10`, `Density 6/10` | Dark canvas OLED + monospace telemetry colors | `75%` `surface: "contrast"` + `text_scheme: "light"`, `spacing_y: "md"`, bold `SYS-XX` kickers, `core/heading` `font_family: "mono"` + `decoration: "line_side"` |
| `enterprise cloud security trust b2b` (`--domain landing`) -> `real-time-operations-landing` | Hero + SLA ledger + Control matrix + Sovereign licensing | Data-dense status accent hex | 4-col `core/stats` `variant: "divided"` inlaid in hero, `core/spec-list` `variant: "table"` with mobile-safe Column-1 labels (`Area`, `Tier`), `core/tabs` `style: "boxed"`, 2-col `core/card` sovereign deployment tiers + inlaid entitlement table |

---

## 2. Planned Template Matrix (`section` & `page`)

| Slug | Kind (`section` \| `page`) | Category | Verified `core/*` Blocks Used | Assets (`$media:<key>`) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `platform-cloud-infrastructure` | `page` | `landing` | `core/section`, `core/row`, `core/column`, `core/stack`, `core/text`, `core/heading`, `core/button`, `core/image`, `core/stats`, `core/logo-strip`, `core/card`, `core/tabs`, `core/tab-panel`, `core/feature-list`, `core/spec-list`, `core/banner` | `platform_topology_map`, `platform_isolation_layers`, `platform_audit_stream` | `Ready` |
| `platform-cta-architecture` | `section` | `cta` | `core/section`, `core/banner`, `core/stack`, `core/text`, `core/heading`, `core/button` | *(none — 0 assets)* | `Ready` |
| `platform-features-pipeline` | `section` | `features` | `core/section`, `core/stack`, `core/text`, `core/heading`, `core/row`, `core/column`, `core/image`, `core/card` | `platform_isolation_layers` | `Ready` |
| `platform-governance-tabs` | `section` | `features` | `core/section`, `core/stack`, `core/text`, `core/heading`, `core/tabs`, `core/tab-panel`, `core/row`, `core/column`, `core/image`, `core/feature-list` | `platform_topology_map`, `platform_isolation_layers`, `platform_audit_stream` | `Ready` |
| `platform-hero-contrast` | `section` | `hero` | `core/section`, `core/row`, `core/column`, `core/stack`, `core/text`, `core/heading`, `core/button`, `core/image`, `core/stats` | `platform_topology_map` | `Ready` |
| `platform-pricing-enterprise` | `section` | `pricing` | `core/section`, `core/stack`, `core/text`, `core/heading`, `core/row`, `core/column`, `core/card`, `core/feature-list`, `core/button`, `core/spec-list` | *(none — 0 assets)* | `Ready` |
| `platform-protocols-grid` | `section` | `social-proof` | `core/section`, `core/stack`, `core/text`, `core/heading`, `core/logo-strip` | *(none — 0 assets)* | `Ready` |
| `platform-security-trust` | `page` | `landing` | `core/section`, `core/row`, `core/column`, `core/stack`, `core/text`, `core/heading`, `core/button`, `core/image`, `core/stats`, `core/spec-list`, `core/card`, `core/accordion`, `core/accordion-item`, `core/banner` | `platform_topology_map`, `platform_isolation_layers` | `Ready` |
| `platform-specs-compliance` | `section` | `specs` | `core/section`, `core/stack`, `core/text`, `core/heading`, `core/spec-list` | *(none — 0 assets)* | `Ready` |
| `platform-stats-sla` | `section` | `stats` | `core/section`, `core/stack`, `core/text`, `core/heading`, `core/stats`, `core/row`, `core/column` | *(none — 0 assets)* | `Ready` |

---

## 3. Shared Asset Manifest (`library/assets/`)

| `$media:<key>` | Target Path | Aspect Ratio & Size | Accessible `alt` |
| :--- | :--- | :--- | :--- |
| `platform_topology_map` | ``library/assets/platform-topology-map.webp`` | `1600×900` (`16:9`) | `Multi-region cloud infrastructure topology schematic showing isolated control plane nodes, failover routing, and encrypted ingress boundaries` |
| `platform_isolation_layers` | ``library/assets/platform-isolation-layers.webp`` | `1600×900` (`16:9`) | `Layered zero-trust runtime architecture schematic illustrating sandboxed execution boundaries, build attestation, and isolated key enclaves` |
| `platform_audit_stream` | ``library/assets/platform-audit-stream.webp`` | `1600×900` (`16:9`) | `Append-only audit event ledger schematic displaying cryptographically signed log entries, retention checkpoints, and failover verification` |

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
