# Thương hiệu IWS Group

Mục lục: Logo · Màu · Chữ · Khoảng cách và hình khối · Họa tiết · Biểu tượng · Ảnh · Văn phong · Điều chưa được xác nhận

## Logo (`assets/logo/`)

Ba lớp chevron đi lên + tên + khẩu hiệu "We work for your success".

| File | Dùng khi |
|---|---|
| `iws-doc-mau.svg` | Bản chính, nền trắng hoặc rất sáng |
| `iws-doc-trang.svg` | Trên nền đỏ vang và ảnh tối |
| `iws-doc-nen-toi.svg` | Nền xanh đêm / tím mận |
| `iws-doc-mot-mau.svg` | Đóng dấu, khắc, in một màu |
| `iws-ngang-*.svg` | Đầu trang, chữ ký email, bảng hẹp (không có khẩu hiệu) |
| `iws-bieu-trung-*.svg` | Favicon, ảnh đại diện |

Design system chỉ định nghĩa logo ngang bản màu; các bản ngang khác được suy ra bằng cách đổi màu theo bản dọc tương ứng.

- **Khoảng trống:** x = nửa bề dày dải chevron trên cùng ≈ 7% chiều cao logo dọc. Chừa ít nhất 1x mọi phía.
- **Cỡ nhỏ nhất:** logo dọc cao 128px (in 30mm); logo ngang cao 24px; biểu trưng 16px. Cần nhỏ hơn thì đổi sang biến thể gọn hơn.
- **Không:** kéo méo, đổi màu, đặt bản màu trên nền tối, đặt trên ảnh rối.
- Tỉ lệ khung: dọc 1908:1257, ngang 2310:330, biểu trưng 1:1. Chỉ đặt một chiều (width hoặc height).

## Màu

| Token `--iws-*` | Mã | Vai trò |
|---|---|---|
| navy-900 | #1c1a33 | Chevron trên, nền tối, chân trang |
| plum-700 | #3e3050 | Tên công ty, khối thương hiệu |
| wine-600 | #7f3454 | Nút chính, liên kết, khẩu hiệu |
| wine-700 / 800 | #6a2a45 / #54213a | Rê chuột / nhấn |
| wine-400 | #a9577a | Bước cuối, chevron trên nền tối |
| rose-200 | #eabfce | Điểm nhấn trên nền tối |
| plum-500 / 200 / 50 | #63527c / #cfc8da / #f3f1f7 | Bước giữa / viền / khối phụ |
| wine-50 | #f9eff3 | Nền trích dẫn |
| ink / gray-600 | #201e2b / #5f5d69 | Chữ chính / chữ phụ |
| gray-400 / gray-200 | #8a8894 / #dcdae2 | Viền ô nhập / đường kẻ |
| mist / white | #f5f4f8 / #ffffff | Nền phụ / nền chính |
| success / info / warning / error | #1f7a4d / #1d5fa8 / #b45309 / #c8102e | Trạng thái |

Lỗi dùng đỏ tươi riêng (không dùng đỏ vang), luôn kèm biểu tượng và câu chỉ cách sửa.

### Tương phản (chữ thường cần 4,5:1; chữ từ 24px cần 3:1)

| Chữ / nền | Tỉ lệ |
|---|---|
| ink / trắng | 16,3 |
| trắng / xanh đêm | 16,8 |
| trắng / mận | 12,0 |
| hồng phấn / xanh đêm | 10,3 |
| trắng / đỏ vang | 8,3 |
| hồng phấn / mận | 7,3 |
| gray-600 / mist | 5,8 |
| hồng phấn / đỏ vang | 5,0 |
| wine-400 / xanh đêm | 3,4 (chỉ chữ lớn) |
| hồng phấn / trắng | 1,6 (không dùng cho chữ) |

## Chữ

`assets/css/fonts.css`: Montserrat nhúng sẵn; Playfair Display tải từ Google Fonts (cần mạng khi xuất ảnh).

| Vai trò | Font | Cỡ web | Giãn dòng |
|---|---|---|---|
| Hiển thị | Playfair 600 | 40–72px | 1,2 |
| Tiêu đề 1 | Playfair 600 | 32–52px | 1,25 |
| Tiêu đề 2 | Playfair 600 | 26–36px | 1,3 |
| Tiêu đề 3 | Playfair 600 | 22px | 1,35 |
| Dòng dẫn | Playfair italic | 20–26px | 1,45 |
| Nội dung | Montserrat 400 | 16px | 1,65 |
| Chú thích | Montserrat 400 | 14px | 1,5 |

