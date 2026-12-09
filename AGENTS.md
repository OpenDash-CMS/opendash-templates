# Agent Guidelines for `opendash-templates`

This repository hosts design research, collection briefs, and portable **`CloudLibraryV1`** template packages for [OpenDash CMS](https://github.com/OpenDash-CMS/opendash-cms). Review [README.md](README.md), [library/README.md](library/README.md), and [research/README.md](research/README.md) before authoring templates.

## 0. Quy trình EGM Tinh gọn (7 Bước & Cầu nối `research/`)

`opendash-templates` áp dụng **quy trình 7 bước EGM Tinh gọn** cho collection mới, thay đổi schema `CloudLibraryV1` hoặc pipeline `scripts/cloud_pack.py` (chi tiết tại [docs/designs/README.md](docs/designs/README.md)):

1. **Đề bài (Owner):** Chủ dự án nêu bộ collection mới hoặc thay đổi schema/pipeline/diversity.
2. **Nghiên cứu EGM (Agent — Elephant + Goldfish + `ui-ux-pro-max`):** Nạp ngữ cảnh qua [`.agents/skills/opendash-templates-elephant/SKILL.md`](.agents/skills/opendash-templates-elephant/SKILL.md) và [docs/designs/SITEMAP.md](docs/designs/SITEMAP.md). Với collection mới, viết `research/<collection-slug>/brief.md` (7-axis Architectural DNA + `ui-ux-pro-max` Structural Translation) và tạo `docs/designs/<collection-slug>.md` làm cổng duyệt EGM trỏ trực tiếp tới `research/<collection-slug>/{brief,review-notes}.md` (không viết trùng), rồi đăng ký vào `SITEMAP.md` và chạy 1 vòng Goldfish gọn (hoặc bỏ qua nếu Owner yêu cầu làm nhanh).
3. **Giải thích bằng ngôn ngữ tự nhiên (Agent):** Tóm tắt cho Owner: **collection/thay đổi làm gì, 7-axis DNA & danh sách item, phần không làm, và rủi ro portability/diversity**.
4. **Duyệt hướng (Owner):** Owner chốt phương án → đặt `**Status:** Approved` kèm đủ 3 trường provenance (`**Approved By:**`, `**Approval Evidence:**`, `**Goldfish Review:**`) và không còn `Open Questions` mở hay `TODO`/`TBD`.
5. **Triển khai & Kiểm chứng:** Hoàn thiện `library/items/`, `library/assets/`, `library/previews/`, `research/<collection-slug>/review-notes.md`; chạy `cloud_pack.py --self-test`, `cloud_pack.py check`, `cloud_pack.py diversity`, kiểm chứng import cô lập, `python3 scripts/check-plans.py`, `git diff --check` và 1 lượt drift-check gọn (`/egm-drift-report`).
6. **Báo cáo bằng ngôn ngữ tự nhiên (Agent):** Tóm tắt hạng mục đã xong, kết quả `cloud_pack.py` & visual QA thực chạy, giới hạn còn lại (nếu có) và branch/SHA/PR.
7. **Chốt, Merge & Cập nhật SITEMAP:** Merge vào `main` (qua PR hoặc commit/merge nhánh linh hoạt) và cập nhật trạng thái trong [docs/designs/SITEMAP.md](docs/designs/SITEMAP.md).

- **Ngưỡng miễn spec (Fast-Track):** Chỉnh sửa nhỏ 1–2 item có sẵn, thay ảnh trong `library/assets/`, chụp lại preview `.webp` hoặc cập nhật nhỏ ở `research/` / README có thể làm thẳng không cần mở spec mới.
- **Tiết kiệm Token EGM:** Truyền `file#Lstart-Lend` cho Goldfish; tối đa 2 vòng review; truyền `Model: "flash"` cho `research`, `browser`, `egm-structural`, `egm-style`, `egm-comprehension`.

## 1. `CloudLibraryV1` Portability & Honesty Guardrails

- **Core-Only Portable Blocks:** Every node in `document.blocks` must use `core/*` blocks. Never include site-bound or unsafe blocks in `FORBIDDEN_CLOUD_BLOCKS` (`core/pattern-ref`, `core/contact-form`, `core/template-part`, `core/entry-*`, `core/archive-*`, `core/taxonomy-filter`, `core/search-*`, `core/menu`, `core/site-brand`, `core/video`, `core/html`, `core/toc`, `core/breadcrumbs`, `core/language-switcher`). `core/list` is permitted **only** when `kind == "page"`.
- **Token-First Cross-Theme Design:** Prefer semantic Core props (`surface`, `spacing_y`, `content_width`, `tone`, `variant`, `bg_gradient`) over brittle inline overrides so templates adapt gracefully across any installed OpenDash theme.
- **Strict Media & Asset Contract:**
  - Reference bundled images solely via `"$media:<key>"` (`^[a-z0-9_-]{1,48}$`) matching `assets[].key`.
  - Keep every `assets[]` entry used (`0` orphan assets), `<= 24` assets per template, `<= 8 MiB` per file (`image/webp`, `image/png`, `image/jpeg`), `<= 48 MiB` total assets per item, and `<= 2 MiB` per item JSON.
  - Never leak 64-hex local `media_id` strings or reference external image/font/CSS CDNs.
- **Content Honesty:** Never use `lorem ipsum`, fake user reviews, invented star ratings, fabricated client logo walls, or unverified KPI claims. Write domain-authentic copy or clearly scoped starter placeholders.

## 1.5. Cross-Collection Structural Diversity & `ui-ux-pro-max` Bridge

To prevent multiple collections from converging on the same SaaS wireframe when previewed on `opendash-starter`, every collection must lock structural differentiation **before** JSON authoring begins:

- **Architectural DNA Contract (Mandatory Before JSON):** Every `research/<collection-slug>/brief.md` must declare a unique 7-axis **Architectural DNA** distinct from every existing collection in `library/collections.json`:
  1. `hero_archetype` (unique per collection — e.g., asymmetric split + photo, centered `radial_spotlight` product stage, dark ops command + inlaid SLA bar, centered monochrome print masthead, or full-bleed photographic `core/banner`).
  2. `container_width_profile` (intentional distribution across `narrow`, `boxed`, `wide`, `full`/`bleed` — never default every collection to `100% wide`).
  3. `corner_grammar` (`radius`: sharp `none`, crisp `sm`/`md`, standard `lg`, soft `xl`/`2xl`, or `full` pills).
  4. `button_voice` (`variant` + `radius` — non-SaaS monochrome, editorial, and hospitality collections should avoid bright `primary` SaaS buttons in favor of `contrast`, `outline`, `secondary`, or `link`).
  5. `dominant_surface_rhythm` (`light-first`, `dark/contrast-first`, `paper-monochrome + dividers/borders`, or `full-bleed photo banners + spacious storytelling`).
  6. `typography_voice` (`weight`: `normal`/`medium` vs `semibold` vs `bold`/`extrabold`, `font_family: "mono"` for technical modules, `italic`, `align`, `decoration: "line_side"`/`"underline"`).
  7. `collection_specific_bans` (hard bans preventing SaaS cloning — e.g., banning `core/badge` eyebrow pills and 3-column `core/pricing-card` grids in editorial/hospitality collections).
- **Mandatory `ui-ux-pro-max` Structural Translation Bridge:** Because Token-First portability forbids pasting hex palettes or Google Fonts CDNs into `library/items/`, authors MUST run `ui-ux-pro-max` (`--design-system` PLUS `--domain style` and `--domain landing`) and record a **Structural Translation Table** mapping `Variance`, `Density`, `Style Checklist` items (e.g., `border-radius: 0px`, hairline grid rules, centered display type, dark OLED operations console), and `Section Order` directly onto portable `core/*` block types and props.
- **Multi-Collection / Swarm Differentiation Matrix Rule:** When authoring `>= 2` collections in parallel (including `/swarm`), the coordinator must lock one shared Cross-Collection Differentiation Matrix upfront and inject sibling silhouettes and exclusive bans into every worker brief so workers cannot converge.

## 2. Multi-Style Design Review & Live QA Gates

Every template or collection under `library/items/` should be reviewed through four lenses before shipping:

1. **Lens A — Aesthetic Cohesion, Silhouette Uniqueness & Anti-Slop:** Lock the visual thesis and 7-axis Architectural DNA in `research/<collection-slug>/brief.md` before building. Reject generic AI tropes (unmotivated purple gradients, triple-nested card wrappers, repetitive 3-up icon boxes on every band, badge-eyebrow + arrow-CTA spam) and ensure every collection passes `python3 scripts/cloud_pack.py diversity`.
2. **Lens B — Typography, Hierarchy & Spatial Rhythm:** Maintain one primary focal point per section, proper heading outline (`h1` reserved for hero/page lead; `h2`–`h4` for downstream sections), comfortable prose measure (`60–75ch`), and responsive `grid_12` spans (`desktop`, `tablet`, `mobile`, `stack_below`).
3. **Lens C — 4-Viewport Responsive & Accessibility Floor:** Confirm `0px` horizontal overflow (`scrollWidth <= innerWidth`) across `1440×900`, `1024×768`, `390×844`, and `320×568`, WCAG `>= 4.5:1` text contrast, `>= 44×44px` interactive targets, and descriptive `alt` text on every `assets[]` entry.
4. **Lens D — Validation, Isolated Import, Diversity & Cross-Collection Visual QA:**
   - Treat `library/` (`items/`, `assets/`, `previews/`) as the canonical deliverable; run `python3 scripts/cloud_pack.py check` (which runs static schema checks, upstream checks, and the cross-collection structural diversity gate; inspect details with `python3 scripts/cloud_pack.py diversity`).
   - Test `POST /api/admin/cloud-library/import` (or optional Hub ZIP import) only against an **isolated temporary site** (`--site <temp_dir>` on an ephemeral port — never touch shared live/demo databases).
   - Capture real desktop (`800w`) and mobile (`390w`) `.webp` previews with `../opendash-cms/cms/scripts/capture-cloud-library-previews.py --source-dir library`, then build side-by-side comparison contact sheets (Hero, Offerings/Pricing, CTA, Flagship Landing) and verify silhouette distinctness in a delegated visual QA subagent before shipping.
   - **Packaging & Future Hub Sync Note:** Local `dist/` packaging (`cloud_pack.py build` / `pack-zip`) is optional and intentionally minimal while `opendashcms.com` completes its Cloud Library Hub workflows; future template publishing is planned for agents uploading directly from `library/` via Hub API & MCP.

## 3. Artifact & Git Hygiene

- Never commit `/dist/`, `*.zip`, raw Stitch HTML exports, expiring signed Stitch download URLs, credentials, bearer tokens, `.sqlite`/`.db` files, runtime logs, or machine-specific absolute paths.
- Keep `git diff --check` clean (LF endings, zero trailing whitespace) on every commit.

## 4. Binary & Schema Discovery

- **OpenDash CLI:** Resolve via `OPENDASH_BIN` or sibling checkout (`../opendash-cms/cms/target/debug/opendash` on macOS/Linux, `..\opendash-cms\cms\target\debug\opendash.exe` on Windows).
- **Schema Probe:** Run `"$OPENDASH_BIN" docs --ai` (or inspect `opendash://docs/ai`, `opendash://blocks/digest`, `opendash://schemas/builder`) before authoring new block layouts.
- **Isolated Studio-First Authoring (Recommended):** Prefer crafting patterns/pages visually in an isolated temporary Studio site outside this repo (`"$OPENDASH_BIN" init <temp_dir>` + `"$OPENDASH_BIN" --site <temp_dir> serve` — never initialize `.sqlite` inside `opendash-templates/`) and exporting directly into `library/` via `"$OPENDASH_BIN" cloud-library export --site-root <temp_dir> --source <pattern:slug|page:slug> --out library ...`, which automatically rewrites local `media_id` references to `"$media:<key>"` with verified `sha256` digests. Use direct JSON editing + `cloud_pack.py asset-entry` for fine-tuning or scripted variants.
- **Authoring Skills:** Install `opendash-theme-kit` from `../opendash-cms/cms/packages/opendash-theme-kit` when authoring/reviewing OpenDash UI outside `opendash-cms`.

### Bundled Design Intelligence (`.agents/skills/ui-ux-pro-max`)

- **Collection Design System Briefs:** Generate structured moodboard/design-system specs into `research/` before authoring templates:
  ```bash
  python3 .agents/skills/ui-ux-pro-max/scripts/search.py "<niche> <style>" --design-system -p "<Collection Name>" --persist --output-dir research
  ```
- **Targeted Design Review Lookups:** Query domain rules (`style`, `color`, `typography`, `ux`, `landing`) during 4-lens critiques:
  ```bash
  python3 .agents/skills/ui-ux-pro-max/scripts/search.py "<query>" --domain <style|color|typography|ux|landing>
  ```
- **OpenDash Portability Bridge:** Use `ui-ux-pro-max` font pairings, hex palettes, and layout patterns as design-brief intelligence only — never paste external `fonts.googleapis.com` or CDN links into `library/items/`, and always translate layouts into portable `core/*` block props and `"$media:<key>"` local assets.

## 5. Response Summary Protocol (Mandatory)

- **Required block at the end of every response:** Always conclude with a `Bước tiếp theo (Next Step)` section containing 3 concise items:
  - **Đã xong (Done):** Summary of completed work with relevant file paths, PR links, branch, or commit SHA.
  - **Đang chờ (Waiting):** What decision, review, or input is awaited and from whom (write `"Không có"` / `"None"` if unblocked).
  - **Bước tiếp theo đề xuất (Suggested Next Step):** 1–2 concrete actionable next steps with a clear default recommendation (avoid passive endings).
