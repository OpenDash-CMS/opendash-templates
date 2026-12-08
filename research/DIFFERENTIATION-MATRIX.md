# Cross-Collection Structural Differentiation Matrix (11 Collections)

This matrix governs structural variety across all **5 existing baseline** and **6 newly built** `CloudLibraryV1` collections (**11 collections / 110 templates total**) so every collection renders a distinct visual silhouette even under the neutral `opendash-starter` default theme and passes `python scripts/cloud_pack.py check` + `diversity`.

---

## 1. Master 11-Collection Fingerprint Comparison

| Collection | Status | Hero Signature `(width, surface, layout, badge, divider, h1_align, h1_weight, btn)` | CTA Signature `(width, surface, mode, radius)` | FAQ Signature `(width, layout, style)` | Pricing Mode | `wide` Budget | Corners (`radius`) | Primary Button Voice |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `token-first-starter` | Ready (50 baseline) | `('wide', 'default', 'split', True, False, 'left', 'bold', ('primary', 'theme'))` | `('wide', 'contrast', 'split', 'theme')` | `('wide', 'split', 'bordered')` | `pricing-card` | 100% `wide` | `theme` | `primary` (`theme`) |
| `bento-saas` | Ready (50 baseline) | `('wide', 'default', 'stacked', True, False, 'center', 'extrabold', ('primary', 'lg'))` | `('wide', 'default', 'banner-countdown', 'lg')` | `('boxed', 'single', 'separated')` | `pricing-card` | ~76% `wide`, ~24% `boxed` | `2xl` / `lg` | `primary` / `secondary` (`lg`) |
| `enterprise-platform` | Ready (50 baseline) | `('wide', 'contrast', 'split', False, False, 'left', 'bold', ('primary', 'md'))` | `('wide', 'contrast', 'banner-solid', 'md')` | `None` | `custom/spec` (2-col SLA cards + table) | 100% `wide` | `sm` / `md` | `primary` (`md`) + monospace |
| `editorial-studio` | Ready (50 baseline) | `('boxed', 'default', 'stacked', False, True, 'center', 'normal', ('contrast', 'none'))` | `('narrow', 'alt', 'centered', 'none')` | `('narrow', 'single', 'minimal')` | `custom/spec` (commissioning `spec-list`) | **0% `wide`** (`boxed` + `narrow`) | `none` (`0px`) | `contrast` / `outline` (`none`) |
| `commerce-hospitality` | Ready (50 baseline) | `('bleed', 'contrast', 'banner', False, False, 'center', 'semibold', ('secondary', 'full'))` | `('bleed', 'contrast', 'banner-photo', 'full')` | `('boxed', 'split', 'minimal')` | `custom/spec` (tasting / atelier `spec-list`) | **0% `wide`** (`boxed` + `bleed`) | `xl` + `full` | `secondary` / `outline` (`full`) |
| **`wellness-clinic`** | **Ready** | `('boxed', 'alt', 'split', False, False, 'left', 'semibold', ('outline', 'full'))` | `('boxed', 'alt', 'split', 'full')` | `('boxed', 'split', 'bordered')` | `custom/spec` (2×2 fee `cards` + superbill strip) | **0% `wide`** (`20 boxed`) | `xl` + `full` | `outline` / `secondary` (`full`) |
| **`academy-courses`** | **Ready** | `('wide', 'alt', 'stacked', True, False, 'left', 'bold', ('contrast', 'lg'))` | `('boxed', 'alt', 'banner-countdown', 'lg')` | `('wide', 'single', 'bordered')` | `pricing-card` (3-tier Self-Paced / Cohort / Team) | ~52% `wide` (`10`), ~48% `boxed` (`9`) | `lg` | `contrast` / `outline` (`lg`) |
| **`event-summit`** | **Ready** | `('bleed', 'brand', 'banner', False, False, 'left', 'extrabold', ('contrast', 'none'))` | `('bleed', 'brand', 'banner-solid', 'none')` | `('wide', 'split', 'minimal')` | `pricing-card` (dark `contrast` 2-col pass grid) | 20% `wide` (`4`), 30% `bleed` (`6`), 15% `full` (`3`), 35% `boxed` (`7`) | `none` | `contrast` / `secondary` (`none`) |
| **`creator-newsletter`** | **Ready** | `('narrow', 'default', 'stacked', False, True, 'left', 'semibold', ('contrast', 'full'))` | `('narrow', 'default', 'centered', 'full')` | `('narrow', 'single', 'separated')` | `custom/spec` (`narrow` single-col patronage ledger) | **0% `wide`** (`16 narrow`, `3 boxed`) | `sm` + `full` | `contrast` (`full`) + `outline` |
| **`property-realestate`** | **Ready** | `('full', 'default', 'split', False, True, 'left', 'medium', ('contrast', 'none'))` | `('full', 'contrast', 'banner-photo', 'none')` | `('boxed', 'single', 'minimal')` | `custom/spec` (full-width tabular unit release + dossier strip) | **0% `wide`** (`11 boxed`, `6 full`, `2 bleed`) | `none` / `sm` | `contrast` / `outline` (`none`) |
| **`nonprofit-impact`** | **Ready** | `('boxed', 'default', 'stacked', False, False, 'left', 'bold', ('primary', 'md'))` | `('boxed', 'default', 'banner-solid', 'md')` | `('boxed', 'single', 'separated')` | `custom/spec` (2-col embedded `spec-list` giving cards) | **0% `wide`** (`17 boxed`, `2 bleed`) | `md` | `primary` / `outline` (`md`) |

