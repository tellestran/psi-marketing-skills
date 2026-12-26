# Thương hiệu PSI Group

Mục lục: Logo · Màu · Chữ · Khoảng cách và hình khối · Họa tiết · Biểu tượng · Ảnh · Văn phong · Điều cần xác nhận

## Logo (`assets/logo/`)

Đen, đỏ, vàng là màu cờ Đức; mặt trời trên đường chân trời thay dấu chấm chữ I; quả địa cầu thay chữ O trong GROUP; P chồng lên S gợi các chặng nối tiếp.

| File | Dùng khi |
|---|---|
| `psi-logo-mau.svg` | Bản chính, nền trắng hoặc rất sáng |
| `psi-logo-trang.svg` | Trên đỏ trầm và trên ảnh |
| `psi-logo-nen-toi.svg` | Nền than: chữ P và GROUP đổi sang trắng |
| `psi-logo-mot-mau.svg` | Đóng dấu, khắc, in một màu; nền vàng |
| `psi-bieu-trung-{vang,do,trang}.svg` | Favicon, ảnh đại diện (chữ I, có sẵn nền vuông) |

- **Khoảng trống:** x = bề rộng thân chữ I ≈ 14% chiều cao logo. Chừa ít nhất 1x mọi phía.
- **Cỡ nhỏ nhất:** logo cao 44px (in 12mm). Nhỏ hơn thì dùng biểu trưng.
- **Không:** kéo méo, đổi màu, đặt bản chữ đen trên nền tối, đặt trên ảnh rối.
- Tỉ lệ khung: logo 715:592, biểu trưng 1:1. Chỉ đặt một chiều.

## Màu

| Token `--psi-*` | Mã | Vai trò |
|---|---|---|
| red-600 | #871b20 | Đỏ PSI: khối màu lớn, chân trang; nút khi rê chuột |
| red-500 | #a01c20 | Nút chính, liên kết |
| red-700 | #6b1418 | Nút khi nhấn |
| red-400 | #de4a55 | Bước giữa quy trình |
| red-50 | #fbeeee | Nền đỏ nhạt |
| yellow | #fbc62c | Điểm nhấn, nút trên nền tối |
| gold | #edbb38 | Bản đồ, nút vàng khi rê chuột |
| yellow-50 | #fff6da | Nền vàng nhạt |
| orange | #f7941d | Bước cuối quy trình |
| ink / charcoal | #231f20 / #333333 | Chữ chính / khối nền tối |
| gray-600 / 400 / 200 | #5d5e5e / #8a8b8e / #d9dbde | Chữ phụ / viền ô nhập / đường kẻ |
| mist / white | #f3f5f8 / #ffffff | Nền phụ / nền chính |
| logo-red / flag-red | #ee3129 / #ed1c24 | Chỉ trong logo / chỉ trong bản đồ |
| success / info / warning / error | #1f7a4d / #1d5fa8 / #b45309 / #c8102e | Trạng thái |

Đỏ là màu thương hiệu nên lỗi không bao giờ chỉ báo bằng màu: luôn kèm biểu tượng và câu chỉ cách sửa.

### Tương phản (chữ thường cần 4,5:1; chữ từ 24px cần 3:1)

| Chữ / nền | Tỉ lệ |
|---|---|
| ink / trắng | 16,3 |
| trắng / than | 12,6 |
| ink / vàng | 10,2 |
| trắng / đỏ PSI (red-600) | 9,5 |
| vàng / than | 7,9 |
| trắng / đỏ hành động (red-500), và ngược lại | 7,8 |
| vàng / đỏ PSI | 5,9 |
| gray-600 / mist | 5,9 |
| trắng / red-400 | 4,0 (chỉ chữ lớn) |
| trắng / cam | 2,2 (không dùng cho chữ) |
| vàng / trắng | 1,5 (không dùng cho chữ) |

## Chữ

Chỉ một font: Montserrat, nhúng sẵn qua `assets/css/fonts.css`.

