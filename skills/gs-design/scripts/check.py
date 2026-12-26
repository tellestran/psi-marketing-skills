#!/usr/bin/env python3
"""Soát nhanh một file HTML/CSS/SVG: màu ngoài bảng, font lạ, chữ quá nhỏ, lời lẽ cấm."""
import re, sys
from pathlib import Path

CSS = (Path(__file__).resolve().parent.parent / "assets/css/tokens.css").read_text("utf-8")
PALETTE = {c.lower() for c in re.findall(r"#[0-9a-fA-F]{6}", CSS)} | {"#000000"}

def norm(c):
    c = c.lower()
    return "#" + "".join(x * 2 for x in c[1:]) if len(c) == 4 else c[:7]

bad = 0
for f in sys.argv[1:]:
    for n, line in enumerate(Path(f).read_text("utf-8").splitlines(), 1):
        line = re.sub(r"data:[^\"')]+", "", line)
        out = []
        for c in re.findall(r"(?<![&\w])#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b", line):
            if norm(c) not in PALETTE:
                out.append(f"màu ngoài bảng {c}")
        for s in re.findall(r"font(?:-size)?\s*:[^;}\"]*?(?<![\d.])(\d+(?:\.\d+)?)px", line):
            if float(s) < 14:
                out.append(f"chữ {s}px nhỏ hơn 14px")
        for fam in re.findall(r"font-family\s*:\s*([^;}]+)", line):
            if not re.search(r"STIX Two|Montserrat|var\(--gs-font|inherit", fam):
                out.append(f"font lạ: {fam.strip()}")
        for p in [r"cam kết[^.<]{0,30}100\s?%", r"đơn vị số (một|1)", r"uy tín hàng đầu", r"\bG\.S\b", r"\bGs\b", r"€\s?\d", r"\dEUR\b"]:
            if re.search(p, line, 0 if p == r"\bGs\b" else re.I):
                out.append(f"văn phong: khớp '{p}'")
        for m in out:
            bad += 1
            print(f"{f}:{n}: {m}")
print(f"{bad} cảnh báo" if bad else "Không có cảnh báo (chỉ soát máy, vẫn cần xem ảnh)")
sys.exit(1 if bad else 0)
