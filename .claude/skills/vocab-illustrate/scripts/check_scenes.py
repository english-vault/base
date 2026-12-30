#!/usr/bin/env python3
"""Soát tự động các cảnh trong scenes/, tìm bốn lỗi mắt thường hay bỏ sót khi xem lưới nhỏ:
  - che mặt: tay, đồ vật, mũi tên... vẽ sau đè lên mắt hoặc miệng của một người;
  - lơ lửng: người vẽ không chân (behind, legs="none") mà mép dưới thân không có bàn, xe... che;
  - chữ bị vật vẽ sau đè lên, hoặc bị mép khung cắt;
  - chữ lộ đáp án: chữ trên ảnh trùng một phần với từ đang học (so với tên file ảnh), vd. biển "CHAIR" cho chairperson.

  check_scenes.py <tmp>                    soát mọi cảnh (khoảng 2 phút)
  check_scenes.py <tmp> retrieve argue     chỉ soát vài cảnh (tên như render_scenes.py)

In danh sách và ghép ảnh cắt cận cảnh vào <tmp>/check.png. Đây là chỗ NGHI NGỜ, không chắc là lỗi (kính râm, ăn uống,
dấu gạch bỏ... cũng bị nêu): xem ảnh cắt rồi quyết định.
"""
import os
import re
import sys
from multiprocessing import Pool

import render_scenes as rs
import props
import toon
from paint import S, rgb
from PIL import Image, ImageChops, ImageDraw, ImageFont

FACE, FLOAT, TEXT = .08, .55, .05  # tỉ lệ điểm ảnh từ đó thì nghi ngờ
LABEL = "/System/Library/Fonts/Supplemental/Arial.ttf"  # font có dấu tiếng Việt, để ghi chú dưới ảnh cắt
REC = []


def box(c, pts):
    p = c.P(pts)
    xs, ys = [q[0] for q in p], [q[1] for q in p]
    b = (max(0, int(min(xs))), max(0, int(min(ys))), min(c.im.width, int(max(xs))), min(c.im.height, int(max(ys))))
    return b if b[2] - b[0] > 8 and b[3] - b[1] > 8 else None


def changed(c, b, snap, mask=None, lim=24):
    """tỉ lệ điểm ảnh trong khung b đã đổi so với lúc chụp snap"""
    d = ImageChops.difference(snap, c.im.crop(b)).convert("L").point(lambda v: 255 if v > lim else 0)
    if mask:
        d = ImageChops.multiply(d, mask)
    return sum(d.histogram()[128:]) / max(1, sum(mask.histogram()[128:]) if mask else d.width * d.height)


def note(c, kind, b, mask=None, label=""):
    if b:
        REC.append((c, kind, b, c.im.crop(b).copy(), mask, label))


_head, _figure = toon.head, toon.figure


def head(c, x, y, u, *a, **k):
    r = _head(c, x, y, u, *a, **k)
    cx = x + k.get("look", a[4] if len(a) > 4 else .6) * 2.3 * u
    b = box(c, [(cx - 4.9 * u, y - 1.9 * u), (cx + 4.9 * u, y - 1.9 * u), (cx + 4.9 * u, y + 7 * u), (cx - 4.9 * u, y + 7 * u)])
    if b:
        m = Image.new("L", (b[2] - b[0], b[3] - b[1]), 0)
        ImageDraw.Draw(m).ellipse((0, 0) + m.size, fill=255)
        note(c, "che mặt", b, m)
    return r


def figure(c, x, y, h, *a, **k):
    r = _figure(c, x, y, h, *a, **k)
    if k.get("legs") == "none":
        u, hy = h / 100, r["hy"]
        if hy + 5 * u < 598:
            note(c, "lơ lửng", box(c, [(x - 7 * u, hy - u), (x + 7 * u, hy - u), (x + 7 * u, hy + 5 * u), (x - 7 * u, hy + 5 * u)]))
    return r


