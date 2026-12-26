# psi-marketing-skills

Bộ skill giúp Claude Code và các AI agent khác thiết kế đúng thương hiệu: post mạng xã hội, story, banner, ấn phẩm in, giao diện web, sửa chữ trên ảnh.

| Skill | Thương hiệu | Nhận diện |
|---|---|---|
| [`psi-design`](skills/psi-design/SKILL.md) | PSI Group | Đỏ trầm, vàng, than · Montserrat |
| [`gs-design`](skills/gs-design/SKILL.md) | GS Professional | Xanh đêm, hổ phách, ngọc · STIX Two + Montserrat |
| [`iws-design`](skills/iws-design/SKILL.md) | IWS Group | Xanh đêm, tím mận, đỏ vang · Playfair Display + Montserrat |

Mỗi skill có logo SVG, biểu tượng, họa tiết, token và component CSS, bốn mẫu ảnh, script xuất PNG/PDF và script soát thương hiệu.

## Cài đặt

Chọn **một** trong ba cách, tránh cài trùng.

### Cách 1: plugin Claude Code

Gõ trong Claude Code:

```
/plugin marketplace add tellestran/psi-marketing-skills
/plugin install psi-marketing-skills@psi-marketing-skills
```

### Cách 2: skills CLI (Claude Code, Codex, Cursor...)

Cần Node.js.

```bash
npx skills add tellestran/psi-marketing-skills
```

Chỉ lấy một skill:

```bash
npx skills add tellestran/psi-marketing-skills --skill psi-design
```

### Cách 3: chép tay

```bash
git clone https://github.com/tellestran/psi-marketing-skills.git
```

```bash
mkdir -p ~/.claude/skills && cp -R psi-marketing-skills/skills/* ~/.claude/skills/
```

Cài xong, mở phiên mới để skill được nạp.

## Dùng thử

Nói bình thường, nhớ nhắc tên thương hiệu:

- "Làm post vuông cho PSI về chương trình du học nghề"
- "Thiết kế banner GS Professional giới thiệu dịch vụ tư vấn"
- "Kiểm tra landing page này đã đúng thương hiệu IWS chưa"

## Yêu cầu

- Python 3 và Chrome, Chromium hoặc Edge để xuất ảnh. `render.py` chạy trên macOS và Linux; trên Windows hãy dùng WSL.
- `iws-design` tải Playfair Display từ Google Fonts nên cần mạng khi xuất ảnh. Hai skill còn lại nhúng sẵn font.

## Bản quyền

- Tên, logo và bộ nhận diện thuộc về PSI Group, GS Professional và IWS Group. Việc công khai repo này không cấp quyền dùng thương hiệu của họ.
- Montserrat và STIX Two Text dùng giấy phép SIL Open Font License 1.1, kèm trong `assets/fonts/OFL.txt` của từng skill.
