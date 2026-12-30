"""Minh họa vector phẳng hiện đại (chỉ dùng Pillow). Theme:
  - "flat": mảng màu trơn, không viền, nền trắng, vài nét chi tiết đậm màu, bóng elip dưới chân
  - "pop" : như flat nhưng màu tươi, có mảng tối cắt gọn, má hồng tròn
  - "story": thực và có hồn nhất: ánh sáng, bóng đổ, mắt mũi môi đầy đủ, nếp vải, bối cảnh thật mờ phía sau (story.py)
  - "soft": viền xám mảnh, đổ bóng mềm, màu dịu, nền xám nhạt bo góc (kiểu từ điển tranh)

    from toon import *
    c = Toon("flat"); backdrop(c)
    f = figure(c, 300, 540, 420, top="#5b8fd6", arms=((8, 22, "fist"), (24, -10, "open")), face="happy")
    c.finish("<assets>/vocabulary-<slug>.webp", preview_dir="<tmp>")

Toạ độ khung 800x600. Toon kế thừa Canvas nên đồ vật trong parts.py (gear, arrow, plant, tree, clock...) dùng được luôn.
"""
import math, os
from PIL import Image, ImageChops, ImageDraw, ImageFilter
from paint import Canvas, S, W, H, catmull, darker, ellipse_pts, lighter, mix, rect_pts, rgb
from parts import ik
import story

THEMES = {
    "flat": {"paper": "#ffffff", "ink": (45, 42, 58), "outline": 0, "tone": 0, "bg": "#eaf1fb"},
    "pop": {"paper": "#ffffff", "ink": (66, 30, 26), "outline": 0, "tone": 0.13, "bg": "#fdf0d9"},
    "story": {"paper": "#f3eadb", "ink": (52, 36, 48), "outline": 0, "tone": 0.3, "bg": "#efe2cc"},
    "soft": {"paper": "#f5f5f3", "ink": (88, 82, 86), "outline": 1.5, "tone": 0.3, "bg": "#e9eeee"},
}
FONT = "/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf"
SKIN = ["#f6c7a8", "#e9ad84", "#c07f55", "#8a4f30"]
HAIR = {"brown": "#5a3024", "black": "#26222e", "blond": "#e0b050", "grey": "#a9a9b4", "red": "#b8522c"}


def tint(c, t=0.2):
    return mix(c, (20, 16, 50), t)


class Toon(Canvas):
    def __init__(self, theme="flat"):
        super().__init__("gouache", paper=THEMES[theme]["paper"])
        self.style, self.theme, self.t = "toon", theme, THEMES[theme]
        self.ink = self.t["ink"]
        self.setting, self.tf = "room", None  # bối cảnh (theme story); phép biến đổi tạm: (tâm x, tâm y, độ) hoặc hàm(pts)

    def T(self, pts):
        return pts if not self.tf else self.tf(pts) if callable(self.tf) else rot(pts, *self.tf)

    def P(self, pts):
        return [(x * S, y * S) for x, y in self.T(pts)]

    # ---- mảng màu: `m` = mask tự dựng (hợp nhiều hình) thay cho pts
    def shape(self, pts, color, smooth=True, shade=0.45, hi=0.25, light=None, depth=None, grad=None, grad_angle=90,
              outline=True, ow=1.6, texture=1.0, m=None, hatch_angle=-35):
        full = m if m is not None else self.mask(pts, smooth)
        bb = full.getbbox()
        if not bb:
            return full
        size = min(bb[2] - bb[0], bb[3] - bb[1]) / S
        box = self._box(full, (36 if self.theme == "story" else 12) * S)
        k = full.crop(box)
        base = rgb(color)
        if self.theme == "story":
            story.shape(self, k, box, base, size, shade, outline, depth, grad, grad_angle, texture)
            return full
        lw = self.t["outline"]
        if lw and outline:
            edge = k.filter(ImageFilter.GaussianBlur(lw * S * 0.7)).point(lambda v: min(255, max(0, v - 24) * 8))
            self._paste(self.ink, edge, box)
        if grad:
            self.im.paste(self._gradient(k.size, base, grad, grad_angle), box, k)
        else:
            self._paste(base, k, box)
        if self.t["tone"] and shade > 0 and size > 16:
            lx, ly = light or self.light
            d = min(depth or size * 0.2, 26) * S
            dark = ImageChops.subtract(k, self._shift(k, lx * d, ly * d * 0.5))
            if self.theme == "soft":
                dark = dark.filter(ImageFilter.GaussianBlur(d * 0.5))
            self._paste(tint(base, 0.45 if self.theme == "soft" else self.t["tone"]),
                        self._scale(ImageChops.multiply(dark, k), self.t["tone"] if self.theme == "soft" else 1), box)
        return full

    def shadow(self, *a, **k):
        """Theme phẳng không có bóng đổ; dùng ground() cho bóng dưới chân."""

    def glow(self, cx, cy, r, color, strength=0.5):
        self.shape(ellipse_pts(cx, cy, r, r), mix(self.paper, color, strength), shade=0, outline=False)

    def text(self, xy, s, size, face="round", color=None, anchor="mm", angle=0):
        from PIL import ImageFont
        layer = Image.new("L", (self.w, self.h), 0)
        p = (xy[0] * S, xy[1] * S)
        ImageDraw.Draw(layer).text(p, s, font=ImageFont.truetype(FONT, int(size * S)), fill=255, anchor=anchor)
        if angle:
            layer = layer.rotate(angle, center=p, resample=Image.BICUBIC)
        self.im.paste(rgb(color or self.ink), None, layer)

    def line(self, pts, color=None, w=2.2, smooth=True, wobble=0, taper=False):
        super().line(pts, color or self.ink, w, smooth, 0, taper)

    def stroke(self, pts, color=None, w=2.2, closed=False, smooth=False, **_):
        """Nét đều, sạch (không run tay như tranh khắc)."""
        pts = catmull(pts, closed=closed) if smooth and len(pts) > 2 else list(pts)
        if closed:
            pts = pts + [pts[0]]
        p, r = self.P(pts), w * S / 2
        dr = ImageDraw.Draw(self.im)
        dr.line(p, fill=rgb(color or self.ink), width=max(1, round(w * S)), joint="curve")
        for x, y in (p[0], p[-1]):
            dr.ellipse([x - r, y - r, x + r, y + r], fill=rgb(color or self.ink))

    def poly(self, pts, color, **k):
        """Hình góc cạnh."""
        return self.shape(pts, color, smooth=False, **k)

    def rrect(self, x0, y0, x1, y1, color, r=10, angle=0, **k):
        """Chữ nhật bo góc, xoay quanh tâm theo `angle` độ."""
        r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
        pts = []
        for cx, cy, a in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
            pts += ellipse_pts(cx, cy, r, r, 8, a, a + 90)
        return self.shape(rot(pts, (x0 + x1) / 2, (y0 + y1) / 2, angle), color, smooth=False, **k)

    def oval(self, x, y, rx, ry, color, angle=0, **k):
        return self.shape(ellipse_pts(x, y, rx, ry, 48, rot=angle), color, smooth=False, **k)

    def tube_mask(self, pts, w0, w1):
        """Mask ống tròn đầu chạy theo đường gấp khúc (góc bo mềm), nửa bề rộng w0 -> w1."""
        pts = self.T(pts)
        path = [pts[0]]
        for a, b, d in zip(pts, pts[1:], pts[2:]):
            u1, u2 = (a[0] - b[0], a[1] - b[1]), (d[0] - b[0], d[1] - b[1])
            k = (u1[0] * u2[0] + u1[1] * u2[1]) / max(1e-6, math.hypot(*u1) * math.hypot(*u2))
            k = max(0.08, 0.35 * (1 - k) / 2 * 1.4) if k > -0.4 else 0.35  # gập nhọn thì bo ít để không hụt khuỷu
            p, q = lerp(b, a, k), lerp(b, d, k)
            path += [lerp(lerp(p, b, t / 8), lerp(b, q, t / 8), t / 8) for t in range(9)]
        path.append(pts[-1])
        m = Image.new("L", (self.w, self.h), 0)
        dr = ImageDraw.Draw(m)
        L = [0]
        for a, b in zip(path, path[1:]):
            L.append(L[-1] + math.dist(a, b))
        n = max(2, int(L[-1]))
        i = 0
        for k in range(n + 1):
            s = L[-1] * k / n
            while i < len(L) - 2 and L[i + 1] < s:
                i += 1
            x, y = lerp(path[i], path[i + 1], (s - L[i]) / max(1e-6, L[i + 1] - L[i]))
            r = w0 + (w1 - w0) * k / n
            dr.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255)
        return m

    def tube(self, pts, w0, w1, color, **k):
        return self.shape(None, color, m=self.tube_mask(pts, w0, w1), **k)

    def finish(self, path, preview_dir=None, **_):
        im = self.im
        if self.theme == "soft":  # nền xám nhạt bo góc trên giấy trắng
            m = Image.new("L", im.size, 0)
            ImageDraw.Draw(m).rounded_rectangle([12 * S, 12 * S, self.w - 12 * S, self.h - 12 * S], 60 * S, fill=255)
            im = Image.composite(im, Image.new("RGB", im.size, "white"), m)
        im = im.resize((W, H), Image.LANCZOS)
        if self.theme == "story":
            im = story.finish(self, im)
        im.save(path, "WEBP", quality=90)
        if preview_dir:
            os.makedirs(preview_dir, exist_ok=True)
            im.save(os.path.join(preview_dir, os.path.basename(path).rsplit(".", 1)[0] + ".png"))
        return im


