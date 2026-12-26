# Thiết kế sản phẩm

## Website và giao diện

Nạp theo thứ tự `tokens.css`, `fonts.css`, `components.css` từ `assets/css/`. Chỉ dùng nhóm token "vai trò" (`--gs-bg`, `--gs-text`, `--gs-action`, `--gs-border`...) trong code trang, để đổi giao diện từ một nguồn. Khi đưa vào dự án thì chép file vào dự án và sửa đường dẫn font.

Mọi class mang tiền tố `gs-`: `.gs-btn` (`-primary`, `-outline`, `-accent`, `-light`, `-link`, `-sm`, `-lg`), `.gs-heading`, `.gs-label`, `.gs-field`, `.gs-check`, `.gs-card`, `.gs-facts`, `.gs-pill`, `.gs-chip`, `.gs-alert`, `.gs-tabs`, `.gs-faq`, `.gs-steps` + `.gs-disc`, `.gs-head`, `.gs-foot`. Logo đầu/chân trang mang class `gs-logo`. Nền tối thêm class `gs-dark`. Xem `components.css` để biết cấu trúc con mà mỗi class cần.

Nhờ tiền tố, GS dùng được trên cùng một trang với PSI mà không đè lên nhau.

Phải có: trạng thái hover / active / focus / disabled, vùng chạm từ 44px, lỗi form nói cách sửa, bản di động (nút chính rộng hết khung).

## Ấn phẩm in

Đặt `.canvas` theo mm, thêm bleed 3mm mỗi cạnh, giữ chữ cách mép cắt ít nhất 5mm. Xuất `--pdf` (khổ lấy từ `@page{size:...}` trong CSS).

| Ấn phẩm | Khổ thành phẩm |
|---|---|
| Name card | 90×54mm |
| Tờ rơi A5 | 148×210mm |
| Poster A3 | 297×420mm |
| Standee | 800×2000mm (làm ở tỉ lệ 1:2, ghi rõ) |

Logo đứng in từ 30mm, logo ngang từ 12mm; name card dùng logo ngang. PDF này là RGB: nói với người dùng nhà in cần chuyển CMYK và soát màu xanh đêm và hổ phách trên bản in thử.

## Quà tặng và vật phẩm (áo, cốc, túi, bút, biển)

- Giao hai thứ: file in (SVG logo đúng biến thể, kích thước mm) và mockup để duyệt.
- Vật nền trắng: bản màu. Nền xanh đêm: bản nền tối. Nền ngọc đậm: bản trắng. Khắc, thêu, in một màu: bản một màu.
- Diện tích nhỏ (bút, huy hiệu): logo ngang hoặc biểu trưng.
- Mockup dựng bằng SVG hoặc công cụ tạo ảnh; nếu dùng AI, tạo vật trơn rồi ghép logo thật lên.
