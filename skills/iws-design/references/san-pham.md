# Thiết kế sản phẩm

## Website và giao diện

Nạp theo thứ tự `tokens.css`, `fonts.css`, `components.css` từ `assets/css/`. Chỉ dùng nhóm token "vai trò" (`--iws-bg`, `--iws-text`, `--iws-action`, `--iws-border`...) trong code trang, để đổi giao diện từ một nguồn. Khi đưa vào dự án thì chép file vào dự án và sửa đường dẫn font.

Component có sẵn: `.btn` (`-primary`, `-outline`, `-accent`, `-light`, `-link`, `-sm`, `-lg`), `.heading`, `.field`, `.check`, `.card`, `.facts`, `.pill`, `.chip`, `.alert`, `.tabs`, `.faq`, `.steps`, `.site-head`, `.site-foot`, `.crumb`, `.pager`, `.quote`. Nền tối thêm class `dark`. Xem `components.css` để biết cấu trúc con mà mỗi class cần.

Phải có: trạng thái hover / active / focus / disabled, vùng chạm từ 44px, lỗi form nói cách sửa, bản di động (nút chính rộng hết khung).

Số điện thoại, email, giá, thời lượng trong mẫu chỉ là ví dụ.

## Ấn phẩm in

Đặt `.canvas` theo mm, thêm bleed 3mm mỗi cạnh, giữ chữ cách mép cắt ít nhất 5mm. Xuất `--pdf` (khổ lấy từ `@page{size:...}` trong CSS).

| Ấn phẩm | Khổ thành phẩm |
|---|---|
| Name card | 90×54mm |
| Tờ rơi A5 | 148×210mm |
| Poster A3 | 297×420mm |
| Standee | 800×2000mm (làm ở tỉ lệ 1:2, ghi rõ) |

Logo dọc in từ 30mm; name card dùng logo ngang. PDF này là RGB: nói với người dùng nhà in cần chuyển CMYK và soát màu đỏ vang trên bản in thử.

## Quà tặng và vật phẩm (áo, cốc, túi, bút, biển)

- Giao hai thứ: file in (SVG logo đúng biến thể, kích thước mm) và mockup để duyệt.
- Vật nền trắng: bản màu. Nền xanh đêm / mận: bản nền tối. Đỏ vang: bản trắng. Khắc, thêu, in một màu: bản một màu.
- Diện tích nhỏ (bút, huy hiệu): logo ngang hoặc biểu trưng.
- Mockup dựng bằng SVG hoặc công cụ tạo ảnh; nếu dùng AI, tạo vật trơn rồi ghép logo thật lên.
