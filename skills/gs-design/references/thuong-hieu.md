# Thương hiệu GS Professional

Mục lục: Logo · Màu · Chữ · Khoảng cách và hình khối · Họa tiết · Biểu tượng · Ảnh · Văn phong · Điều cần xác nhận

## Logo (`assets/logo/`)

Hai vòng tay nâng quả địa cầu, một chấm ngọc đánh dấu điểm đến. Ba dáng: `dung` (đứng, bản chính), `ngang` (đầu trang web, chữ ký email), `bieu-trung` (favicon, ảnh đại diện). Mỗi dáng có bốn bản màu:

| Đuôi file | Dùng khi |
|---|---|
| `-mau` | Nền trắng hoặc rất sáng |
| `-trang` | Trên xanh đêm, ngọc đậm và trên ảnh |
| `-nen-toi` | Nền xanh đêm: phần xanh đổi sang trắng, ngọc sáng hơn |
| `-mot-mau` | Đóng dấu, khắc, in một mực |

Ví dụ: `gs-dung-mau.svg`, `gs-ngang-nen-toi.svg`. Với logo ngang và biểu trưng, design system chỉ có bản màu; các bản khác suy ra bằng cách đổi màu theo logo đứng.

- **Khoảng trống:** x = đường kính chấm ngọc ≈ 8% chiều cao logo đứng, khoảng 14% chiều cao logo ngang. Chừa ít nhất 1x mọi phía.
- **Cỡ nhỏ nhất:** logo đứng cao 120px (in 30mm); logo ngang cao 48px (in 12mm); dưới 48px dùng biểu trưng.
- **Không:** kéo méo, đổi màu, đặt bản màu trên nền tối, đặt trên ảnh rối.
- Tỉ lệ khung: đứng 1014:1410, ngang 1600:540, biểu trưng 1:1. Chỉ đặt một chiều.

## Màu

| Token `--gs-*` | Mã | Vai trò |
|---|---|---|
| navy-700 | #032d56 | Màu logo. Tiêu đề, nút chính, khối thương hiệu |
| navy-600 | #0b4a85 | Nút khi rê chuột |
| navy-900 | #021b36 | Khối tối, nút khi nhấn, chữ trên hổ phách |
| navy-300 / 50 | #8aa9c6 / #e9eff5 | Nét họa tiết / nền nhãn |
| amber-500 | #d38c14 | Màu logo. Nút trên nền tối |
| amber-400 | #e6a93c | Rê chuột, viền nhấn |
| amber-700 / 50 | #855205 / #fcf3e2 | Chữ hổ phách trên trắng / nền ghi chú |
| teal-500 | #03949d | Màu logo. Mảng nhấn, chữ lớn |
| teal-700 | #046a71 | Liên kết, biểu tượng, khối phụ |
| teal-300 / 50 | #6fcdd2 / #e4f4f5 | Nhấn trên nền tối / nền ghi chú |
| ink / gray-600 | #12202f / #536171 | Chữ chính / chữ phụ |
| gray-400 / gray-200 | #7f8b98 / #d5dce4 | Viền ô nhập / đường kẻ |
| mist / white | #f3f6f9 / #ffffff | Nền phụ / nền chính |
| success / info / warning / error | #1f7a4d / #1d5fa8 / #a84a06 / #c8102e | Trạng thái |

Cảnh báo gần với hổ phách, thông tin gần với xanh đêm, nên trạng thái luôn kèm biểu tượng và câu chỉ cách xử lý.

### Tương phản (chữ thường cần 4,5:1; chữ từ 24px cần 3:1)

| Chữ / nền | Tỉ lệ |
|---|---|
| ink / trắng | 16,4 |
| trắng / xanh đêm (navy-700) | 13,8 |
| teal-300 / xanh đêm | 7,4 |
| amber-700 / trắng | 6,5 |
| teal-700 / trắng, và ngược lại | 6,3 |
| navy-900 / hổ phách (amber-500) | 6,2 |
| gray-600 / mist | 5,8 |
| hổ phách / xanh đêm | 4,9 |
| teal-500 / trắng, và ngược lại | 3,6 (chỉ chữ lớn) |
| hổ phách / trắng | 2,7 (không dùng cho chữ) |

## Chữ

`assets/css/fonts.css` nhúng sẵn STIX Two Text (giữ dáng chữ GS trong logo) và Montserrat.