---

## 2. Verified Aggregate Diversity Metrics (`11` Collections, `110` Items)

- **Hero & CTA Signature Uniqueness:** **`11 / 11` distinct hero signatures** AND **`11 / 11` distinct CTA signatures** (`0` collisions).
- **Verified Catalog `wide` Width Ratio:** **`32.9%` `wide`** (`cloud_pack.py diversity` PASS, well below the `80.0%` gate).
- **Verified Maximum Pairwise Cosine Similarity:** **`0.814`** (`commerce-hospitality vs wellness-clinic`; strictly below the `0.900` gate and `< 0.85` target).
- **`core/pricing-card` Usage Across Pricing Collections:** `4 / 11` (**36.4%**, below `60.0%` — `token-first-starter`, `bento-saas`, `academy-courses`, `event-summit`; the remaining `7` use structurally distinct `core/spec-list` `cards`/`table`/`specs` or custom `core/card` layouts).
- **Schema & Visual QA Adjustments Applied Across Built Items:**
  - `core/button` (`radius` enum `'theme'|'none'|'md'|'lg'|'full'`) and `core/card` (`radius` enum `'theme'|'none'|'md'|'lg'|'xl'|'2xl'`) do not include `'sm'`, so `event-summit` standardizes buttons, cards, and galleries on sharp `'none'` (`0px`).
  - `core/badge` (`variant: "subtle"`, `tone: "primary"`), `core/gallery.columns` (`string` responsive values `"3"/"2"/"1"`), `core/text.font_size` (`'sm'|'base'|'lg'|'xl'`), and explicit English `core/countdown` unit labels (`Days`/`Hours`/`Mins`/`Secs`) + `cards` tiles on dark `contrast`/`brand` banners guarantee valid imports and `>= 4.5:1` contrast.
  - `summit-speakers-lineup` uses `v_align: "stretch"` without `equal_rows: true` across heterogeneous photo + icon rows so Row 2 avoids empty vertical card bloat; `property-hero-residence` supplies explicit responsive section padding so `content_width: "full"` retains `20px` mobile horizontal gutters; `summit-specs-venue` sets `spec-list variant="cards"` inside dark `contrast`.
- **Under-Utilized `core/*` Blocks Unlocked Across the 6 New Collections:**
  - `core/slider` + `core/slide` (`academy-courses`, `property-realestate`, `nonprofit-impact`)
  - `core/feature-list` (`wellness-clinic`, `academy-courses`, `nonprofit-impact`)
  - `core/popup` (`event-summit` venue & transit modal `#venue-transit`)
  - `core/social-share` (`creator-newsletter` minimal and pill distribution strips — avoiding site-bound `core/social-follow`)
  - `core/row` `equal_rows: true` (`wellness-clinic` homogeneous 1:1 suite cards, `nonprofit-impact` homogeneous 4:3 field dispatches)

---

## 3. Exclusive Guardrails Preventing Cross-Collection Convergence

1. **Zero `FORBIDDEN_CLOUD_BLOCKS` & Zero Site-Bound Social Dependencies:** Never include `core/social-follow`, `core/contact-form`, `core/menu`, `core/entry-*`, `core/archive-*`, or `core/toc`.
2. **Hero Left-vs-Right & Banner Polarity:**
   - Image-left split belongs exclusively to **`wellness-clinic`** (`5/7`, `alt` surface).
   - Full-bleed dark photo hero belongs to `commerce-hospitality` (centered `semibold` `secondary` pill); **`event-summit`** owns full-bleed `brand` poster banner (left-aligned `extrabold` `contrast` `sm` button + `countdown`); **`property-realestate`** owns `content_width: "full"` `7/5` architectural split with `0px` sharp frames + inline `stats`.
   - Stacked heroes stay cleanly distinct: `bento-saas` (`wide`, centered + badge + spotlight), `editorial-studio` (`boxed`, centered `normal` + `divider`), **`creator-newsletter`** (`narrow`, left-aligned author + `divider` + `social-share`), **`nonprofit-impact`** (`boxed`, left-aligned mission + 3-col transparent `stats` above `16:9` field photo).
3. **Typography Decoration Ownership:** `enterprise-platform` (`line_side` + `mono`), `editorial-studio` (`normal` + `italic`), **`wellness-clinic`** (`underline` accent), **`event-summit`** (`display` `extrabold`), **`property-realestate`** (`medium` + crisp rule divider).
4. **Honesty Floor:** Zero `lorem ipsum`, zero fabricated star ratings (`rating: 0` on all editorial/patient quotes), zero fake client/sponsor logo walls, and all starter metric placeholders (`nonprofit-impact` annual allocation, `wellness-clinic` fee schedule, `creator-newsletter` patronage specs) clearly scoped as sample template data.