# ---------------------------------------------------------------- hình học, nền
def lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def rot(pts, cx, cy, deg):
    a = math.radians(deg)
    ca, sa = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * ca - (y - cy) * sa, cy + (x - cx) * sa + (y - cy) * ca) for x, y in pts]


def union(*masks):
    out = masks[0]
    for m in masks[1:]:
        out = ImageChops.lighter(out, m)
    return out


def backdrop(c, color=None, cx=400, cy=300, rx=350, ry=250):
    """Mảng nền mềm nhạt phía sau cảnh."""
    if c.theme == "story":
        story.setting(c, c.setting)
        return
    k = (1.0, 0.93, 1.02, 0.9, 1.0, 0.95, 1.03, 0.92)
    c.shape([(cx + rx * k[i] * math.cos(i * math.pi / 4 + 0.3), cy + ry * k[i] * math.sin(i * math.pi / 4 + 0.3))
             for i in range(8)], color or c.t["bg"], shade=0, outline=False)


def ground(c, x, y, rx, color="#c9cbdc"):
    if c.theme == "story":
        story.ground(c, x, y, rx)
        return
    c.oval(x, y, rx, max(5, rx * 0.055), color, shade=0, outline=False)


def marks(c, x, y, deg, r0=20, r1=46, n=3, spread=26, color="#e8322e", w=4):
    """Nét nhấn toả ra từ (x, y) theo hướng `deg` (0 = phải, -90 = lên)."""
    for i in range(n):
        a = math.radians(deg + (i - (n - 1) / 2) * spread)
        c.tube([(x + r0 * math.cos(a), y + r0 * math.sin(a)), (x + r1 * math.cos(a), y + r1 * math.sin(a))], w * 0.7, w,
               color, shade=0, outline=False)


def speed(c, x, y, n=3, L=70, gap=26, color="#9fb2cf", w=3):
    """Vệt tốc độ nằm ngang, đầu phải tại x."""
    for i in range(n):
        o = (i % 2) * 24
        c.tube([(x - L - o, y + i * gap), (x - o, y + i * gap)], w, w, color, shade=0, outline=False)


def badge(c, x, y, r, color="#fdeccb", ring="#f0a04b"):
    """Vòng tròn chú thích (vẽ biểu tượng vào giữa)."""
    c.oval(x, y, r, r, color, shade=0, outline=False)
    c.stroke(ellipse_pts(x, y, r * 0.86, r * 0.86), ring, w=2.4, closed=True, wobble=0, taper=False)


