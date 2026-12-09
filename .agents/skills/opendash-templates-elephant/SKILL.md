---
name: opendash-templates-elephant
description: Nạp ngữ cảnh CloudLibraryV1, Architectural DNA, cầu nối ui-ux-pro-max, 4-lens Design Review và danh mục EGM của opendash-templates cho Elephant và Goldfish.
---

# OpenDash Templates Elephant Context Loader (`opendash-templates-elephant`)

Đọc skill này trước khi chạy `/egm-brainstorm`, `/egm-draft`, `/egm-review`, `/egm-review-loop`, `/egm-resolve` hoặc `/egm-drift-report` trên `opendash-templates`.

## 1. Bất biến `CloudLibraryV1` & Thiết kế Đa Bộ Mẫu

1. **Tính khả chuyển Tuyệt đối (`core/*` & Token-First — [`AGENTS.md`](../../../AGENTS.md)):**
   - Mọi node trong `document.blocks` chỉ dùng `core/*`; **cấm tuyệt đối** các block gắn chặt site trong `FORBIDDEN_CLOUD_BLOCKS` (`core/pattern-ref`, `core/contact-form`, `core/template-part`, `core/entry-*`, `core/archive-*`, `core/taxonomy-filter`, `core/search-*`, `core/menu`, `core/site-brand`, `core/video`, `core/html`, `core/toc`, `core/breadcrumbs`, `core/language-switcher`). `core/list` chỉ được phép khi `kind == "page"`.
   - Ưu tiên props theo token (`surface`, `spacing_y`, `content_width`, `tone`, `variant`, `bg_gradient`); không dán mã màu hex/font CDN ngoài vào `library/items/`.
2. **Hợp đồng Media & Trung thực Nội dung:**
   - Tham chiếu ảnh hoàn toàn qua `"$media:<key>"` (`^[a-z0-9_-]{1,48}$`) khớp `assets[].key`; 0 asset mồ côi, `<= 24` asset/item, `<= 8 MiB`/file (`image/webp`, `image/png`, `image/jpeg`), `<= 48 MiB` tổng asset/item, `<= 2 MiB`/item JSON; không rò `media_id` 64-hex cục bộ.
   - Không `lorem ipsum`, không bịa đánh giá sao, logo khách hàng hay KPI giả.
3. **7-Axis Architectural DNA & Cầu nối `ui-ux-pro-max`:**
   - Mọi collection mới phải khóa 7 trục DNA khác biệt trong `research/<collection-slug>/brief.md` trước khi tạo JSON, đồng thời chạy `ui-ux-pro-max` để lập bảng chuyển đổi cấu trúc sang `core/*` props.
   - Khi xuất mẫu từ Studio tạm cô lập (`--site <temp_dir>`), luôn chạy bên ngoài repo để không đưa `.sqlite` vào workspace.

## 2. Danh sách `GoldfishContext` theo Phạm vi

- **Lõi mặc định (luôn nạp):**
  - [`AGENTS.md`](../../../AGENTS.md)
  - [`library/README.md`](../../../library/README.md)
  - [`research/README.md`](../../../research/README.md)
  - [`research/DIFFERENTIATION-MATRIX.md`](../../../research/DIFFERENTIATION-MATRIX.md)
  - [`docs/designs/SITEMAP.md`](../../../docs/designs/SITEMAP.md)
- **Nạp có điều kiện theo phạm vi spec:**
  - `research/<collection-slug>/brief.md`, `library/collections.json`, hoặc `scripts/cloud_pack.py` kèm dải dòng `file#Lstart-Lend`.

### Quy tắc Tiết kiệm Token EGM

- Pre-scope sẵn đường dẫn `file#Lstart-Lend` trước khi gọi Goldfish; tránh đọc hàng loạt file JSON trong `library/items/` hoặc `library/assets/`.
- Giới hạn tối đa **2 vòng** `/egm-review-loop` (thường chỉ cần 1 vòng gọn để soi DNA, portability và verification).
- Truyền `Model: "flash"` cho `research`, `browser`, `egm-structural`, `egm-style`, `egm-comprehension`; giữ model cân bằng cho `egm-design`, `egm-codebase-details`, `egm-implementation-readiness`, `egm-zoom-out`.

## 3. Lệnh Chuẩn cho `### Verification Plan`

```bash
python3 scripts/cloud_pack.py --self-test
python3 scripts/cloud_pack.py check
python3 scripts/cloud_pack.py diversity
python3 ../opendash-cms/cms/scripts/capture-cloud-library-previews.py --source-dir library
python3 scripts/check-plans.py
git diff --check
```
*(Kèm kiểm chứng import `POST /api/admin/cloud-library/import` trên site tạm cô lập và kiểm tra ảnh preview trước khi chốt.)*
