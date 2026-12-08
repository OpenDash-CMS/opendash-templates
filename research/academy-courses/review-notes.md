# 4-Lens Review & QA Notes: `academy-courses`

- **Collection:** `academy-courses` (`10` portable `CloudLibraryV1` packages: `8` standalone `section` items + `2` full `page` items)
- **Verification Environment:** Isolated temporary OpenDash site via `opendash.exe`, headless Playwright Chromium (`default_code = "en"`), `scripts/cloud_pack.py check` + `diversity`, `../opendash-cms/cms/scripts/build-cloud-library.py --check`, and two-pass delegated Visual QA (`OVERALL: PASS`).

---

## 1. 4-Lens Design Review Summary

### Lens A — Aesthetic Cohesion, Silhouette Uniqueness & Anti-Slop
- **Modular Syllabus Rhythm (`lg` Corners, `brand_soft` Ground):** Differentiates clearly from SaaS Bento (`academy-courses vs bento-saas: 0.636`) through interactive `core/tabs` + `core/accordion` syllabus panels, 3-up capstone `core/slider`, and non-overlapping CTA treatment.
- **Visual QA Fixes Applied:** Fixed critical dark-on-dark contrast in `academy-cta-deadline` (and separated it cleanly from dark `bento-cta-countdown`) by switching its banner to light `tone: "surface"` + `bg_gradient: "brand_soft"` (`text_scheme: "dark"`) with crisp `cards`-variant `core/countdown` tiles and `contrast` button; added explicit English unit strings (`Days`/`Hours`/`Mins`/`Secs`) on both `core/countdown` instances; tightened hero CTA copy parity (`Apply for Cohort`, `Explore Syllabus`).

### Lens B — Typography, Hierarchy & Spatial Rhythm
- **Heading Outline:** `h1=1` exclusively on `academy-hero-cohort`, `academy-bootcamp-flagship`, and `academy-course-catalog`; `h1=0, h2>=1` on all `7` section templates.

### Lens C — 4-Viewport Responsive & Accessibility Floor
- **40/40 Overflow & Render Pass:** All 10 templates returned HTTP `200` with `0px` horizontal overflow (`1440×900`, `1024×768`, `390×844`, `320×568`), zero broken images, and verified English countdown legibility on mobile `390w`.

### Lens D — Validation, Diversity & Live Preview Capture
- **Catalog & Diversity Metrics (`cloud_pack.py diversity`):** `contrast=0.0%`, widths (`narrow=0, boxed=9, wide=10, full=0, bleed=0`), `pricing=pricing-card`, `hero_signature=('wide', 'alt', 'stacked', True, False, 'left', 'bold', ('contrast', 'lg'))`, `cta_signature=('boxed', 'alt', 'banner-countdown', 'lg')`, `faq_signature=('wide', 'single', 'bordered')`, pairwise similarities: `bento-saas: 0.636`, `wellness-clinic: 0.485`, `token-first-starter: 0.472`, `event-summit: 0.471`, `enterprise-platform: 0.372`.

---

## 2. Shared Media Asset Inventory (`library/assets/`)

| Key | File | Dimensions | Size | SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| `academy_studio_workshop` | `library/assets/academy-studio-workshop.webp` | `1600×900` | `121,332 B` (`118.5 KiB`) | `540c8c5fef09f04842df560bf5e36781d94d8afd1f8d9c08931ec074472e3cdf` |
| `academy_capstone_sprint` | `library/assets/academy-capstone-sprint.webp` | `1600×900` | `92,454 B` (`90.3 KiB`) | `a6a4196039d149425ad3f3da72ae078540810df67ab63a3b21a9fab9dce8ad07` |
| `academy_mentor_critique` | `library/assets/academy-mentor-critique.webp` | `1600×900` | `130,376 B` (`127.3 KiB`) | `ea4e589245ccb10e0136ac3705812573401b34dfe01ab44c3b95f2c6722e4f8f` |

---

## 3. Captured Real `.webp` Previews (`library/previews/`)

Total across 20 captured files: `920,236 B` (`898.7 KiB`).

| Slug | Desktop Preview (`previews/<slug>.webp`) | Mobile Preview (`previews/<slug>-mobile.webp`) | JSON Size | Nodes |
| :--- | :--- | :--- | :--- | :--- |
| `academy-bootcamp-flagship` | `800×2347` — `112,022 B` | `390×5218` — `161,866 B` | `41,436 B` | `85` |
| `academy-course-catalog` | `800×1992` — `95,286 B` | `390×4950` — `166,880 B` | `28,395 B` | `49` |
| `academy-cta-deadline` | `800×500` — `8,070 B` | `390×780` — `12,476 B` | `4,590 B` | `8` |
| `academy-faq-enrollment` | `800×500` — `12,500 B` | `390×780` — `25,862 B` | `4,761 B` | `11` |
| `academy-features-syllabus` | `800×500` — `11,834 B` | `390×780` — `20,754 B` | `9,831 B` | `23` |
| `academy-hero-cohort` | `800×521` — `27,926 B` | `390×1011` — `38,002 B` | `8,596 B` | `15` |
| `academy-outcomes-quotes` | `800×500` — `18,172 B` | `390×940` — `34,664 B` | `5,696 B` | `10` |
| `academy-pricing-tuition` | `800×500` — `25,084 B` | `390×1667` — `51,306 B` | `8,431 B` | `11` |
| `academy-projects-slider` | `800×500` — `28,790 B` | `390×780` — `25,284 B` | `8,810 B` | `17` |
| `academy-specs-prerequisites` | `800×500` — `15,686 B` | `390×780` — `27,772 B` | `3,744 B` | `5` |

---

## 4. 4-Viewport Live QA Matrix (`40/40` Passed)

| Slug | `1440×900` | `1024×768` | `390×844` | `320×568` | Headings (`h1` / `h2`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `academy-bootcamp-flagship` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=1`, `h2=5` |
| `academy-course-catalog` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=1`, `h2=4` |
| `academy-cta-deadline` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=0`, `h2=1` |
| `academy-faq-enrollment` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=0`, `h2=1` |
| `academy-features-syllabus` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=0`, `h2=1` |
| `academy-hero-cohort` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=1`, `h2=0` |
| `academy-outcomes-quotes` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=0`, `h2=1` |
| `academy-pricing-tuition` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=0`, `h2=1` |
| `academy-projects-slider` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=0`, `h2=1` |
| `academy-specs-prerequisites` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `PASS (0px)` | `h1=0`, `h2=1` |