| Vai trò | Độ đậm | Cỡ web | Giãn dòng |
|---|---|---|---|
| Hiển thị | Bold 700 | 40–72px | 1,08 |
| Tiêu đề 1 | Bold 700 | 32–52px | 1,15 |
| Tiêu đề 2 | Bold 700 | 26–36px | 1,2 |
| Tiêu đề 3 | Bold 700 | 22px | 1,3 |
| Dòng dẫn | Light 300 | 20–26px | 1,4 |
| Nội dung | Regular 400 | 16px | 1,65 |
| Chú thích | Regular 400 | 14px | 1,5 |

Light chỉ dùng từ 20px. Không nhỏ hơn 14px, tối đa khoảng 70 ký tự mỗi dòng, hạn chế viết hoa cả câu, không căn đều hai bên.

## Khoảng cách và hình khối

Bội số 4px: 4, 8, 12, 16, 24, 32, 48, 64, 96. Bo góc: 6px ô nhập và nhãn ngành, 12px thẻ và ảnh, 20px khung lớn, tròn hết cho nút và nhãn. Đổ bóng: `--psi-shadow-card`, `--psi-shadow-float`. Lưới: <640px 4 cột khe 16; 640–1023 8 cột khe 20; ≥1024 12 cột khe 24, rộng tối đa 1240px, ảnh được tràn mép. Chuyển động 160ms / 320ms, tắt khi người dùng chọn giảm chuyển động.

## Họa tiết (`assets/motifs/`)

| File | Dùng cho |
|---|---|
| `ban-do-duc.svg` | Đầu trang chủ, trang bìa; luôn cắt tràn mép phải |
| `song-psi.svg` | Phần giới thiệu, Pathway – Success – Integration; đặt chữ P, S, I vào ba nhịp sóng nếu cần |
| `vong-tron-chong.svg` | Chỉ cho quy trình có thứ tự |
| `dai-thoi-gian.svg` | Chỉ cho lịch sử công ty; kéo giãn ngang thoải mái |

Quy trình 5 bước đi màu: #5d5e5e, #231f20, #de4a55, #a01c20, #f7941d. Chữ trên #de4a55 và #f7941d dùng ink, còn lại dùng trắng.

## Biểu tượng (`assets/icons/`)

Khung 24px, nét 1,75, đầu bo tròn, màu `currentColor`: đỏ trầm khi đứng một mình, trắng trong vòng tròn màu. Luôn có nhãn chữ. Cần hình chưa có thì vẽ thêm cùng quy cách.

Chèn inline (để `color` ăn vào): dán nội dung file SVG thẳng vào HTML. Dùng `<img>` thì biểu tượng ra màu đen.

## Ảnh

Người thật, nơi thật, ánh sáng tự nhiên, không phủ lớp màu. Ưu tiên ảnh thật của PSI hơn ảnh mẫu mua sẵn.

- Nước Đức: địa danh nhận ra ngay, trời thoáng.
- Người lao động: đang ở nơi làm việc, thấy rõ nghề. Cần sự đồng ý trước khi đăng.
- Dấu mốc công ty: cho mục giới thiệu và tin tức, không làm ảnh đầu trang chủ.

Chữ trên ảnh chỉ ở vùng trời trống; không có thì tách chữ sang khối màu bên cạnh. Skill không kèm ảnh nào: dùng ảnh người dùng cung cấp.

## Văn phong

Minh bạch, uy tín, trách nhiệm. Nhãn nút là động từ nói rõ điều sẽ xảy ra.

| Tình huống | Nên | Không |
|---|---|---|
| Kết quả | "PSI hướng dẫn chuẩn bị hồ sơ và đồng hành khi xin visa." | "Cam kết đậu visa 100%." |
| Thu nhập | Con số đã được xác nhận, kèm "tùy ngành và khu vực" | "Lương khủng, giàu nhanh." |
| Số tiền | "2.750 EUR/tháng" | "2.750EUR/ tháng", "€2750" |
| Từ tiếng Đức | "Ausbildung (đào tạo nghề)" ở lần đầu tiên | "Ausbildung" không giải thích |
| Tên công ty | "PSI Group" / "PSI" | "Psi", "P.S.I", "PSI GROUP" giữa câu |

## Điều cần xác nhận

Bản màu trên nền tối và biểu trưng chữ I là đề xuất mới của design system. Mã màu quy đổi từ CMYK trong hồ sơ năng lực: với in cần màu chính xác, nhắc người dùng đối chiếu file logo gốc.