def tick(c, x, y, s=14, color="#35a56a", w=None):
    c.tube([(x - s * 0.6, y), (x - s * 0.12, y + s * 0.48)], w or s * 0.16, w or s * 0.16, color, shade=0, outline=False)
    c.tube([(x - s * 0.12, y + s * 0.48), (x + s * 0.7, y - s * 0.55)], w or s * 0.16, w or s * 0.16, color, shade=0,
           outline=False)


def xmark(c, x, y, s=14, color="#e2453f"):
    for k in (1, -1):
        c.tube([(x - s * 0.55, y - k * s * 0.55), (x + s * 0.55, y + k * s * 0.55)], s * 0.16, s * 0.16, color, shade=0,
               outline=False)


def leader(c, pts, color="#e2453f", w=6, head=20, dashed=False):
    """Mũi tên phẳng, cong mềm."""
    p = catmull(pts, closed=False) if len(pts) > 2 else [lerp(pts[0], pts[1], i / 24) for i in range(25)]
    a = math.atan2(p[-1][1] - p[-4][1], p[-1][0] - p[-4][0])
    if dashed:
        acc, on, seg = 0, True, [p[0]]
        for q, r in zip(p, p[1:]):
            acc += math.dist(q, r)
            seg.append(r)
            if acc > (16 if on else 14):
                if on:
                    c.tube(seg, w / 2, w / 2, color, shade=0, outline=False)
                acc, on, seg = 0, not on, [r]
        tail = [q for q in p if math.dist(q, p[-1]) < head * .9]
        c.tube(tail if len(tail) > 1 else p[-2:], w / 2, w / 2, color, shade=0, outline=False)
    else:
        c.stroke(p, color, w=w, wobble=0, taper=False)
    x, y = p[-1]
    c.poly([(x + head * 0.8 * math.cos(a), y + head * 0.8 * math.sin(a))] +
           [(x + head * 0.7 * math.cos(a + s * 2.0), y + head * 0.7 * math.sin(a + s * 2.0)) for s in (1, -1)], color,
           shade=0, outline=False)


# ---------------------------------------------------------------- người
def hand(c, x, y, u, deg, kind="fist", skin=SKIN[0], side=1):
    """Bàn tay tại cổ tay (x, y), hướng `deg`. kind: fist | open | point | grip | thumb. side: phía ngón cái."""
    a = math.radians(deg)
    P = lambda f, s: (x + (f * math.cos(a) - s * side * math.sin(a)) * u, y + (f * math.sin(a) + s * side * math.cos(a)) * u)
    ms = [c.tube_mask([P(0.2, 0), P(2.6, 0)], 1.9 * u, 2.5 * u)]
    if kind == "open":
        for s, L in ((-1.75, 6.7), (-0.6, 7.6), (0.6, 7.4), (1.75, 6.3)):
            ms.append(c.tube_mask([P(3, s * 0.95), P(L, s * 1.35)], 0.72 * u, 0.6 * u))
        ms.append(c.tube_mask([P(1.6, -1.6), P(3.8, -4.2)], 0.9 * u, 0.7 * u))
    elif kind == "point":
        ms.append(c.tube_mask([P(3.2, -1.4), P(8.2, -1.6)], 0.85 * u, 0.7 * u))
        ms.append(c.tube_mask([P(1.4, -1.6), P(3.4, -3.6)], 0.9 * u, 0.7 * u))
    elif kind == "thumb":  # ngón cái luôn chỉ lên
        ms.append(c.tube_mask([P(2.4, 0), (P(2.4, 0)[0], P(2.4, 0)[1] - 5.6 * u)], 1.15 * u, 0.95 * u))
    else:
        ms.append(c.tube_mask([P(1.4, -1.4), P(3.6, -2.2)], 1.0 * u, 0.9 * u))
    c.shape(None, skin, m=union(*ms), shade=0, ow=1.2, texture=0)
    if kind in ("fist", "grip", "thumb"):
        for s in (-0.7, 0.5, 1.6):
            c.line([P(3.0, s), P(4.7, s)], tint(skin, 0.35), w=max(1, 0.32 * u), smooth=False)
    return P(3.4, 0)