| Vai trò | Font | Cỡ web | Giãn dòng |
|---|---|---|---|
| Hiển thị | STIX Bold | 42–78px | 1,08 |
| Tiêu đề 1 | STIX Bold | 34–56px | 1,12 |
| Tiêu đề 2 | STIX Bold | 28–40px | 1,2 |
| Tiêu đề 3 | STIX Bold | 26px | 1,25 |
| Tiêu đề nhỏ | Montserrat Bold | 17px | 1,3 |
| Dòng dẫn | Montserrat Light | 20–26px | 1,4 |
| Nội dung | Montserrat Regular | 16px | 1,65 |
| Nhãn giãn chữ | Montserrat SemiBold, giãn 0,2em, viết hoa | 14px | 1,5 |
| Chú thích | Montserrat Regular | 14px | 1,5 |

STIX Two không dưới 24px. Dòng thứ hai của tiêu đề lớn có thể dùng STIX Regular 400. Nhãn giãn chữ (`.gs-label`) chỉ cho cụm dưới bốn từ, mỗi màn hình một lần. Không nhỏ hơn 14px, tối đa khoảng 70 ký tự mỗi dòng, không căn đều hai bên.

## Khoảng cách và hình khối

Bội số 4px: 4, 8, 12, 16, 24, 32, 48, 64, 96. Bo góc: 6px nút, ô nhập, nhãn ngành; 10px thẻ, ảnh; 18px khung lớn; tròn hết cho nhãn trạng thái. Đổ bóng: `--gs-shadow-card`, `--gs-shadow-float`. Lưới: <640px 4 cột khe 16; 640–1023 8 cột khe 20; ≥1024 12 cột khe 24, rộng tối đa 1240px. Chuyển động 160ms / 320ms, tắt khi người dùng chọn giảm chuyển động.

## Họa tiết (`assets/motifs/`)

| File | Dùng cho |
|---|---|
| `vong-tay.svg` | Đầu trang, trang bìa; phóng lớn, luôn cắt tràn ít nhất một mép |
| `dia-cau-nen-toi.svg` | Vòng tay kèm địa cầu, cho mảng xanh đêm ở mép phải |
| `kinh-tuyen.svg` | Nền cho khối tối; nét mảnh, không đặt chữ đè lên đường giao |
| `diem-ngoc.svg` | Một chấm nổi giữa lưới chấm nhạt, chỉ ra một điều quan trọng nhất |
| `dai-chang-duong.svg` | Lịch sử công ty và quy trình; chỉ mốc hiện tại mang màu hổ phách |

## Biểu tượng (`assets/icons/`)

Khung 24px, nét 1,75, đầu bo tròn, màu `currentColor`: ngọc đậm khi đứng một mình, xanh đêm trong vòng tròn. Luôn có nhãn chữ. Cần hình chưa có thì vẽ thêm cùng quy cách.

Chèn inline (để `color` ăn vào): dán nội dung file SVG thẳng vào HTML. Dùng `<img>` thì biểu tượng ra màu đen.

## Ảnh

Người thật, nơi thật, ánh sáng tự nhiên, không phủ lớp màu. Địa điểm nhận ra ngay, trời thoáng. Người đang ở nơi làm việc, thấy rõ nghề; cần sự đồng ý trước khi đăng. Ảnh dấu mốc công ty dành cho giới thiệu và tin tức, không làm ảnh đầu trang chủ. Chữ trên ảnh chỉ ở vùng trống; không có thì tách chữ sang khối màu bên cạnh.

Design system gốc chỉ có ảnh minh họa mượn từ bộ PSI, nên skill không kèm ảnh nào: dùng ảnh người dùng cung cấp.

## Văn phong

Chuyên nghiệp, rõ ràng, nói điều làm được. Nhãn nút là động từ nói rõ điều sẽ xảy ra.

| Tình huống | Nên | Không |
|---|---|---|
| Kết quả | "GS hướng dẫn chuẩn bị hồ sơ và theo sát từng bước." | "Cam kết thành công 100%." |
| Năng lực | Nêu con số kèm năm và nguồn | "Đơn vị số một, uy tín hàng đầu." |
| Số tiền | "2.750 EUR/tháng" | "2.750EUR/ tháng", "€2750" |
| Từ chuyên ngành | Giải thích bằng tiếng Việt ở lần đầu tiên | Dùng từ nước ngoài không giải thích |
| Tên công ty | "GS Professional" / "GS" | "Gs", "G.S", "GS PROFESSIONAL" giữa câu |

## Điều cần xác nhận

Logo ngang, biểu trưng tách riêng và bản màu trên nền tối là đề xuất mới của design system. Ba màu chính đo từ ảnh logo: với in cần màu chính xác, nhắc người dùng xin file logo gốc. Design system chưa có tên dịch vụ, số liệu hay thông tin liên hệ chính thức của GS: hỏi người dùng, không tự điền.
