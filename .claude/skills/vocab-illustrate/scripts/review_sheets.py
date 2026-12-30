"""Ghép ảnh của các thẻ từ vựng thành bảng có chú thích (từ, loại từ, nghĩa, câu ví dụ) để soát "ảnh có nói đúng từ không".
Usage: python3 review_sheets.py <thư mục ra> <note.md | thư mục> [...] [--only từ1,từ2]
Ra S01.png, S02.png... (20 ảnh một bảng). Một ảnh dùng cho nhiều thẻ chỉ hiện một lần.
"""
import os
import re
import sys
from urllib.parse import unquote

from PIL import Image, ImageDraw, ImageFont

COLS, ROWS, CW = 5, 4, 376
FONTS = ("/System/Library/Fonts/Supplemental/Arial%s.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf")


def font(size, bold=False):
    for path, b in ((FONTS[0], " Bold"), (FONTS[1], "-Bold")):
        try:
            return ImageFont.truetype(path % (b if bold else ""), size)
        except OSError:
            pass
    return ImageFont.load_default()


def plain(s):
    return re.sub(r"<rt>.*?</rt>|<[^>]+>|[*`=]", "", s).strip()


def cards(note):
    """Các thẻ có ảnh trong một note: (đường dẫn ảnh, từ, loại từ, nghĩa, ví dụ)."""
    text = open(note, encoding="utf-8").read()
    for block in re.split(r"(?m)^(?=> \[!vocab\])", text)[1:]:
        lines = []
        for ln in block.split("\n"):
            if not ln.startswith(">"):
                break
            lines.append(ln)
        body = "\n".join(lines)
        img = re.search(r"!\[[^\]]*\]\(([^)]+)\)", body)
        if not img:
            continue
        pos = re.search(r"(?m)^> \(([^)]*)\)", body)
        mean = re.search(r"(?m)^> ==(.*?)==", body)
        ex = re.search(r"\[!example\]\s*(.*)", body)
        yield (os.path.normpath(os.path.join(os.path.dirname(note), unquote(img[1]))), plain(lines[0].split("]", 1)[1]),
               pos[1] if pos else "", plain(mean[1]) if mean else "", plain(ex[1]) if ex else "")


def wrap(d, text, f, width, limit):
    out, cur = [], ""
    for w in text.split():
        if d.textlength((cur + " " + w).strip(), font=f) <= width:
            cur = (cur + " " + w).strip()
        else:
            out.append(cur)
            cur = w
    out.append(cur)
    return out[:limit]


def main():
    args, only = sys.argv[1:], None
    if "--only" in args:
        i = args.index("--only")
        only = {w.strip().lower() for w in args[i + 1].split(",")}
        del args[i:i + 2]
    if len(args) < 2:
        sys.exit(__doc__)
    out, notes = args[0], []
    for p in args[1:]:
        notes += [p] if os.path.isfile(p) else sorted(os.path.join(r, f) for r, _, fs in os.walk(p) for f in fs if f.endswith(".md"))
    rows = {}
    for n in notes:
        for img, word, *rest in cards(n):
            if only and word.lower() not in only:
                continue
            if not os.path.exists(img):
                print("thiếu ảnh:", n, word, img)
                continue
            rows.setdefault(img, [word, *rest])
    os.makedirs(out, exist_ok=True)
    f1, f2, f3 = font(17, True), font(14), font(13)
    ih, per, items = int(CW * .75), COLS * ROWS, list(rows.items())
    ch = ih + 88
    for s in range(0, len(items), per):
        part = items[s:s + per]
        im = Image.new("RGB", (COLS * CW, -(-len(part) // COLS) * ch), "white")
        d = ImageDraw.Draw(im)
        for j, (img, (word, pos, mean, ex)) in enumerate(part):
            x, y = j % COLS * CW, j // COLS * ch
            a = Image.open(img).convert("RGB")
            a.thumbnail((CW - 8, ih - 4))
            im.paste(a, (x + (CW - a.width) // 2, y + (ih - a.height) // 2))
            yy = y + ih + 1
            for text, f, n, col, step in ((f"[{s + j + 1}] {word} ({pos})", f1, 1, "#b00020", 20), ("= " + mean, f2, 2, "#10206a", 16),
                                          (f"“{ex}”" if ex else "", f3, 2, "#333333", 15)):
                for ln in wrap(d, text, f, CW - 10, n):
                    d.text((x + 5, yy), ln, font=f, fill=col)
                    yy += step
            d.rectangle((x, y, x + CW - 1, y + ch - 1), outline="#bbbbbb")
        im.save(os.path.join(out, f"S{s // per + 1:02d}.png"))
    print(len(items), "ảnh,", -(-len(items) // per), "bảng trong", out)


if __name__ == "__main__":
    main()