def head(c, x, y, u, skin=SKIN[0], hair="brown", style="short", face="smile", look=0.6, beard=False, glasses=False):
    """Đầu tâm (x, y), u = 1% chiều cao người. look: -1..1 quay mặt trái/phải (tạo cảm giác 3/4)."""
    hc = HAIR.get(hair, hair)
    P = lambda dx, dy: (x + dx * u, y + dy * u)
    d = 1 if look >= 0 else -1
    k = look * 2.3
    # khuôn mặt + tai phía sau
    ear = [P(-d * 6.7, 1)]
    c.oval(*ear[0], 1.7 * u, 2.3 * u, skin, shade=0, ow=1.2, texture=0)
    c.line([P(-d * 7.1, 0.2), P(-d * 6.3, 0.8), P(-d * 6.7, 2)], tint(skin, 0.3), w=0.35 * u)
    real = c.theme == "story"
    c.shape([P(-6.6, -2), P(-5.2, -7.2), P(0, -8.8), P(5.2, -7.2), P(6.6, -2), P(6.0 if real else 6.2, 3), P((3.3 if real else 3.8) + k * 0.2, 7.2),
             P(k * 0.5, 8.9 if real else 8.6), P((-3.3 if real else -3.8) + k * 0.2, 7.2), P(-6.0 if real else -6.2, 3)], skin, depth=2.6 * u if real else 2.2 * u,
            ow=1.4, texture=0)
    if beard:
        c.shape([P(-6.3, 1.6), P(-5, 3.2), P(k - 2.8, 3.0), P(k, 2.7), P(k + 2.8, 3.0), P(5, 3.2), P(6.3, 1.6),
                 P(4.6, 7.6), P(k * 0.5, 9.8), P(-4.6, 7.6)], hc, shade=0, ow=1.1)
    if c.theme == "pop" and face not in ("neutral", "angry"):
        for s in (-1, 1):
            c.oval(*P(k + s * 3.7, 2.9), 1.5 * u, 1.35 * u, mix(skin, "#ee5a50", 0.6), shade=0, outline=False)
    # tóc
    if style in ("short", "side"):
        hm = c.shape([P(-7.2, 1), P(-7.6, -4), P(-5.6, -9), P(0, -11), P(5.4, -9.8), P(7.4, -5), P(7.1, -0.5 if d < 0 else -2),
                 P(5.6 + k * 0.3, -4.4), P(1 + k, -5.4), P(-3 + k * 0.6, -4.6), P(-5.4, -3.4)], hc, depth=1.6 * u, ow=1.3)
    elif style == "curly":
        c.shape(None, hc, m=union(*[c.tube_mask([P(a, b), P(a + .1, b)], r * u, r * u) for a, b, r in
                                    ((-6, -4, 2.3), (-5, -7.4, 2.6), (-2, -9.2, 2.8), (1.6, -9.4, 2.8), (4.8, -7.6, 2.6),
                                     (6.1, -4.4, 2.2), (0, -7, 3.2), (-6.4, -1.4, 1.5))]), shade=0, ow=1.3)
    elif style in ("long", "bob", "bun"):
        if style == "bun":
            c.oval(*P(-d * 2.4, -11.4), 3.9 * u, 3.6 * u, hc, ow=1.3)
        px = -d * 1.6
        hm = c.shape([P(px, -10.8), P(4.6, -10), P(7.8, -5.4), P(7.6, 2.2), P(6.4, 1.6), P(5.6, -2.8), P(px + 3, -6.8),
                 P(px, -8.2), P(px - 2, -5.6), P(-5.6, -2.6), P(-6.6, 1.8), P(-7.7, 2.2), P(-7.8, -5.4), P(-4.6, -10)],
                hc, depth=1.4 * u, ow=1.3)
    elif style == "bald":
        c.shape([P(-d * 7.4, 1), P(-d * 7.5, -4), P(-d * 5.6, -5), P(-d * 5.6, 0)], hc, shade=0, ow=1.1)
    if real:
        if style in ("short", "side", "long", "bob", "bun"):
            story.hair_strands(c, hm, x, y, u, hc, d)
        elif style == "curly":  # lọn xoăn
            for a, b in ((-5.4, -5), (-3.4, -8.2), (-.6, -9.4), (2.4, -9), (5, -6.8), (0, -6.6), (3, -6.2), (-3, -5.8)):
                c.stroke([P(a - .9, b), P(a, b - .9), P(a + .9, b), P(a + .2, b + .6)], mix(hc, (255, 226, 190), 0.3), w=0.24 * u, smooth=True)
        story.face(c, x, y, u, skin, hc, face, look)
        if glasses:
            for s in (-1, 1):
                q = ellipse_pts(x + look * 2 * u + s * 2.65 * u, y + 0.15 * u, 2.15 * u, 1.9 * u)
                c.shape(None, "#ffffff", m=c._scale(c.mask(q, False), 0.14), shade=0, outline=False)
                c.stroke(q, "#3a2a2a", w=0.34 * u, closed=True)
            c.line([P(k * .87 - .5, -.2), P(k * .87 + .5, -.2)], "#3a2a2a", w=0.34 * u, smooth=False)
            c.line([P(k * .87 - d * 4.8, 0), P(-d * 6.3, -.4)], "#3a2a2a", w=0.34 * u, smooth=False)
        return P(0, -10)
    # nét mặt
    ink, w = c.ink, 0.5 * u
    ex, ey = 2.75 * u, y + 0.2 * u
    cx = x + k * u
    for s in (-1, 1):
        e = cx + s * ex
        if face in ("happy", "laugh", "yum") or (face == "wink" and s == d):
            c.line([(e - 1.1 * u, ey + 0.4 * u), (e, ey - 0.7 * u), (e + 1.1 * u, ey + 0.4 * u)], ink, w=w)
        elif face == "sleep":
            c.line([(e - 1.2 * u, ey - 0.1 * u), (e, ey + 0.8 * u), (e + 1.2 * u, ey - 0.1 * u)], ink, w=w)
        elif face == "love":
            c.shape([(e + a * u, ey + b * u) for a, b in ((0, 1.7), (-1.7, 0), (-1.5, -1.2), (-.7, -1.4), (0, -.7), (.7, -1.4), (1.5, -1.2), (1.7, 0))],
                    "#e8574d", shade=0, outline=False)
        elif face == "pain":
            c.line([(e + s * 1.1 * u, ey - 0.9 * u), (e - s * 0.7 * u, ey), (e + s * 1.1 * u, ey + 0.7 * u)], ink, w=w,
                   smooth=False)
        else:
            c.oval(e, ey, 0.68 * u, (1.15 if face == "surprised" else 0.92) * u, ink, shade=0, outline=False)
            if face == "tired":  # mí sụp, quầng mắt
                c.rrect(e - 1.3 * u, ey - 1.4 * u, e + 1.3 * u, ey - 0.15 * u, tint(skin, 0.1), r=1, shade=0, outline=False)
                c.line([(e - 1.2 * u, ey - 0.1 * u), (e + 1.2 * u, ey - 0.1 * u)], ink, w=w * .8, smooth=False)
                c.line([(e - 1 * u, ey + 1.7 * u), (e, ey + 2.1 * u), (e + 1 * u, ey + 1.7 * u)], tint(skin, 0.3), w=w * .8)
            if face == "cry":
                c.shape([(e, ey + 1.3 * u), (e + 1 * u, ey + 3.6 * u), (e, ey + 4.7 * u), (e - 1 * u, ey + 3.6 * u)], "#6db7e8", shade=0, outline=False)
        a, b = {"worried": (-.4, -1.5), "sad": (-.2, -1.4), "pain": (-.7, .3), "angry": (-1.2, 0.4),
                "surprised": (-1.6, -1.6), "cry": (-.1, -1.5), "shout": (-1.2, .4), "tired": (.1, -.7),
                "confused": (-1.7, -1.5) if s == d else (-.1, .3)}.get(face, (-.4, -.6))
        yb = y - 2.4 * u
        c.line([(e + s * 1.4 * u, yb + a * u), (e, yb + min(a, b) * u - (0 if a != b else .5 * u) * 1),
                (e - s * 1.2 * u, yb + b * u)], tint(hc, 0.1), w=0.62 * u)
        if glasses:
            c.stroke(ellipse_pts(e, ey, 2.1 * u, 2 * u), ink, w=0.36 * u, closed=True, wobble=0, taper=False)
    if face == "cool":  # kính râm
        for s in (-1, 1):
            c.rrect(cx + s * ex - 2.3 * u, ey - 1.5 * u, cx + s * ex + 2.3 * u, ey + 1.7 * u, "#26222e", r=1.2 * u, shade=0, outline=False)
        c.line([P(-6, -.9), P(6, -.9)], "#26222e", w=0.6 * u, smooth=False)
    if glasses:
        c.line([(cx - 0.7 * u, ey), (cx + 0.7 * u, ey)], ink, w=0.36 * u, smooth=False)
        c.line([(cx - d * (ex + 2.1 * u), ey), P(-d * 6.3, 0)], ink, w=0.36 * u, smooth=False)
    c.line([(cx + d * 0.2 * u, y + 0.9 * u), (cx + d * 1 * u, y + 2.5 * u), (cx, y + 2.8 * u)], tint(skin, 0.38), w=0.42 * u)
    my = y + 4.9 * u
    if face in ("smile", "think", "sleep", "wink", "cool"):
        a = 1 if face != "think" else 0.2
        c.line([(cx - 1.9 * u, my - 0.2 * u), (cx, my + a * u), (cx + 1.9 * u, my - 0.4 * u)], ink, w=w)
    elif face in ("happy", "laugh", "yum", "love"):
        c.poly(ellipse_pts(cx, my - 0.6 * u, 2.5 * u, 2.5 * u, 24, 0, 180), "#8e2f38", shade=0, ow=1)
        if face == "yum":
            c.rrect(cx - .2 * u, my + .3 * u, cx + 2 * u, my + 3 * u, "#f08fa0", r=1 * u, shade=0, outline=False)
        c.rrect(cx - 2.1 * u, my - 0.6 * u, cx + 2.1 * u, my + 0.25 * u, "#ffffff", r=0.4 * u, shade=0, outline=False)
    elif face in ("surprised", "shout"):
        k_ = 1.5 if face == "shout" else 1
        c.oval(cx, my + 0.5 * u, 1.1 * u * k_ * k_, 1.5 * u * k_, "#8e2f38", shade=0, ow=1)
    elif face == "confused":
        c.line([(cx - 2 * u, my + .5 * u), (cx - 1 * u, my - .2 * u), (cx, my + .7 * u), (cx + 1 * u, my), (cx + 2 * u, my + .6 * u)], ink, w=w)
    elif face in ("sad", "worried", "pain", "angry", "cry"):
        c.line([(cx - 1.8 * u, my + 1 * u), (cx, my - 0.1 * u), (cx + 1.8 * u, my + 1 * u)], ink, w=w)
    else:
        c.line([(cx - 1.6 * u, my + 0.2 * u), (cx + 1.6 * u, my + 0.2 * u)], ink, w=w, smooth=False)
    return P(0, -10)


