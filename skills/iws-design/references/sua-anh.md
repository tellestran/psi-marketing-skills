# Sửa nội dung hình ảnh

## Trước hết

- Xem ảnh bằng Read; lấy kích thước bằng `sips -g pixelWidth -g pixelHeight anh.jpg`.
- Không ghi đè file gốc. Xuất ra tên mới.
- Chỉ đổi điều được yêu cầu; giữ nguyên khổ ảnh trừ khi người dùng muốn đổi.

## Có nguồn hay chỉ có ảnh phẳng?

**Có nguồn** (HTML từ skill này, file Figma/Canva): sửa nguồn rồi xuất lại. Luôn hỏi hoặc tìm nguồn trước.

**Chỉ có PNG/JPG đã dính chữ:** không gõ đè lên chữ cũ rồi coi như xong. Theo thứ tự ưu tiên:
1. Dựng lại toàn bộ bố cục bằng HTML, dùng ảnh nền sạch nếu người dùng có.
2. Phủ một khối đặc đúng màu IWS lên vùng chữ cũ, đặt chữ mới lên khối.
3. Xóa chữ bằng công cụ AI (Canva, Figma) nếu người dùng muốn, rồi đặt chữ mới bằng HTML.

Nói rõ đã dùng cách nào và chỗ nào còn vết.

## Chèn chữ, logo, khung

Dùng `assets/templates/anh-va-chu.html`: ảnh ở `<img class="photo">`, chỉnh điểm lấy nét bằng `object-position`. Đặt khung xuất đúng kích thước ảnh gốc qua `--size RỘNGxCAO` và đổi `width`/`height` của `.canvas` cho khớp; cỡ chữ và lề co theo tỉ lệ rộng/1080.

Logo: chọn vùng phẳng; nếu cả ảnh đều rối thì đặt logo trên khối trắng hoặc xanh đêm đặc.

Khung lục giác: `<img class="hex" style="object-fit:cover">` (class có trong `components.css` kèm `.ph`), nền trong suốt khi xuất với `--transparent`.

## Cắt, đổi cỡ, đổi định dạng

Dùng `sips` hoặc Pillow. Đổi sang khổ khác tỉ lệ thì dàn lại bố cục, đừng kéo giãn ảnh.

## Sửa phần ảnh (tách nền, xóa vật, mở rộng nền)

Dùng công cụ tạo/sửa ảnh đang có (Canva, Figma). Logo và chữ luôn đặt sau bằng file thật: AI tạo ảnh vẽ sai logo và sai dấu tiếng Việt. Không tạo ảnh "người của IWS" giả rồi trình bày như thật, không sửa mặt hay dáng người thật.
