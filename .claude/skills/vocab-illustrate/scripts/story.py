"""Phần riêng của theme "story" (toon.py): ánh sáng, khuôn mặt có hồn, nếp vải, bối cảnh thật mờ phía sau.
Không gọi trực tiếp: Toon("story") tự dùng. Bối cảnh chọn bằng c.setting (xem SETTINGS)."""
import math, random
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter
from paint import S, W, H, catmull, ellipse_pts, mix, rect_pts, rgb

WARM, COOL = (255, 238, 205), (44, 34, 86)


def soft(m, r):
    """GaussianBlur nhanh (làm ở kích thước nhỏ rồi phóng lại)."""
    if r < 6:
        return m.filter(ImageFilter.GaussianBlur(r))
    k = max(1, int(r / 4))
    s = m.resize((max(1, m.width // k), max(1, m.height // k)), Image.BILINEAR)
    return s.filter(ImageFilter.GaussianBlur(r / k)).resize(m.size, Image.BICUBIC)


def shape(c, k, box, base, size, shade, outline, depth, grad, grad_angle, texture):
    """Vẽ một mảng màu có khối: bóng đổ, chuyển sáng, bóng thân ngả tím có hạt, viền sáng ấm."""
    lx, ly = c.light
    base = mix(base, (170, 150, 135), 0.05)
    if outline and size > 7:  # bóng đổ lên vật phía sau
        d = min(12, 2 + size * 0.06) * S
        full = Image.new("L", (k.width, k.height), 0)
        full.paste(k, (int(-lx * d), int(-ly * d)))
        c._paste(COOL, c._scale(ImageChops.subtract(soft(full, d * 0.7), k), 0.26), box)
    top, bot = grad and (base, rgb(grad)) or (mix(base, WARM, 0.14), mix(base, COOL, 0.05))
    if outline or grad:
        c.im.paste(c._gradient(k.size, top, bot, grad_angle), box, k)
    else:
        c._paste(base, k, box)
        return
    if size < 5:
        return
    d = min(depth or size * 0.26, 34) * S
    grain = c._fine.crop(box).point(lambda v: max(0, min(255, int(225 + (v - 128) * 0.7 * texture))))
    dark = ImageChops.multiply(soft(ImageChops.subtract(k, c._shift(k, lx * d, ly * d)), d * 0.6), k)
    lit = ImageChops.multiply(soft(ImageChops.subtract(k, c._shift(k, -lx * d * 0.45, -ly * d * 0.45)), d * 0.32), k)
    a = (0.62 if shade else 0.36) * min(1, (150 / size) ** 0.6)  # mảng lớn (giấy, tường) giữ sạch
    # da: bóng ngả đỏ nâu; vật khác: ngả tím
    f = (0.76, 0.54, 0.48) if not texture else (0.60, 0.54, 0.70)
    c._paste(tuple(int(b * q) for b, q in zip(rgb(base), f)), c._scale(ImageChops.multiply(dark, grain), a), box)
    c._paste(mix(base, WARM, 0.75), c._scale(lit, 0.5 if shade else 0.3), box)


def clipped(c, m, lines, color, w, alpha=0.5, blur=0.6):
    """Nét mềm (tóc, nếp vải) chỉ hiện bên trong mask m. lines = danh sách đường cong."""
    b = m.getbbox()
    if not b:
        return
    layer = Image.new("L", (c.w, c.h), 0)
    dr = ImageDraw.Draw(layer)
    for ln in lines:
        dr.line(c.P(catmull(ln, closed=False) if len(ln) > 2 else ln), fill=255, width=max(1, int(w * S)), joint="curve")
    lay = layer.crop(b).filter(ImageFilter.GaussianBlur(blur * S))
    c._paste(color, c._scale(ImageChops.multiply(lay, m.crop(b)), alpha), b)


def spot(c, x, y, rx, ry, color, a, blur=0.4):
    (px, py), = c.P([(x, y)])
    c._soft_ellipse(px / S, py / S, rx, ry, color, a, blur)


# ---------------------------------------------------------------- khuôn mặt
def face(c, x, y, u, skin, hc, kind, look):
    """Mắt có lòng trắng/tròng/đốm sáng, mí, mũi có bóng, môi có màu."""
    d = 1 if look >= 0 else -1
    k = look * 2.0
    cx, ey = x + k * u, y + 0.1 * u
    sk = rgb(skin)
    dk = lambda t: mix(mix(sk, (120, 40, 40), 0.35), (50, 20, 40), t)
    dark = sum(sk) < 420
    lash = (38, 26, 30)
    brow = mix(hc, (40, 26, 24), 0.35)
    for s in (-1, 1):  # má hồng, hốc mắt
        spot(c, cx + s * 3.6 * u, y + 2.7 * u, 1.9 * u, 1.3 * u, (226, 84, 72), 0.16 if dark else 0.26, 0.5)
        spot(c, cx + s * 2.7 * u, ey - 0.5 * u, 1.7 * u, 1.1 * u, dk(0.2), 0.20, 0.5)
    shut = kind in ("pain", "laugh")
    op = {"surprised": 1.3, "happy": 0.86, "worried": 1.08, "sad": 0.85, "think": 0.9, "angry": 0.8}.get(kind, 1.0)
    for s in (-1, 1):
        far = s == d  # mắt phía xa hẹp hơn
        ew = (1.45 if far else 1.62) * u
        e = cx + s * 2.65 * u
        if shut:
            up = 0.7 if kind == "laugh" else -0.5
            c.stroke([(e - ew, ey + 0.35 * up * u), (e - ew * .4, ey - 0.35 * up * u), (e + ew * .4, ey - 0.35 * up * u), (e + ew, ey + 0.35 * up * u)],
                     lash, w=0.5 * u, smooth=True)
        else:
            eye = [(e - ew, ey + 0.15 * u), (e - ew * .45, ey - 0.95 * op * u), (e + ew * .45, ey - 0.95 * op * u), (e + ew, ey + 0.1 * u),
                   (e + ew * .4, ey + 0.72 * op * u), (e - ew * .4, ey + 0.72 * op * u)]
            m = c.mask(eye)
            c.shape(None, "#fbf8f4", m=m, shade=0, outline=False)
            ix = e + (look * 0.42) * u
            iris = (92, 58, 34) if sum(rgb(hc)) < 380 else (70, 112, 128)
            for r, col, dy in ((0.98, mix(iris, (20, 12, 12), 0.45), 0), (0.8, iris, 0.08), (0.44, (18, 12, 14), 0)):
                c.shape(None, col, m=ImageChops.multiply(m, c.mask(ellipse_pts(ix, ey - 0.1 * u + dy * u, r * u, r * u, 24), False)), shade=0,
                        outline=False)
            clipped(c, m, [[(e - ew, ey - 0.5 * op * u), (e, ey - 1.0 * op * u), (e + ew, ey - 0.5 * op * u)]], (60, 40, 60), 0.7 * u, 0.45, 0.3 * u)
            c.oval(ix + 0.34 * u, ey - 0.45 * u, 0.26 * u, 0.26 * u, "#ffffff", shade=0, outline=False)
            c.stroke([(e - ew * 1.04, ey + 0.1 * u), (e - ew * .45, ey - 0.98 * op * u), (e + ew * .45, ey - 0.98 * op * u), (e + ew * 1.04, ey + 0.05 * u)],
                     lash, w=0.42 * u, smooth=True)
            c.stroke([(e - ew * .8, ey - 0.95 * op * u), (e, ey - 1.55 * op * u), (e + ew * .8, ey - 0.95 * op * u)], dk(0.25), w=0.18 * u, smooth=True)
            if kind in ("happy", "smile"):
                c.stroke([(e - ew * .7, ey + 0.95 * u), (e, ey + 1.12 * u), (e + ew * .7, ey + 0.9 * u)], dk(0.1), w=0.2 * u, smooth=True)
        a, b = {"worried": (.1, -1.1), "sad": (.2, -1.0), "pain": (-.5, .5), "angry": (-.9, 0.5), "surprised": (-1.2, -1.1),
                "think": (-.9 if s == d else 0, -.4)}.get(kind, (.1, -.2))
        yb = y - 2.55 * u
        c.tube([(e - s * 1.5 * u, yb + b * u), (e + s * .5 * u, yb + min(a, b) * u - .5 * u), (e + s * 1.9 * u, yb + (a + .15) * u)], 0.42 * u, 0.18 * u,
               brow, shade=0, outline=False)
    if kind == "pain":
        c.stroke([(cx - .4 * u, y - 2.4 * u), (cx - .3 * u, y - 1.4 * u)], dk(0.2), w=0.25 * u)
    # mũi: bóng cạnh, cánh mũi, đốm sáng
    nx = cx + d * 0.55 * u
    spot(c, nx - d * 0.75 * u, y + 1.7 * u, 0.55 * u, 1.3 * u, dk(0.15), 0.32, 0.5)
    c.stroke([(nx - d * .75 * u, y + 2.55 * u), (nx - d * .1 * u, y + 3.05 * u), (nx + d * .75 * u, y + 2.6 * u)], dk(0.35), w=0.3 * u, smooth=True)
    spot(c, nx + d * .1 * u, y + 2.0 * u, 0.35 * u, 0.5 * u, (255, 246, 232), 0.45, 0.5)
    # miệng
    my, mx = y + 5.0 * u, cx + d * 0.1 * u
    lip = mix(sk, (176, 44, 56), 0.5)
    if kind in ("happy", "laugh"):
        q = [(mx - 2.4 * u, my - 0.75 * u), (mx, my - 0.25 * u), (mx + 2.4 * u, my - 0.75 * u), (mx + 1.4 * u, my + 1.0 * u), (mx, my + 1.45 * u),
             (mx - 1.4 * u, my + 1.0 * u)]
        m = c.mask(q)
        c.shape(None, "#6d1f2b", m=m, shade=0, outline=False)
        c.shape(None, "#fffdf8", m=ImageChops.multiply(m, c.mask(rect_pts(mx - 3 * u, my - 1 * u, mx + 3 * u, my + 0.42 * u), False)), shade=0, outline=False)
        c.shape(None, "#d4636c", m=ImageChops.multiply(m, c.mask(ellipse_pts(mx, my + 1.6 * u, 1.3 * u, 0.7 * u), False)), shade=0, outline=False)
        c.stroke(q[:3], lip, w=0.36 * u, smooth=True)
        c.stroke([q[2], q[3], q[4], q[5], q[0]], lip, w=0.42 * u, smooth=True)
    elif kind == "surprised":
        c.oval(mx, my + 0.4 * u, 1.15 * u, 1.4 * u, lip, shade=0, outline=False)
        c.oval(mx, my + 0.4 * u, 0.75 * u, 1.0 * u, "#5d1a26", shade=0, outline=False)
    else:
        bend = {"smile": 0.75, "think": 0.15, "neutral": 0.05}.get(kind, -0.7)
        ends = my - bend * 0.55 * u
        c.shape([(mx - 1.9 * u, ends), (mx - .5 * u, my - .45 * u), (mx, my - .28 * u), (mx + .5 * u, my - .45 * u), (mx + 1.9 * u, ends),
                 (mx, my + (.5 + bend * .75) * u + .35 * u)], lip, shade=0, outline=False)
        c.stroke([(mx - 2.15 * u, ends - bend * .1 * u), (mx, my + bend * .5 * u), (mx + 2.15 * u, ends - bend * .1 * u)], mix(lip, (60, 14, 26), 0.6), w=0.3 * u,
                 smooth=True)
        spot(c, mx, my + 1.9 * u, 1.1 * u, .35 * u, dk(0.2), 0.25, 0.5)


def hair_strands(c, m, x, y, u, hc, d, long_=False):
    """Sợi tóc toả từ ngôi + dải bóng sáng."""
    px, py = x - d * 1.6 * u, y - 9.6 * u
    L, D = [], []
    for i in range(-9, 10):
        ex = x + i * 1.05 * u
        end = (ex * 1.0, y + (26 if long_ else 3) * u)
        mid = ((px + ex) / 2 + i * .35 * u, y - (8.6 - abs(i) * .35) * u)
        (L if i % 2 else D).append([(px + i * .12 * u, py), mid, (ex, y - (3.5 - abs(i) * .1) * u), end])
    clipped(c, m, D, mix(hc, (20, 10, 26), 0.6), 0.42 * u, 0.55, 0.14 * u)
    clipped(c, m, L, mix(hc, (255, 226, 180), 0.45), 0.3 * u, 0.5, 0.14 * u)
    clipped(c, m, [[(x + 1.5 * u, y - 8.4 * u), (x + 4.4 * u, y - 7.4 * u), (x + 6.3 * u, y - 4.6 * u)]], mix(hc, WARM, 0.7), 1.3 * u, 0.4, 0.6 * u)


# ---------------------------------------------------------------- bối cảnh
SETTINGS = ("room", "kitchen", "office", "clinic", "street", "park", "warehouse", "snow", "studio")


def _g(c, x0, y0, x1, y1, a, b, angle=90):
    box = tuple(int(v * S) for v in (max(0, x0), max(0, y0), min(W, x1), min(H, y1)))
    c.im.paste(c._gradient((box[2] - box[0], box[3] - box[1]), rgb(a), rgb(b), angle), box)


def _r(c, x0, y0, x1, y1, col, r=4):
    ImageDraw.Draw(c.im).rounded_rectangle([v * S for v in (x0, y0, x1, y1)], r * S, fill=rgb(col))


def _blobtree(c, x, y, h, col):
    dr = ImageDraw.Draw(c.im)
    dr.rectangle([(x - h * .035) * S, (y - h * .5) * S, (x + h * .035) * S, y * S], fill=mix(col, (70, 48, 40), .8))
    rnd = random.Random(int(x))
    for i in range(16):
        a, r = rnd.uniform(0, 6.28), h * rnd.uniform(.08, .15)
        px, py = x + math.cos(a) * h * .19 * rnd.random() ** .5 * 1.3, y - h * .68 + math.sin(a) * h * .2
        dr.ellipse([(px - r) * S, (py - r) * S, (px + r) * S, (py + r) * S], fill=mix(col, WARM if px > x and py < y - h * .68 else COOL, rnd.uniform(.05, .28)))


def _window(c, x0, y0, x1, y1, view="#cfe6f2"):
    _r(c, x0 - 8, y0 - 8, x1 + 8, y1 + 8, "#f6efe3")
    _g(c, x0, y0, x1, y1, "#a9d3ec", "#fdf1d6")
    _blobtree(c, x0 + (x1 - x0) * .3, y1 + 16, (y1 - y0) * .75, "#86b38a")
    _r(c, x0 - 8, y1, x1 + 8, y1 + 26, "#ece2d2")
    m = (x0 + x1) / 2
    _r(c, m - 4, y0, m + 4, y1, "#f6efe3", 0)
    _r(c, x0, (y0 + y1) / 2 - 3, x1, (y0 + y1) / 2 + 3, "#f6efe3", 0)


def _floor(c, y, a, b, boards=True):
    _g(c, 0, y, W, H, a, b)
    if boards:
        dr = ImageDraw.Draw(c.im)
        for i in range(-14, 15):
            dr.line([(400 + i * 48) * S, y * S, (400 + i * 104) * S, H * S], fill=mix(a, COOL, .22), width=int(1.6 * S))


def _beams(c, pts, a=0.20):
    m = Image.new("L", (c.w, c.h), 0)
    ImageDraw.Draw(m).polygon([(x * S, y * S) for x, y in pts], fill=255)
    c._paste((255, 240, 200), c._scale(soft(m, 14 * S), a), None)


def setting(c, kind="room"):
    """Vẽ bối cảnh rồi làm mờ nhẹ (chiều sâu trường ảnh) và phủ sương sáng để vật chính nổi lên."""
    fy, blur, haze, hz = 470, 3.2, 0.24, (250, 244, 232)
    dr = ImageDraw.Draw(c.im)
    if kind in ("room", "kitchen"):
        _g(c, 0, 0, W, fy, "#efe0c8", "#e3cdae")
        _window(c, 560, 60, 740, 280)
        if kind == "room":
            _r(c, 60, 90, 180, 190, "#8d6b52"), _r(c, 70, 100, 170, 180, "#e9d9bd"), _r(c, 70, 146, 170, 180, "#9db58e", 0)
            _r(c, 300, 250, 500, fy, "#a87b55")
            for j in range(3):
                _r(c, 310, 260 + j * 70, 490, 322 + j * 70, "#6f4d37", 2)
                for i in range(12):
                    _r(c, 316 + i * 14, 274 + j * 70 - (i * 7 % 9), 327 + i * 14, 322 + j * 70, ("#b9654f", "#d8b26a", "#64849a", "#8a9a72", "#e4d8c2")[(i * 3 + j) % 5], 1)
        else:
            _r(c, 0, 60, 480, 180, "#cdd8cf")
            for i in range(4):
                _r(c, 8 + i * 118, 68, 118 + i * 118, 172, "#dde6dc")
            for j in range(4):
                for i in range(16):
                    _r(c, i * 52 + (j % 2) * 26 - 26, 196 + j * 26, i * 52 + (j % 2) * 26 + 23, 219 + j * 26, "#f4ede0", 2)
            _r(c, 0, 316, W, 336, "#b98a5e"), _r(c, 0, 336, W, fy, "#8fa79f")
        _floor(c, fy, "#c0935f", "#9c6e45")
        _r(c, 0, fy - 14, W, fy, "#f3e9d8", 0)
        _beams(c, [(560, 480), (740, 480), (560, 640), (300, 640)], .34)
    elif kind in ("office", "clinic"):
        a = kind == "office"
        _g(c, 0, 0, W, fy, "#dfe5e8" if a else "#dcece9", "#c9d2d8" if a else "#c5dcd8")
        if a:
            _g(c, 0, 40, W, 330, "#b5d6ea", "#fbead0")
            rnd = random.Random(5)
            for i in range(17):
                x, h = i * 50 - 10, rnd.uniform(60, 190)
                _r(c, x, 330 - h, x + 44, 330, mix("#9fb0c4", "#e6d3bd", rnd.random() * .6), 1)
            for x in range(0, W + 1, 200):
                _r(c, x - 6, 30, x + 6, 340, "#eef1f2", 0)
            _r(c, 0, 326, W, 344, "#eef1f2", 0)
            _r(c, 30, 380, 260, fy, "#8d99a6"), _r(c, 560, 380, 780, fy, "#a98563")
        else:
            _window(c, 330, 70, 480, 250)
            _r(c, 0, 0, 96, fy, "#a9cfd0", 0)
            for x in range(8, 96, 18):
                _r(c, x, 0, x + 6, fy, "#94bfc2", 0)
            _r(c, 600, 110, 780, 330, "#f4f7f5"), _r(c, 612, 122, 768, 318, "#b8d3d8")
            for j in range(3):
                for i in range(6):
                    _r(c, 622 + i * 24, 146 + j * 64, 638 + i * 24, 176 + j * 64, ("#e9b88f", "#ffffff", "#7fae9f", "#cf7f72")[(i + j) % 4], 2)
        _floor(c, fy, "#b9a894" if a else "#c4d1cd", "#94836f" if a else "#9fb2ad", a)
        _beams(c, [(420, 470), (620, 470), (420, 640), (160, 640)], .3)
    elif kind in ("street", "park"):
        _g(c, 0, 0, W, fy, "#8fc6e8", "#fdebcb")
        for x, y, r in ((130, 90, 30), (170, 76, 38), (214, 94, 28), (600, 130, 24), (640, 118, 32), (676, 134, 22)):
            dr.ellipse([(x - r * 1.4) * S, (y - r * .7) * S, (x + r * 1.4) * S, (y + r * .7) * S], fill=(250, 248, 242))
        if kind == "street":
            for i, (x, w, h, col) in enumerate(((-10, 130, 300, "#c98d6d"), (122, 110, 240, "#d9b78c"), (234, 140, 330, "#a9808a"), (376, 120, 260, "#d3a57d"),
                                               (498, 130, 310, "#8f9bb0"), (630, 180, 270, "#cf9a78"))):
                _r(c, x, fy - h, x + w, fy, col, 0)
                for yy in range(int(fy - h + 20), fy - 90, 48):
                    for xx in range(x + 14, x + w - 20, 34):
                        _r(c, xx, yy, xx + 18, yy + 28, "#f7e3b0" if (xx + yy) % 5 < 2 else mix(col, (60, 74, 110), .55), 1)
                _r(c, x + 10, fy - 74, x + w - 10, fy, mix(col, (50, 40, 60), .5), 2)
                _r(c, x + 6, fy - 88, x + w - 6, fy - 70, ("#b8584c", "#5f8a78", "#e0c27a")[i % 3], 2)
            _blobtree(c, 60, fy + 6, 190, "#7fa56f"), _blobtree(c, 720, fy + 6, 210, "#7fa56f")
            _g(c, 0, fy, W, H, "#cfc3b2", "#a89b8c")
            for i in range(-8, 9):
                dr.line([(400 + i * 90) * S, fy * S, (400 + i * 170) * S, H * S], fill=rgb("#b3a695"), width=2 * S)
            for y in (498, 540):
                dr.line([0, y * S, c.w, y * S], fill=rgb("#b3a695"), width=2 * S)
        else:
            for amp, base_, col in ((60, 350, "#a9c7bd"), (44, 400, "#93b893")):
                dr.polygon([(0, H * S)] + [(x * S, (base_ - amp * math.sin(x / 130 + amp)) * S) for x in range(0, W + 10, 10)] + [(W * S, H * S)], fill=rgb(col))
            for x, h in ((40, 230), (150, 160), (250, 120), (560, 130), (650, 180), (765, 250)):
                _blobtree(c, x, fy - 14, h, "#6f9d63")
            _g(c, 0, fy - 40, W, H, "#a3c27e", "#6f9a56")
            _beams(c, [(500, 430), (800, 430), (800, 640), (260, 640)], .28)
        hz = (253, 242, 220)
    elif kind == "snow":
        _g(c, 0, 0, W, H, "#7fb4dd", "#fbeedd")
        for pts, col, cap in (([(-40, 480), (150, 170), (330, 480)], "#93a9c6", 60), ([(180, 500), (420, 110), (640, 500)], "#7f97b8", 84),
                              ([(480, 500), (680, 190), (880, 500)], "#9db1cc", 60)):
            dr.polygon([(x * S, y * S) for x, y in pts], fill=rgb(col))
            (ax, ay), (bx, by), (ex, ey) = pts
            t = cap / (ay - by)
            L, R_ = (bx + (ax - bx) * t, by + cap), (bx + (ex - bx) * t, by + cap)
            dr.polygon([(x * S, y * S) for x, y in ((bx, by), R_, ((bx + R_[0]) / 2 + 6, by + cap * .7), (bx, by + cap * 1.1), ((bx + L[0]) / 2, by + cap * .7), L)],
                       fill=(250, 250, 252))
        for i in range(14):
            x, h = i * 62 - 10, 60 + (i * 37) % 50
            dr.polygon([(x * S, (500 - h) * S), ((x + 26) * S, 520 * S), ((x - 26) * S, 520 * S)], fill=rgb("#5f8580"))
    elif kind == "warehouse":
        _g(c, 0, 0, W, fy, "#b9c0c6", "#d9d0c2")
        for y in (120, 240, 360):
            for i in range(9):
                h = 50 + (i * 37 + y) % 46
                _r(c, i * 92 + 6, y - h + 60, i * 92 + 84, y + 60, ("#c39a6b", "#b58a5c", "#d0ab7e")[(i + y) % 3], 2)
            _r(c, 0, y + 60, W, y + 72, "#c8703f", 0)
        for x in (0, 266, 532, 788):
            _r(c, x, 40, x + 12, fy, "#5a7391", 0)
        _floor(c, fy, "#b8b3ab", "#8f8a84", False)
        _beams(c, [(400, 470), (640, 470), (500, 640), (180, 640)], .3)
    else:  # studio: nền phòng chụp ấm, đốm bokeh
        _g(c, 0, 0, W, H, "#e8ddcc", "#cdb79c")
        rnd = random.Random(8)
        for _ in range(26):
            x, y, r = rnd.uniform(0, W), rnd.uniform(0, 420), rnd.uniform(16, 52)
            c._soft_ellipse(x, y, r, r, rnd.choice(((255, 240, 205), (255, 226, 180), (214, 226, 220))), rnd.uniform(.15, .4), .12)
        _g(c, 0, 500, W, H, "#b58d66", "#94704d")
        blur = 5
    lo = c.im.resize((W, H), Image.BILINEAR).filter(ImageFilter.GaussianBlur(blur))
    c.im.paste(Image.blend(lo, Image.new("RGB", (W, H), hz), haze).resize((c.w, c.h), Image.BICUBIC))


def ground(c, x, y, rx):
    c._soft_ellipse(x, y, rx, max(7, rx * .06), (46, 34, 60), 0.42, 0.5)


def finish(c, im):
    """Ánh sáng chung: nắng ấm góc trên phải, tối nhẹ góc dưới trái, hạt mịn."""
    sun = Image.new("L", (160, 120), 0)
    ImageDraw.Draw(sun).ellipse([80, -60, 230, 70], fill=255)
    sun = sun.filter(ImageFilter.GaussianBlur(26)).resize(im.size, Image.BICUBIC).point(lambda v: int(v * .26))
    im = ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(1.10)).enhance(1.05)
    im = Image.composite(ImageChops.screen(im, Image.new("RGB", im.size, (255, 214, 150))), im, sun)
    v = Image.radial_gradient("L").resize(im.size).point(lambda x: 255 - int(max(0, x - 165) * .22))
    im = ImageChops.multiply(im, Image.merge("RGB", (v, v, v.point(lambda q: min(255, q + 6)))))
    g = c._fine.resize(im.size).point(lambda q: 255 - int(abs(q - 128) * .05))
    return ImageChops.multiply(im, Image.merge("RGB", (g, g, g)))