def figure(c, x, y, h, skin=SKIN[0], hair="brown", style="short", face="smile", look=0.6, top="#5b8fd6",
           bottom="#3c4a86", shoes="#2f2c40", sleeves="long", arms=((4, 27, "fist"), (4, 27, "fist")), legs="stand",
           jacket=None, tie=None, coat=None, skirt=None, lean=0, beard=False, glasses=False, behind=(), badge_=None,
           after_torso=None, vest=None, headk=1.0):
    """Người. (x, y) = điểm giữa hai chân, h = chiều cao.
    arms = (tay trái ảnh, tay phải ảnh), mỗi tay (dx, dy, kiểu bàn tay[, hướng bàn tay[, phía khuỷu ±1]]) tính từ vai theo u = h/100,
      dx dương = ra ngoài thân; None = giấu tay. behind = (0, 1): tay vẽ sau thân.
    legs: stand | walk | run | sit (ngồi nhìn thẳng) | sitr/sitl (ngồi quay chân phải/trái) | kneel (quỳ một gối, hướng phải) |
      none (đứng/ngồi sau bàn). Ngồi/quỳ: y vẫn là mặt đất, mặt ghế cao 26u. headk = cỡ đầu (trẻ em 1.4).
    coat = áo blouse dài. vest = áo ghi lê/phản quang (tay áo theo top). lean = nghiêng người (u, dương = sang phải).
    after_torso(f): vẽ thêm đồ giữa thân và tay (vd. thùng ôm trước ngực).
    Trả về dict: head, u, hands (tâm lòng bàn tay trái, phải), top (đỉnh đầu)."""
    u = h / 100
    y0, y = y, y + {"sit": 19, "sitr": 19, "sitl": 19, "kneel": 21}.get(legs, 0) * u
    L = lambda t: x + lean * u * t  # xê dịch theo độ cao (0 = hông, 1 = đầu)
    sy, hy = y - 76 * u, y - 47 * u
    hx, hdy = L(1), y - 90.5 * u
    hc = HAIR.get(hair, hair)
    real = c.theme == "story"
    fem = real and style in ("long", "bob", "bun")
    bw = 0.9 if fem else 1.0  # vai hẹp hơn
    hu = u * 0.88 if real else u * headk  # tỉ lệ đầu/người gần thật hơn
    hdy -= 7 * (headk - 1) * u
    if real:
        hdy = y - 88.6 * u
        # tay buông: thả lỏng tự nhiên thay vì chống khuỷu ra ngoài
        arms = tuple((3.2 + 1.6 * i, 28.3 - i, "fist", 84 if i else 96) if a and a[2] == "fist" and a[1] >= 19 else a for i, a in enumerate(arms))
    keep = c.tf
    f = {"u": u, "head": (hx, hdy), "hands": [None, None], "grip": [None, None], "top": (hx, hdy - 10 * hu), "hu": hu, "x": x, "sy": sy, "hy": hy, "look": look}
    if coat and c.theme == "flat" and min(rgb(coat)) > 240:
        coat = "#dde6f3"  # áo trắng cần tách khỏi nền trắng
    sleeve = coat or jacket or top

    def arm(i):
        spec = arms[i]
        if spec is None:
            return
        s = -1 if i == 0 else 1
        dx, dy, kind = spec[:3]
        sh = (L(0.75) + s * 8.6 * bw * u, sy + 3.2 * u)
        wr = (sh[0] + s * dx * u, sh[1] + dy * u)
        reach = math.dist(sh, wr)
        if reach > 29.5 * u:
            wr = lerp(sh, wr, 29.5 * u / reach)
        el = ik(sh, wr, 15.5 * u, 14.5 * u, spec[4] if len(spec) > 4 else s)
        if dx < 4 and -22 < dy < 4:  # tay đưa lên mặt/ngực: khuỷu chúc xuống
            el = max((ik(sh, wr, 15.5 * u, 14.5 * u, k) for k in (-1, 1)), key=lambda e: e[1] + 0.5 * s * e[0])
        deg = spec[3] if len(spec) > 3 else math.degrees(math.atan2(wr[1] - el[1], wr[0] - el[0]))
        side = 1 if math.cos(math.radians(deg)) >= 0 else -1
        f["hands"][i] = hand(c, *wr, u, deg, kind, skin, side)
        f["grip"][i] = (*wr, u, deg, kind, skin, side)
        if sleeves == "long":
            # tay gập trước ngực: sẫm hơn chút để thấy được trên nền áo cùng màu
            c.tube([sh, el, wr], 4.2 * u, 2.8 * u, tint(sleeve, 0.12) if i in face_first or i in on_body else sleeve, depth=2 * u, ow=1.4)
        else:
            c.tube([sh, el, wr], 3.4 * u, 2.2 * u, skin, depth=1.4 * u, ow=1.4, texture=0)
            c.tube([sh, lerp(sh, el, 0.62)], 4.3 * u, 4.5 * u, sleeve, depth=2 * u, ow=1.4)
        if real:  # nếp vải ở khuỷu và cổ tay áo
            am = c.tube_mask([sh, el, wr], 4.2 * u, 2.8 * u) if sleeves == "long" else c.tube_mask([sh, lerp(sh, el, 0.62)], 4.3 * u, 4.5 * u)
            q = el if sleeves == "long" else lerp(sh, el, 0.45)
            nx, ny = wr[0] - sh[0], wr[1] - sh[1]
            n = math.hypot(nx, ny) or 1
            nx, ny = nx / n * u, ny / n * u
            story.clipped(c, am, [[(q[0] - ny * 4 + nx * o, q[1] + nx * 4 + ny * o), (q[0] + nx * (o + .8), q[1] + ny * (o + .8)),
                                   (q[0] + ny * 2.5 + nx * (o + 2), q[1] - nx * 2.5 + ny * (o + 2))] for o in (-1.4, 1.6)], tint(sleeve, 0.5), 0.9 * u, 0.34, 0.6 * u)
            if sleeves == "long":
                b = lerp(wr, el, 0.13)
                gx, gy = wr[0] - el[0], wr[1] - el[1]
                g = math.hypot(gx, gy) or 1
                c.stroke([(b[0] - gy / g * 2.8 * u, b[1] + gx / g * 2.8 * u), (b[0] + gy / g * 2.8 * u, b[1] - gx / g * 2.8 * u)], tint(sleeve, 0.35), w=0.4 * u)
        # nếp nách để tay tách khỏi thân khi cùng màu
        if not real and i not in behind and el[1] - sh[1] > 9 * u:
            n = lerp(sh, el, 0.75)
            c.line([(sh[0] - s * 3.6 * u, sh[1] + 3.5 * u), (n[0] - s * 4.0 * u, n[1])], tint(sleeve, 0.3), w=0.5 * u)

    face_first = [i for i in (0, 1) if i not in behind and arms[i] and arms[i][1] < 0 and arms[i][0] < 4]
    on_body = [] if real else [i for i in (0, 1) if i not in behind and arms[i] and arms[i][0] < 0 <= arms[i][1]]
    if style in ("long", "bob"):
        dr, v = 27 if style == "long" and headk == 1 else 9, u * headk
        hm = c.shape([(hx - 7.6 * v, hdy - 5 * v), (hx, hdy - 10.5 * v), (hx + 7.6 * v, hdy - 5 * v), (hx + 9 * v, hdy + 6 * v),
                 (hx + 9.2 * v, hdy + dr * v * 0.7), (hx + 5 * v, hdy + dr * v), (hx - 5 * v, hdy + dr * v),
                 (hx - 9.2 * v, hdy + dr * v * 0.7), (hx - 9 * v, hdy + 6 * v)], tint(hc, 0.12), depth=2 * u, ow=1.3)
        if real:
            story.hair_strands(c, hm, hx, hdy, u, hc, 1 if look >= 0 else -1, True)
    for i in behind:
        arm(i)
    # chân
    if legs != "none":
        feet = {"stand": (((-4.6, -24), (-5, -4)), ((5.6, -25), (7.4, -4)) if real else ((4.6, -24), (5, -4))),
                "walk": (((-5, -25), (-13, -5)), ((8, -26), (11, -4))),
                "run": (((-6, -25), (-24, -20)), ((13, -33), (14, -7))),
                "sit": (((-7.5, -41), (-7, -23)), ((7.5, -41), (7, -23))),
                "sitr": (((13, -45), (13, -23)), ((18, -45), (19, -23))),
                "sitl": (((-18, -45), (-19, -23)), ((-13, -45), (-13, -23))),
                "kneel": (((-3, -28), (-19, -25)), ((13, -46), (14, -25)))}[legs]
        for (kn, ft), s in zip(feet, (-1, 1)):
            hip = (x + s * 3.9 * u, hy)
            K, F = (x + kn[0] * u, y + kn[1] * u), (x + ft[0] * u, y + ft[1] * u)
            toe = -1 if legs == "sitl" else 1 if legs not in ("stand", "sit") else s
            back = legs == "run" and s < 0
            c.shape(rot([(F[0] - toe * 2.4 * u, F[1] + 0.2 * u), (F[0] + toe * 2 * u, F[1] - 0.6 * u),
                         (F[0] + toe * 6.4 * u, F[1] + 2.2 * u), (F[0] + toe * 6.4 * u, F[1] + 4 * u),
                         (F[0] - toe * 2.8 * u, F[1] + 4 * u)], *F, 60 if back else 0), shoes, shade=0, ow=1.2)
            if skirt:
                c.tube([hip, K, F], 3 * u, 1.9 * u, skin, shade=0, ow=1.3, texture=0)
            else:
                c.tube([hip, K, F], 5 * u, 3.1 * u, tint(bottom, 0.12) if s < 0 and legs != "stand" else bottom, depth=1.6 * u,
                       ow=1.4)
        if legs == "stand" and not skirt:
            c.line([(x, hy + 6 * u), (x, y - (38 if real else 26) * u)], tint(bottom, 0.35), w=0.5 * u, smooth=False)
        if real and not skirt:  # nếp quần ở đũng, gối, gấu
            pm = union(*[c.tube_mask([(x + s * 3.9 * u, hy), (x + k_[0] * u, y + k_[1] * u), (x + f_[0] * u, y + f_[1] * u)], 5 * u, 3.1 * u)
                         for (k_, f_), s in zip(feet, (-1, 1))])
            fl = []
            for (k_, f_), s in zip(feet, (-1, 1)):
                X, Y = x + k_[0] * u, y + k_[1] * u
                fl += [[(X - 4 * u, Y - (1 - o) * u), (X, Y + o * u), (X + 3 * u, Y + (o - 1.4) * u)] for o in (-1, 1.8)]
                fl.append([(x + s * .6 * u, hy + 5 * u), (x + s * 3.5 * u, hy + 7 * u), (x + s * 7.5 * u, hy + 6.4 * u)])
                X, Y = x + f_[0] * u, y + f_[1] * u
                fl.append([(X - 3 * u, Y - 2.6 * u), (X, Y - 1.4 * u), (X + 3 * u, Y - 2.8 * u)])
            story.clipped(c, pm, fl, tint(bottom, 0.6), 0.9 * u, 0.36, 0.6 * u)
    # cổ, thân
    c.tube([(L(0.9), hdy + 5 * u), (L(0.8), sy + 1 * u)], 2.9 * u, 3.1 * u, tint(skin, 0.13), shade=0, ow=1.2, texture=0)
    if skirt:
        yk = 36 if legs == "sit" else 26
        c.shape([(x - 7.6 * u, hy - 8 * u), (x + 7.6 * u, hy - 8 * u), (x + 11 * u, y - yk * u), (x, y - (yk - 1) * u),
                 (x - 11 * u, y - yk * u)], skirt, ow=1.4)
    A = lambda dx, yy, t: (L(t) + dx * bw * u, yy)
    wa = 1.5 if fem else 0  # eo
    body = lambda e=0, b=0: [A(-3.6, sy - 1.8 * u, .8), A(-9, sy + 0.2 * u, .75), A(-11.4 - e, sy + 4.5 * u, .7),
                             A(-9.4 - e + wa, sy + 16 * u, .4), A(-9 - e, hy + (b - 2) * u, 0), A(-8.4 - e, hy + (2.2 + b) * u, 0), A(-4, hy + (3 + b) * u, 0),
                             A(4, hy + (3 + b) * u, 0), A(8.4 + e, hy + (2.2 + b) * u, 0), A(9 + e, hy + (b - 2) * u, 0), A(9.4 + e - wa, sy + 16 * u, .4),
                             A(11.4 + e, sy + 4.5 * u, .7), A(9, sy + 0.2 * u, .75), A(3.6, sy - 1.8 * u, .8)]
    c.shape(body(), top, depth=2.4 * u, ow=1.4)
    c.poly([A(-3, sy - 2 * u, .8), A(3, sy - 2 * u, .8), A(0, sy + 3.4 * u, .75)] if (jacket or coat or vest) else
           ellipse_pts(L(.8), sy - 1.6 * u, 3.3 * u, 2.6 * u, 24, 0, 180), tint(skin, 0.05), shade=0, ow=1, texture=0)
    if real:  # nếp áo quanh eo và ngực, gấu áo
        bm = c.mask(body())
        story.clipped(c, bm, [[A(-10, sy + 9 * u, .6), A(-6, sy + 12.5 * u, .5), A(-2, sy + 13 * u, .4)], [A(10, sy + 10 * u, .6), A(6.5, sy + 14 * u, .5), A(3, sy + 15 * u, .4)],
                              [A(-9, sy + 21 * u, .2), A(-4, sy + 24 * u, .1), A(1, sy + 23 * u, .1)], [A(9, sy + 20 * u, .2), A(5, sy + 23.5 * u, .1), A(1, sy + 25 * u, .1)],
                              [A(-9, hy - 1.5 * u, 0), A(0, hy - .6 * u, 0), A(9, hy - 1.5 * u, 0)]], tint(top, 0.55), 0.9 * u, 0.32, 0.6 * u)
        c.poly([A(-3.1, sy - 4 * u, .8), A(3.1, sy - 4 * u, .8), A(3.1, sy - 1.2 * u, .8), A(-3.1, sy - 1.2 * u, .8)], tint(skin, 0.09), shade=0, outline=False)
        if not (jacket or coat):
            c.stroke(ellipse_pts(L(.8), sy - 1.6 * u, 3.7 * u, 3.0 * u, 24, 0, 180), tint(top, 0.22), w=0.7 * u)
    if tie:
        c.poly([A(-1.3, sy + 1.2 * u, .75), A(1.3, sy + 1.2 * u, .75), A(1.9, sy + 15 * u, .4), A(0, sy + 18 * u, .35),
                A(-1.9, sy + 15 * u, .4)], tie, shade=0, ow=1)
    if jacket or coat or vest:
        col, e, b = coat or jacket or vest, 0.5, 17 if coat else 3
        full = c.mask(body(e, b))
        gap = c.mask([A(-3.4, sy - 4 * u, .8), A(3.4, sy - 4 * u, .8), A(0.7, sy + 17 * u, .4), A(0.9, hy + 25 * u, 0),
                      A(-0.9, hy + 25 * u, 0), A(-0.7, sy + 17 * u, .4)], False)
        c.shape(None, col, m=ImageChops.subtract(full, gap), depth=2.2 * u, ow=1.4)
        for s in (-1, 1):
            c.poly([A(s * 3.2, sy - 2.6 * u, .8), A(s * 6, sy + 5 * u, .7), A(s * 4, sy + 6.4 * u, .65), A(s * 0.8, sy + 16 * u, .4)],
                   tint(col, 0.13), shade=0, ow=1)
            if coat:
                c.line([A(s * 3.6, hy - 1 * u, 0), A(s * 7.4, hy - 1 * u, 0)], tint(col, 0.3), w=0.5 * u, smooth=False)
    if badge_:
        c.rrect(L(.5) + 3.6 * u, sy + 9 * u, L(.5) + 7.2 * u, sy + 11.4 * u, badge_, r=2, shade=0, outline=False)
    if after_torso:
        after_torso(f)
    for i in (0, 1):
        if i not in behind and i not in face_first:
            arm(i)
    if real:  # nghiêng đầu nhẹ theo hướng nhìn/tâm trạng
        c.tf = (hx, hdy + 8 * u, (-4 if face in ("worried", "sad", "think") else 3.5) * (1 if look >= 0 else -1))
    head(c, hx, hdy, hu, skin, hair, style, face, look, beard, glasses)
    c.tf = keep
    for i in face_first:  # tay chạm mặt/đầu nằm trước mặt
        arm(i)
    return f


