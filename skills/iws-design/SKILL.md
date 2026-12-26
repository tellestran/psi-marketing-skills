---
name: iws-design
description: Thiết kế hình ảnh, ấn phẩm, sản phẩm và chỉnh sửa nội dung hình ảnh theo hệ thống thiết kế IWS Group (logo chevron, xanh đêm / tím mận / đỏ vang, Playfair Display + Montserrat). Dùng skill này bất cứ khi nào người dùng nhắc tới IWS / IWS Group và muốn tạo hoặc sửa thứ gì nhìn được - post mạng xã hội, story, banner, poster, tờ rơi, standee, name card, slide, áo/cốc/túi, mockup, landing page, giao diện web, thay chữ trên ảnh, chèn logo, ghép ảnh, cắt khung lục giác, đổi kích thước - kể cả khi họ không nói "design system". Cũng dùng khi cần kiểm tra một thiết kế IWS có đúng thương hiệu không.
---

# Thiết kế theo hệ thống IWS Group

Mục tiêu: website và ấn phẩm IWS "nói cùng một giọng". Chất liệu lấy từ `assets/`, không vẽ lại logo hay tự chọn màu.

`<skill>` bên dưới là thư mục chứa file này.

## Chọn đường đi

| Việc | Làm thế nào | Đọc thêm |
|---|---|---|
| Ảnh mới: post, story, banner, poster | HTML + CSS, xuất PNG bằng `scripts/render.py` | mục "Làm ảnh" |
| Sửa nội dung ảnh: đổi chữ, chèn logo, ghép, cắt | Giữ file gốc, dựng lại lớp chữ/logo | `references/sua-anh.md` |
| Sản phẩm: web/UI, ấn phẩm in, quà tặng, mockup | Token + component, hoặc khổ in | `references/san-pham.md` |
| Kiểm tra thiết kế có sẵn | `scripts/check.py` cho HTML, soát bằng mắt theo "Tự soát" | `references/thuong-hieu.md` |

Đọc `references/thuong-hieu.md` trước lần thiết kế đầu tiên trong phiên: có bảng màu, tương phản, logo, chữ, họa tiết, văn phong.

Người dùng yêu cầu làm trong Figma hoặc Canva thì dùng công cụ đó, nhưng vẫn lấy màu, chữ, logo (`assets/logo/*.svg`) từ đây.

## Năm quy tắc quyết định "trông có ra IWS không"

1. **Trắng làm chủ.** Tỉ lệ tham chiếu: trắng và xám sương 62%, xanh đêm 18%, mận 12%, đỏ vang 8%.
2. **Đỏ vang dẫn hành động.** Mỗi khu vực chỉ một nút đỏ vang. Trên nền tối dùng nút hồng phấn hoặc viền trắng.
3. **Một họa tiết mỗi màn hình**, dựng từ chevron 30° trong `assets/motifs/`. Không tự chế dải chuyển màu; dải duy nhất được phép là dải thời gian lịch sử công ty.
4. **Playfair cho tiêu đề, Montserrat cho phần còn lại.** Playfair không dùng cho nút, nhãn. Giãn dòng tiêu đề từ 1,2 để dấu tiếng Việt không chạm nhau. Căn trái.
5. **Logo dùng nguyên file**, chừa khoảng trống, không kéo méo, không đổi màu, không đặt trên ảnh rối.

## Làm ảnh

1. Chốt nội dung và khổ. Thiếu thông tin thật (ngày, học phí, lương, số điện thoại, email) thì để `[chỗ trống]` và báo lại. Không bịa số liệu: thương hiệu này "chỉ hứa điều làm được".
2. Chép một mẫu từ `assets/templates/` vào thư mục làm việc của người dùng rồi sửa. Mẫu là điểm xuất phát, đổi bố cục thoải mái trong năm quy tắc trên.

| Mẫu | Khổ (px) |
|---|---|
| `post-vuong.html` | 1080×1080 |
| `story.html` | 1080×1920 |
| `banner.html` | 1200×628 |
| `anh-va-chu.html` | 1080×1350, ảnh thật + khối chữ |

3. Trong HTML, viết `{{SKILL}}` để trỏ tới CSS, logo, biểu tượng; `render.py` tự thay bằng đường dẫn thật. Ảnh của người dùng dùng đường dẫn tương đối từ file HTML.
4. Xuất và soát:

```bash
python3 <skill>/scripts/check.py thiet-ke.html
python3 <skill>/scripts/render.py thiet-ke.html -o thiet-ke.png --size 1080x1080
```

5. Mở PNG bằng công cụ Read và xem thật. Sửa rồi xuất lại cho tới khi đạt, sau đó mới giao. Giao cả PNG lẫn HTML để sửa về sau.

### Cỡ chữ trên ảnh mạng xã hội

Design system chỉ định cỡ chữ cho web. Với khung rộng 1080px (xem trên điện thoại bị thu còn khoảng một phần ba), skill này đề xuất thêm: tiêu đề 72–100px, dòng dẫn 36–44px, nội dung 28–34px, không nhỏ hơn 24px. Lề tối thiểu 72px. Story chừa trên 220px và dưới 260px cho giao diện ứng dụng.

## Tự soát trước khi giao

- Logo đúng biến thể với nền, đủ khoảng trống, đủ cỡ, không bị che.
- Dấu tiếng Việt không chạm dòng trên, không có chữ rơi lẻ một mình ở cuối đoạn, không tràn mép.
- Chữ đạt tương phản; chữ trên ảnh nằm ở vùng trống.
- Một họa tiết, một điểm nhấn hành động.
- Không còn ảnh minh họa mượn hay số liệu bịa; chỗ trống còn lại đã nói với người dùng.
- Ảnh có người: đã hỏi về sự đồng ý đăng.
