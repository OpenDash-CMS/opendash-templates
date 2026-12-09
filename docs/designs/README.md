# OpenDash Templates — Đặc tả Thiết kế theo Chuẩn EGM (`docs/designs/`)

Thư mục này lưu trữ các đặc tả thiết kế kỹ thuật và cổng duyệt EGM cho `opendash-templates` theo quy trình **EGM Tinh gọn (7 Bước) có cầu nối trực tiếp tới `research/`**. Toàn bộ danh mục thiết kế được quản lý tại [`SITEMAP.md`](SITEMAP.md).

## 1. Quy trình Chuẩn 7 Bước EGM Tinh gọn & Cầu nối `research/`

1. **Bước 1 — Đề bài (Owner):** Chủ dự án nêu bộ collection mới, thay đổi schema `CloudLibraryV1` hoặc thay đổi pipeline `scripts/cloud_pack.py` / diversity / preview.
2. **Bước 2 — Nghiên cứu EGM (`Elephant` + `Goldfish` + `ui-ux-pro-max`):**
   - Nạp ngữ cảnh qua [`opendash-templates-elephant`](../../.agents/skills/opendash-templates-elephant/SKILL.md), [`AGENTS.md`](../../AGENTS.md), [`library/README.md`](../../library/README.md), [`research/README.md`](../../research/README.md) và [`SITEMAP.md`](SITEMAP.md).
   - **Không viết trùng nội dung với `research/`:** Với một collection mới, soạn `research/<collection-slug>/brief.md` từ [`TEMPLATE-BRIEF.md`](../../research/TEMPLATE-BRIEF.md) (7-axis Architectural DNA + `ui-ux-pro-max` Structural Translation), còn `docs/designs/<collection-slug>.md` giữ vai trò **spec & cổng duyệt EGM** (`Status`, provenance, Overview/Goals/Non-Goals, `## Detailed Implementation Plan`, `### Verification Plan`) và liên kết thẳng tới `../../research/<collection-slug>/brief.md` + `../../research/<collection-slug>/review-notes.md`.
   - Đăng ký spec vào [`SITEMAP.md`](SITEMAP.md). Chạy 1 vòng Goldfish gọn kiểm tra tính khả chuyển `core/*`, độ khác biệt DNA và hợp đồng asset (hoặc bỏ qua nếu Owner yêu cầu làm nhanh).
3. **Bước 3 — Giải thích bằng Ngôn ngữ Tự nhiên (Agent):** Tóm tắt cho Owner: **collection/thay đổi làm gì, DNA kiến trúc & danh sách item, phần không làm, và rủi ro portability/diversity**.
4. **Bước 4 — Duyệt hướng (`Status: Approved`):** Owner chốt phương án → đặt ở đầu `docs/designs/<feature>.md`:
   - `**Status:** Approved`
   - `**Approved By:** Owner | <Coordinator> (delegated)`
   - `**Approval Evidence:** <link PR/comment hoặc ngày xác nhận>`
   - `**Goldfish Review:** <preset/personas · ngày · reviewed baseline/SHA>`
   - Không còn `Open Questions` mở hay `TODO`/`TBD` (kiểm tra tự động bằng `python3 scripts/check-plans.py`).
5. **Bước 5 — Triển khai & Kiểm chứng:**
   - Xuất/soạn item vào `library/items/`, asset vào `library/assets/`, chụp preview thật `library/previews/`, ghi kết quả 4-lens vào `research/<collection-slug>/review-notes.md`.
   - Chạy kiểm chứng cuối đợt: `python3 scripts/cloud_pack.py --self-test`, `python3 scripts/cloud_pack.py check`, `python3 scripts/cloud_pack.py diversity`, test import trên site tạm cô lập, `python3 scripts/check-plans.py`, `git diff --check`, kèm 1 lượt kiểm tra drift gọn (`/egm-drift-report`).
6. **Bước 6 — Báo cáo Tự nhiên (Agent):** Báo cáo rõ ràng trong chat: **collection/item đã xong, kết quả `cloud_pack.py check/diversity` & visual QA thực chạy, giới hạn còn lại (nếu có) và branch/SHA/PR**.
7. **Bước 7 — Chốt, Merge & Cập nhật SITEMAP:**
   - Merge vào `main` (qua PR hoặc commit/merge nhánh linh hoạt), cập nhật trạng thái trong [`SITEMAP.md`](SITEMAP.md) (`Implemented (<sha>)` hoặc `**Verified**` kèm bằng chứng `docs/verification/` nếu có).

### Ngưỡng miễn spec (Fast-Track)

- **Bắt buộc mở spec EGM:** Mở collection mới, thay đổi schema `CloudLibraryV1` / `FORBIDDEN_CLOUD_BLOCKS`, sửa pipeline `scripts/cloud_pack.py`, hoặc đổi quy tắc diversity / capture preview.
- **Có thể làm thẳng không cần mở spec mới:** Tinh chỉnh nội dung/bố cục cho 1–2 item có sẵn, thay ảnh trong `library/assets/`, chụp lại preview `.webp`, hoặc cập nhật nhỏ ở `research/` / README.

## 2. Cấu trúc Chuẩn của một File Thiết kế (`docs/designs/<feature>.md`)

1. **Phần Đặc tả (`FeatureRange`):** `## Overview`, `## The Problem`, `## Goals`, `## Non-Goals`, `## Open Questions`, `## Critical User Journeys (CUJs)`, `## Technical Plan (Architecture)` (liên kết tới `research/<slug>/brief.md`, DNA & `core/*` block scope, schema/asset constraints), `## Alternatives Considered`, `## Non-Functional Requirements`.
2. **Phần Triển khai Chi tiết (`DetailedRange`):** `## Detailed Implementation Plan` (`### Target Files to Create/Modify` hoặc các `### Slice S01..Sn`) và `### Verification Plan`.