# ---------------------------------------------------------------- đồ vật
def table(c, x0, y, x1, color="#d99a5b", foot=575):
    for lx in (x0 + 26, x1 - 26):
        c.poly(rect_pts(lx - 8, y + 8, lx + 8, foot), tint(color, 0.22), shade=0)
    c.rrect(x0, y, x1, y + 18, color, r=8, shade=0)


def sheet(c, x, y, w, h, angle=0, lines=5, color="#ffffff", ink="#b9c1d6", head_=None):
    """Tờ giấy tâm (x, y)."""
    c.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, color, r=6, angle=angle, shade=0)
    if color == "#ffffff" and not c.t["outline"]:
        c.stroke(rot([(x - w / 2 + 3, y - h / 2), (x + w / 2 - 3, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], x, y,
                     angle), "#c3cade", w=2, closed=True, wobble=0, taper=False)
    if head_:
        c.poly(rot(rect_pts(x - w * .36, y - h * .38, x + w * .1, y - h * .3), x, y, angle), head_, shade=0, outline=False)
    for i in range(lines):
        yy = y - h * (.18 if head_ else .32) + i * h * (.56 if head_ else .7) / max(1, lines - 1)
        c.line(rot([(x - w * .36, yy), (x + w * (.36 if i % 3 != 2 else .1), yy)], x, y, angle), ink, w=3, smooth=False)


def screen(c, x0, y0, x1, y1, frame="#39405f", color="#f4f7fd"):
    """Màn hình/khung hiển thị; vẽ biểu đồ lên trên."""
    c.rrect(x0, y0, x1, y1, frame, r=14, shade=0)
    c.rrect(x0 + 10, y0 + 10, x1 - 10, y1 - 10, color, r=8, shade=0, outline=False)


def bars(c, x0, by, vals, w=30, gap=14, colors=("#7aa7ea",)):
    for i, v in enumerate(vals):
        c.rrect(x0 + i * (w + gap), by - v, x0 + i * (w + gap) + w, by, colors[i % len(colors)], r=5, shade=0, outline=False)


def leaf(c, x, y, L, deg, color="#58b368", w=0.28):
    p = lambda f, s: rot([(x + f * L, y + s * L)], x, y, deg)[0]
    c.shape([p(0, 0), p(.25, -w * .8), p(.6, -w * .8), p(1, 0), p(.6, w * .8), p(.25, w * .8)], color, shade=0, ow=1.2)
    c.line([p(0, 0), p(.8, 0)], tint(color, 0.25), w=2, smooth=False)


def bush_tree(c, x, y, h, color="#58b368", trunk="#8a5a3c"):
    c.tube([(x, y), (x, y - h * .5)], h * .045, h * .035, trunk, shade=0)
    c.shape(None, color, m=union(*[c.tube_mask([(x + a * h, y - b * h), (x + a * h + 1, y - b * h)], r * h, r * h) for a, b, r in
                                   ((0, .8, .2), (-.15, .62, .17), (.15, .62, .17), (0, .58, .17))]), depth=h * .1)
    c.line([(x, y - h * .42), (x, y - h * .72)], tint(color, 0.3), w=2.4, smooth=False)
    c.line([(x, y - h * .55), (x + h * .08, y - h * .64)], tint(color, 0.3), w=2.4, smooth=False)


def car(c, x, y, w=300, color="#e2574c"):
    """Ô tô nhìn ngang, đầu xe bên phải; (x, y) = giữa gầm, mặt đất."""
    k = w / 300
    P = lambda a, b: (x + a * k, y + b * k)
    c.shape([P(-92, -62), P(-72, -112), P(-30, -124), P(28, -122), P(62, -104), P(94, -64)], color, depth=8)
    c.poly([P(-76, -68), P(-60, -104), P(-28, -112), P(-8, -112), P(-8, -68)], "#cfe6f5", shade=0)
    c.poly([P(4, -68), P(4, -112), P(26, -110), P(50, -98), P(74, -68)], "#cfe6f5", shade=0)
    c.rrect(*P(-146, -74), *P(148, -20), color, r=24 * k, depth=8)
    c.line([P(-2, -68), P(-2, -26)], tint(color, 0.3), w=2.4, smooth=False)
    c.line([P(10, -56), P(28, -56)], tint(color, 0.35), w=4, smooth=False)
    c.oval(*P(138, -54), 8 * k, 8 * k, "#ffe39a", shade=0)
    c.rrect(*P(-146, -60), *P(-136, -44), "#8e2f38", r=3, shade=0)
    for a in (-86, 88):
        c.oval(*P(a, -20), 28 * k, 28 * k, "#2f2c40", shade=0)
        c.oval(*P(a, -20), 13 * k, 13 * k, "#d8dce8", shade=0, outline=False)