def text(self, xy, s, size, face="round", color=None, anchor="mm", angle=0):
    if not str(s).strip():
        return
    m, p = Image.new("L", (self.w, self.h), 0), (xy[0] * S, xy[1] * S)
    ImageDraw.Draw(m).text(p, s, font=ImageFont.truetype(toon.FONT, int(size * S)), fill=255, anchor=anchor)
    if angle:
        m = m.rotate(angle, center=p, resample=Image.BICUBIC)
    self.im.paste(rgb(color or self.ink), None, m)
    b = m.getbbox()
    if b:
        note(self, "chữ", b, m.crop(b).point(lambda v: 255 if v > 128 else 0), str(s))


toon.head = props.head = head
toon.figure = props.figure = figure
toon.Toon.text = text


def leak(label, path):
    """chữ trên ảnh có khúc nào trùng với từ trong tên file ảnh không"""
    word = [w for w in path.split("vocabulary-")[-1][:-5].lower().split("-") if len(w) > 2]
    for a in re.findall("[a-z]{3,}", label.lower()):
        if any(a in b or len(b) > 3 and b in a or a[:4] == b[:4] and len(a) > 3 for b in word if b not in ("the", "and", "for", "with", "out", "off")):
            return True
    return False


def go(path):
    REC.clear()
    c = toon.Toon("flat")
    rs.load()[0][path](c)
    out = []
    for i, (q, kind, b, snap, mask, label) in enumerate(REC):
        if q is not c or kind == "chữ" and any(z[5] == label and z[2][0] < b[2] and b[0] < z[2][2] and z[2][1] < b[3] and b[1] < z[2][3] for z in REC[i + 1:]):
            continue  # hình trong hình, hoặc chữ được viết lại đúng chỗ đó (lịch tô màu ô)
        r = changed(c, b, snap, mask, 16 if kind == "lơ lửng" else 24)
        r = 1 - r if kind == "lơ lửng" else r
        why = None
        if kind == "chữ":
            if b[0] <= 2 or b[1] <= 2 or b[2] >= c.w - 2 or b[3] >= c.h - 2:
                why = "chữ bị khung cắt: " + label
            elif r > TEXT and not (label == "$" and b[3] - b[1] < 45 * S):  # đồng xu chồng lên nhau là bình thường
                why = "chữ bị đè %d%%: %s" % (r * 100, label)
            elif leak(label, path):
                why = "chữ lộ từ: " + label
        elif r > (FACE if kind == "che mặt" else FLOAT):
            why = "%s %d%%" % (kind, r * 100)
        if why:
            x, y = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
            w = max(60 * S, (b[2] - b[0]) * .8, (b[3] - b[1]) * 1.4)
            out.append((why, c.im.crop([int(v) for v in (x - w, y - w * .75, x + w, y + w * .75)]).resize((260, 195))))
    return path, out


def main(argv):
    if not argv or argv[0].startswith("-"):
        sys.exit(__doc__)
    tmp, SC = argv[0], rs.load()[0]
    os.makedirs(tmp, exist_ok=True)
    todo = [p for p in sorted(SC) if not argv[1:] or any(p.endswith("/vocabulary-%s.webp" % a) or ("/" in a and a in p) for a in argv[1:])]
    with Pool() as pool:
        res = [(p, why, im) for p, out in pool.imap(go, todo, 4) for why, im in out]
    n = 7
    sheet = Image.new("RGB", (n * 266, max(1, -(-len(res) // n)) * 226), "white")
    d = ImageDraw.Draw(sheet)
    f = ImageFont.truetype(LABEL if os.path.exists(LABEL) else toon.FONT, 12)
    for i, (p, why, im) in enumerate(res):
        x, y = i % n * 266, i // n * 226
        sheet.paste(im, (x, y))
        d.text((x + 2, y + 196), p.split("vocabulary-")[-1][:-5][:36], fill="black", font=f)
        d.text((x + 2, y + 210), why[:40], fill="#b00020", font=f)
        print(why, "|", p)
    sheet.save(os.path.join(tmp, "check.png"))
    print(len(todo), "cảnh,", len(res), "chỗ nghi ngờ, xem", os.path.join(tmp, "check.png"))


if __name__ == "__main__":
    main(sys.argv[1:])