Không nhỏ hơn 14px trên web, Playfair không dưới 18px, tối đa khoảng 70 ký tự mỗi dòng. Viết hoa cả câu chỉ có ở khẩu hiệu trong logo. Dấu nhận diện tiêu đề mục: chevron nhỏ 44×30 đỏ vang (nền tối: hồng phấn), xem `.heading h2::before`.

## Khoảng cách và hình khối

Bội số 4px: 4, 8, 12, 16, 24, 32, 48, 64, 96. Bo góc: 2px nhãn, 4px nút/ô nhập/thẻ, 8px khung lớn, tròn hết chỉ cho thông báo nổi. Đổ bóng: `--iws-shadow-card`, `--iws-shadow-float`. Lưới: <640px 4 cột khe 16; 640–1023 8 cột khe 20; ≥1024 12 cột khe 24, rộng tối đa 1240px. Chuyển động 160ms / 320ms, tắt khi người dùng chọn giảm chuyển động.

## Họa tiết (`assets/motifs/`)

| File | Dùng cho |
|---|---|
| `ba-tang.svg` | Trang bìa, đầu trang; được phóng lớn, cắt tràn mép |
| `nen-chevron.svg` | Nền phụ, đậm tối đa 22%, không đặt sau đoạn văn dài |
| `mui-ten-tien-trinh.svg` | Chỉ cho quy trình có thứ tự |
| dải thời gian | Gradient navy → plum → wine, chỉ cho lịch sử công ty |

Khung lục giác: `clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%)`, tỉ lệ 364:420.

Quy trình 5 bước đi màu: #1c1a33, #3e3050, #63527c, #7f3454, #a9577a.

## Biểu tượng (`assets/icons/`)

Khung 24px, nét 1,75, đầu bo tròn, màu `currentColor`: đỏ vang khi đứng một mình, trắng trên khối màu. Luôn có nhãn chữ. Cần hình chưa có thì vẽ thêm cùng quy cách.

Chèn inline (để `color` ăn vào): dán nội dung file SVG thẳng vào HTML. Dùng `<img>` thì biểu tượng ra màu đen.

## Ảnh

Người thật, nơi thật, ánh sáng tự nhiên, không phủ lớp màu. Địa danh nhận ra ngay, trời thoáng. Chữ trên ảnh chỉ ở vùng trời trống; không có vùng trống thì tách chữ sang khối xanh đêm cạnh ảnh. Khung lục giác chỉ cho ảnh chủ thể ở giữa. Ảnh con người cần sự đồng ý trước khi đăng.

Design system gốc chỉ có ảnh minh họa mượn từ bộ PSI, nên skill không kèm ảnh nào: dùng ảnh người dùng cung cấp.

## Văn phong

Rõ ràng, tận tâm, chỉ hứa điều làm được. Nhãn nút là động từ nói rõ điều sẽ xảy ra.

| Tình huống | Nên | Không |
|---|---|---|
| Kết quả | "IWS đồng hành từ chuẩn bị hồ sơ đến khi bạn ổn định công việc." | "Cam kết thành công 100%." |
| Thu nhập | "Mức lương tùy ngành, khu vực và kinh nghiệm." | "Lương khủng, giàu nhanh." |
| Số tiền | "2.750 EUR/tháng" | "2.750EUR/ tháng", "€2750" |
| Khẩu hiệu | "We work for your success" giữ tiếng Anh | đổi, rút gọn, tự dịch trong logo |
| Tên công ty | "IWS Group" / "IWS" | "Iws", "I.W.S", "IWS GROUP" giữa câu |

## Điều chưa được IWS xác nhận

Logo ngang, bản màu trên nền tối và biểu trưng tách riêng là "đề xuất mới". Ba màu chính lấy mẫu từ ảnh bitmap của logo; chữ trong file logo cũng là mặt nạ bitmap, không phải vector. Với in khổ lớn hoặc in màu chính xác, nhắc người dùng xin file vector gốc.
