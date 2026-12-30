"""Cảnh mẫu kiểu vector phẳng (toon.py), từ TOEIC Part 7 2027 Test 1.
Usage: python3 scenes_toon.py <assets> <thư mục xem trước> [--theme flat|pop|soft|story] [slug ...]
Thêm cảnh: viết hàm scene_<slug>(c) (dấu - trong slug đổi thành _).
"""
import sys
from multiprocessing import Pool
from toon import *

RED, ORANGE, YELLOW, GREEN, BLUE, NAVY, PURPLE, TEAL = ("#e8574d", "#f2994a", "#f7c948", "#4fb477", "#5b8fd6", "#3c4a86",
                                                        "#8566d6", "#4bb3b8")
GREY = "#c9cfdf"


def scene_indentation(c):
    backdrop(c)
    c.rrect(60, 330, 740, 400, "#d99a5b", r=8)
    c.poly(rect_pts(60, 400, 740, 520), "#b97a42", shade=0)
    for y in (430, 462, 494):
        c.line([(80, y), (240, y - 6), (460, y + 6), (720, y - 2)], "#9b6233", w=2.4)
    c.oval(250, 366, 74, 17, "#9b6233", shade=0)
    c.oval(253, 371, 60, 10, "#7d4c26", shade=0, outline=False)
    c.shape([(205, 140), (295, 140), (300, 200), (330, 240), (310, 300), (190, 300), (170, 240), (200, 200)], TEAL)
    c.rrect(196, 128, 304, 148, tint(TEAL, .15), r=8)
    c.line([(182, 240), (318, 240)], "#ffffff", w=5)
    leader(c, [(345, 292), (345, 190)], RED, w=8, head=24)
    badge(c, 580, 190, 130)
    c.poly([(486, 200), (530, 200)] + ellipse_pts(580, 200, 50, 44, 20, 180, 0) + [(630, 200), (674, 200), (650, 262), (510, 262)],
           "#d99a5b", shade=0)
    leader(c, [(580, 110), (580, 200)], RED, w=8, head=22)
    c.line([(322, 360), (400, 330), (468, 250)], "#f0a04b", w=3)


def scene_harsh(c):
    backdrop(c)
    table(c, 330, 420, 760)
    c.oval(610, 428, 78, 12, "#7d4c26", shade=0)
    for x, y, r in ((560, 392, 12), (595, 372, 17), (635, 386, 13), (668, 366, 10), (612, 336, 10)):
        c.oval(x, y, r, r, "#a7d46a", shade=0)
    R = lambda p: rot(p, 470, 225, 62)
    c.poly(R(rect_pts(446, 118, 494, 150)), NAVY, shade=0)
    c.poly(R([(420, 170), (442, 144), (498, 144), (520, 170), (520, 300), (420, 300)]), PURPLE)
    c.poly(R(rect_pts(430, 186, 510, 276)), "#ffffff", shade=0)
    c.poly([(478, 180), (518, 220), (478, 260), (438, 220)], ORANGE, shade=0)
    c.text((478, 220), "!", 50, color="#2f2c40")
    c.tube([(568, 176), (606, 200), (608, 415)], 7, 10, "#a7d46a", shade=0)
    ground(c, 230, 575, 140)
    figure(c, 220, 570, 470, face="pain", look=.8, top=ORANGE, style="bob", arms=((-6, -5, "open", -60), (21, -2, "grip")))
    marks(c, 640, 330, -60, 30, 62, color="#7fb53e")


def scene_valet(c):
    backdrop(c)
    ground(c, 400, 560, 350)
    car(c, 600, 556, 350, BLUE)
    figure(c, 345, 560, 400, face="smile", look=-.7, style="long", hair="blond", top=PURPLE, skirt="#4b3f72",
           arms=((14, 9, "open", 200), (4, 27, "fist")))
    f = figure(c, 110, 560, 430, face="happy", look=.8, top="#ffffff", jacket=RED, bottom="#2f2c40", hair="black",
               arms=((6, 25, "fist"), (20, 0, "grip")))
    hx, hy = f["top"]
    c.rrect(hx - 30, hy - 8, hx + 30, hy + 16, "#2f2c40", r=6, shade=0)
    c.poly([(hx - 14, hy + 128), (hx, hy + 136), (hx - 14, hy + 144)], "#2f2c40", shade=0)
    c.poly([(hx + 14, hy + 128), (hx, hy + 136), (hx + 14, hy + 144)], "#2f2c40", shade=0)
    x, y = f["hands"][1]
    c.stroke(ellipse_pts(x + 14, y + 20, 11, 11), "#d9a520", w=4, closed=True, wobble=0, taper=False)
    c.tube([(x + 16, y + 30), (x + 20, y + 58)], 4, 4, "#d9a520", shade=0)
    c.tube([(x + 20, y + 56), (x + 29, y + 54)], 3, 3, "#d9a520", shade=0)


def scene_valet_parking_station(c):
    backdrop(c)
    ground(c, 400, 560, 350)
    car(c, 605, 556, 335, GREEN)
    c.tube([(90, 560), (90, 100)], 6, 6, "#7d86a3", shade=0)
    c.rrect(34, 60, 146, 172, BLUE, r=16)
    c.text((90, 117), "P", 84, color="#ffffff")
    figure(c, 285, 560, 420, face="happy", look=.7, top="#ffffff", jacket=RED, bottom="#2f2c40", skin=SKIN[2],
           hair="black", arms=((5, 26, "fist"), (24, -8, "open")))
    c.poly([(196, 400), (350, 400), (338, 560), (208, 560)], "#a8683a", depth=10)
    c.rrect(184, 384, 362, 408, "#c98a4e", r=6, shade=0)
    c.rrect(216, 426, 330, 520, "#fdf0d9", r=6, shade=0)
    for i in range(8):
        x, y = 232 + (i % 4) * 27, 446 + (i // 4) * 42
        c.stroke(ellipse_pts(x, y, 6, 6), "#d9a520", w=3, closed=True, wobble=0, taper=False)
        c.line([(x, y + 6), (x, y + 24)], "#d9a520", w=4, smooth=False)
    # mái che
    for x in (176, 416):
        c.tube([(x, 100), (x, 556)], 4, 4, GREY, shade=0, outline=False)
    for i in range(6):
        c.poly([(170 + i * 42, 60), (212 + i * 42, 60), (212 + i * 42, 110), (170 + i * 42, 110)], RED if i % 2 else "#ffe9e6",
               shade=0, outline=False)
        c.oval(191 + i * 42, 110, 21, 13, RED if i % 2 else "#ffe9e6", shade=0, outline=False)


def scene_momentum(c):
    backdrop(c)
    c.shape([(-80, 190), (180, 200), (420, 360), (640, 520), (880, 580), (880, 700), (-80, 700), (-120, 400)], "#b9d4f0", shade=0)
    c.shape([(-80, 230), (170, 245), (400, 400), (620, 560), (800, 640), (400, 760), (-80, 700), (-120, 400)], "#d9e7f7", shade=0,
            outline=False)
    for x, y, r in ((130, 178, 22), (262, 212, 42), (440, 290, 72)):
        c.oval(x, y, r, r, "#dfe9f6" if r < 70 else "#c9dcf2", shade=0)
        c.oval(x + r * .12, y - r * .12, r * .8, r * .8, "#f6faff", shade=0, outline=False)
    x, y, r = 640, 392, 112
    c.oval(x, y, r, r, "#a9c6e8")
    c.oval(x + 10, y - 10, 94, 94, "#f6faff", shade=0, outline=False)
    c.stroke(ellipse_pts(x, y, 62, 62, 40, 150, 400), "#a9c6e8", w=6, wobble=0, taper=False)
    leader(c, [(190, 96), (400, 130), (560, 220)], RED, w=11, head=32)


def scene_ecological(c):
    backdrop(c, "#e3f4e6")
    for s in (-1, 1):  # hai bàn tay nâng quả đất
        hand(c, 400 + s * 215, 560, 21, -90 - s * 24, "open", SKIN[1], side=-s)
        c.tube([(400 + s * 290, 640), (400 + s * 222, 575)], 46, 42, ORANGE, shade=0)
    c.oval(400, 350, 205, 205, "#6db7e8", depth=20)
    disk = c.mask(ellipse_pts(400, 350, 205, 205), False)
    for pts in ([(215, 250), (300, 190), (390, 215), (380, 290), (320, 330), (330, 420), (270, 450), (215, 370)],
                [(440, 180), (560, 230), (600, 330), (560, 400), (500, 380), (470, 300), (420, 260)],
                [(400, 460), (480, 440), (540, 480), (470, 550), (400, 540)]):
        c.shape(None, GREEN, m=ImageChops.multiply(c.mask(pts), disk), shade=0, outline=False)
    bush_tree(c, 270, 205, 150)
    bush_tree(c, 345, 160, 120, "#3f9d63")
    c.tube([(505, 180), (505, 40)], 7, 4, "#dfe5f0" if c.theme != "flat" else "#aeb9cf", shade=0)
    for a in (-80, 40, 160):
        leaf(c, 505, 44, 92, a, "#cdd8ea" if c.theme != "flat" else "#aeb9cf", w=.09)
    leaf(c, 620, 170, 80, -40)
    leaf(c, 150, 330, 70, 210)


def scene_on_track_to_surpass(c):
    backdrop(c)
    ground(c, 400, 565, 350)
    screen(c, 270, 70, 770, 500)
    c.poly([(480, 500), (560, 500), (580, 556), (460, 556)], "#2c3150", shade=0)
    bars(c, 310, 460, (90, 135, 180, 235), w=54, gap=22, colors=(BLUE,))
    c.rrect(614, 170, 668, 460, "#cfe0f7", r=5, shade=0, outline=False)
    for x in range(300, 740, 30):
        c.tube([(x, 205), (x + 14, 205)], 3, 3, RED, shade=0, outline=False)
    c.text((346, 183), "GOAL", 24, color=RED)
    leader(c, [(330, 350), (480, 275), (590, 205), (690, 128)], GREEN, w=11, head=32)
    figure(c, 150, 560, 430, face="happy", look=.8, top=ORANGE, style="bun", hair="black", arms=((9, 20, "fist"), (24, -10, "point")))


def scene_heavy_duty(c):
    backdrop(c)
    ground(c, 420, 560, 340)
    c.rrect(250, 470, 700, 500, ORANGE, r=8)
    c.tube([(262, 485), (228, 300), (190, 290)], 9, 9, tint(ORANGE, .2), shade=0)
    for x in (320, 630):
        c.oval(x, 528, 32, 32, "#2f2c40", shade=0)
        c.oval(x, 528, 13, 13, GREY, shade=0, outline=False)
    for x, y, w, h, col in ((275, 340, 190, 130, "#c98a4e"), (475, 320, 205, 150, "#b97a42"), (300, 210, 170, 130, "#d99a5b"),
                            (480, 180, 180, 140, "#c98a4e"), (390, 70, 180, 112, "#b97a42")):
        c.rrect(x, y, x + w, y + h, col, r=6)
        c.poly(rect_pts(x + w * .42, y, x + w * .58, y + h * .38), "#f3d9a8", shade=0, outline=False)
        c.text((x + w * .5, y + h * .68), "100 kg", 24, color="#5d3719")
    figure(c, 130, 560, 420, face="happy", look=.8, top=BLUE, sleeves="short", legs="walk", arms=((14, 12, "grip"), (15, 11, "grip")),
           skin=SKIN[2], hair="black")


def scene_drawback(c):
    backdrop(c)
    c.rrect(300, 50, 740, 550, "#8a5a3c", r=16)
    c.rrect(322, 80, 718, 530, "#fbfcff", r=6, shade=0)
    c.rrect(450, 34, 590, 78, GREY, r=10, shade=0)
    for i in range(3):
        y = 130 + i * 62
        tick(c, 372, y, 28)
        c.tube([(420, y), (640 - i * 40, y)], 7, 7, GREY, shade=0, outline=False)
    c.rrect(338, 316, 702, 500, "#fde2df", r=14, shade=0)
    xmark(c, 385, 368, 38)
    c.tube([(430, 358), (660, 358)], 8, 8, RED, shade=0, outline=False)
    c.tube([(430, 384), (580, 384)], 6, 6, "#f2a49d", shade=0, outline=False)
    # ngón cái chỉ xuống
    c.tube([(520, 440), (520, 484)], 13, 11, SKIN[0], shade=0)
    c.rrect(508, 412, 590, 460, SKIN[0], r=18, shade=0)
    c.rrect(590, 408, 640, 462, BLUE, r=6, shade=0)
    ground(c, 160, 572, 120)
    figure(c, 160, 566, 440, face="worried", look=.8, top=TEAL, glasses=True, arms=((5, 26, "fist"), (-6, -3, "fist", -80)))


def scene_offset(c):
    backdrop(c)
    ground(c, 400, 560, 230)
    c.poly([(330, 556), (470, 556), (440, 526), (360, 526)], NAVY, shade=0)
    c.tube([(400, 530), (400, 180)], 10, 8, NAVY, shade=0)
    c.tube([(160, 196), (640, 196)], 8, 8, NAVY, shade=0)
    c.oval(400, 190, 20, 20, YELLOW, shade=0)
    for x in (170, 630):
        for d in (-90, 90):
            c.line([(x, 200), (x + d, 392)], "#7d86a3", w=3, smooth=False)
        c.poly(ellipse_pts(x, 392, 112, 46, 30, 0, 180), YELLOW, shade=0)
    c.shape(None, "#8b90a5", m=union(*[c.tube_mask([(a, b), (a + 1, b)], r, r) for a, b, r in
                                       ((120, 350, 38), (170, 320, 50), (222, 352, 36), (170, 360, 32))]))
    c.text((162, 340), "CO", 40, color="#ffffff")
    c.text((203, 354), "2", 24, color="#ffffff")
    for x, h in ((578, 130), (632, 165), (684, 125)):
        bush_tree(c, x, 392, h, GREEN if h != 165 else "#3f9d63")
    c.text((400, 100), "=", 90, color=GREEN)


def scene_past_the_deadline(c):
    backdrop(c)
    c.rrect(330, 60, 750, 500, "#ffffff" if c.theme == "soft" else "#f7f9fe", r=16)
    c.rrect(330, 60, 750, 140, RED, r=16, shade=0)
    c.rrect(330, 110, 750, 140, RED, r=0, shade=0, outline=False)
    for x in (430, 650):
        c.tube([(x, 40), (x, 84)], 8, 8, NAVY, shade=0)
    for i in range(15):
        x, y = 378 + (i % 5) * 81, 195 + (i // 5) * 100
        n = i + 8
        if n == 9:
            c.oval(x, y, 36, 36, "#ffd9d5", shade=0, outline=False)
            c.stroke(ellipse_pts(x, y, 38, 36), RED, w=6, closed=True, wobble=0, taper=False)
        if n == 21:
            c.rrect(x - 36, y - 34, x + 36, y + 34, NAVY, r=10, shade=0, outline=False)
        c.text((x, y), str(n), 32, color="#ffffff" if n == 21 else (GREY if n < 21 and n != 9 else NAVY))
    leader(c, [(500, 216), (580, 270), (614, 334)], RED, w=7, head=22, dashed=True)
    ground(c, 200, 570, 150)
    f = figure(c, 180, 564, 420, face="worried", look=.8, legs="run", lean=6, top="#ffffff", jacket=NAVY, tie=ORANGE,
               bottom="#59607e", arms=((14, 12, "fist"), (18, 4, "grip")))
    x, y = f["hands"][1]
    sheet(c, x + 26, y - 12, 74, 92, 12)
    for p, a in (((60, 200), -20), ((52, 330), 25)):
        sheet(c, *p, 48, 60, a, lines=3)
    c.oval(f["head"][0] + 46, f["head"][1] - 22, 5, 9, "#7fc0ee", shade=0)


def scene_alike(c):
    backdrop(c)
    ground(c, 400, 565, 260)
    for x, l in ((270, .7), (530, -.7)):
        s = 1 if l > 0 else -1
        a, b = (7, 23, "open"), (4, 27, "fist")
        f = figure(c, x, 560, 470, face="happy", look=l, style="curly", hair="red", glasses=True, top=YELLOW, bottom=TEAL,
                   arms=(a, b) if s > 0 else (b, a))
        c.tube([(x - 22, 262), (x - 20, 400)], 7, 7, TEAL, shade=0)
        c.tube([(x + 22, 262), (x + 20, 400)], 7, 7, TEAL, shade=0)
        c.rrect(x - 36, 300, x + 36, 376, TEAL, r=8, shade=0)
    for y in (180, 212):
        c.tube([(378, y), (422, y)], 6, 6, RED, shade=0, outline=False)


def scene_competitive_edge(c):
    backdrop(c)
    c.poly([(20, 500), (780, 500), (800, 590), (0, 590)], "#e58a5f", shade=0)
    for y in (528, 558):
        c.line([(10, y), (790, y)], "#ffffff", w=4, smooth=False)
    c.poly(rect_pts(716, 90, 730, 520), NAVY, shade=0)
    for i in range(5):
        for j in range(3):
            c.poly(rect_pts(626 + i * 18, 92 + j * 18, 644 + i * 18, 110 + j * 18), "#ffffff" if (i + j) % 2 else "#2f2c40",
                   shade=0, outline=False)
    figure(c, 120, 530, 330, legs="run", lean=6, face="worried", top=GREY, bottom="#7d86a3", arms=((14, 12, "fist"), (16, 6, "fist")), hair="black")
    figure(c, 270, 555, 350, legs="run", lean=6, face="worried", top="#b7bdd2", bottom="#7d86a3", skin=SKIN[2],
           arms=((14, 12, "fist"), (16, 6, "fist")), hair="black", style="curly")
    x, y = 535, 470
    for k, col in ((0, RED), (1, ORANGE), (2, YELLOW)):
        c.shape([(x - 72 + k * 5, y - 160), (x - 48 - k * 5, y - 160), (x - 58, y - 160 + 110 - k * 32), (x - 66, y - 160 + 100 - k * 32)],
                col, shade=0, outline=False)
    c.rrect(x - 82, y - 270, x - 38, y - 156, "#8b93ad", r=18)
    figure(c, x, y, 370, legs="run", lean=7, face="happy", top=BLUE, bottom=NAVY, arms=((13, 12, "fist"), (20, -16, "fist")), style="bun")
    speed(c, 430, 210, n=4, L=80, gap=34)


def scene_united(c):
    backdrop(c)
    ground(c, 400, 565, 330)
    # nắm tay nhau giơ cao
    k = dict(face="happy")
    for i, (x, top, bot, st, hr, sk) in enumerate(((130, RED, NAVY, "short", "brown", 0), (310, YELLOW, "#59607e", "long", "black", 1),
                                                   (490, GREEN, NAVY, "curly", "black", 3), (670, PURPLE, "#59607e", "bun", "red", 0))):
        up = (12.8, -23.5, "fist")
        figure(c, x, 560, 390, top=top, bottom=bot, style=st, hair=hr, skin=SKIN[sk], look=.5 if i < 2 else -.5,
               arms=((9, 21, "fist") if i == 0 else up, (9, 21, "fist") if i == 3 else up), **k)
    marks(c, 400, 120, -90, 10, 50, n=5, spread=34, color=ORANGE)


def scene_overarching(c):
    backdrop(c)
    ground(c, 400, 565, 330)
    c.tube([(400, 110), (400, 545)], 8, 8, "#8a5a3c", shade=0)
    dome = ellipse_pts(400, 300, 350, 220, 60, 180, 360)
    sc = [p for i in range(6) for p in ellipse_pts(750 - 58.33 - i * 116.66, 300, 58.33, 24, 12, 360, 180)]
    c.poly(dome + sc, BLUE, shade=0)
    for i in (1, 3):
        a, b = 750 - i * 116.66, 750 - (i + 1) * 116.66
        c.poly([(400, 80), (a, 300)] + ellipse_pts((a + b) / 2, 300, 58.33, 24, 12, 360, 180) + [(b, 300)], "#83aee8", shade=0,
               outline=False)
    c.tube([(400, 84), (400, 58)], 6, 4, "#8a5a3c", shade=0)
    for x, col, st, hr, sk in ((150, RED, "bob", "brown", 0), (290, YELLOW, "short", "black", 2), (510, GREEN, "bun", "red", 0),
                               (650, PURPLE, "curly", "black", 3)):
        figure(c, x, 560, 225, top=col, style=st, hair=hr, skin=SKIN[sk], face="happy", look=.5 if x < 400 else -.5)


def scene_timeless(c):
    backdrop(c)
    c.poly(rect_pts(0, 470, 800, 600), "#e2c49c", shade=0, outline=False)
    for i, (yr, wall) in enumerate((("1960", "#f3d9a8"), ("1990", "#cfe6d6"), ("2027", "#d6def5"))):
        x = 145 + i * 255
        c.rrect(x - 116, 50, x + 116, 500, wall, r=16, shade=0)
        c.text((x, 95), yr, 40, color=NAVY)
        # cùng một chiếc ghế bành
        for s in (-1, 1):
            c.tube([(x + s * 56, 420), (x + s * 66, 470)], 6, 4, "#7d4c26", shade=0)
        c.shape([(x - 66, 200), (x, 176), (x + 66, 200), (x + 72, 350), (x - 72, 350)], RED, depth=12)
        for a, b in ((-30, 235), (0, 228), (30, 235), (-16, 268), (16, 268)):
            c.oval(x + a, b, 4, 4, tint(RED, .35), shade=0, outline=False)
        c.rrect(x - 66, 330, x + 66, 385, lighter(RED, .18), r=18, shade=0)
        c.rrect(x - 82, 376, x + 82, 424, RED, r=12)
        for s in (-1, 1):
            c.rrect(x + s * 78 - 20, 296, x + s * 78 + 20, 424, tint(RED, .12), r=19, shade=0)
    for x in (272, 527):
        leader(c, [(x - 22, 440), (x + 14, 440)], NAVY, w=9, head=24)


def scene_neatly(c):
    backdrop(c)
    ground(c, 520, 565, 240)
    c.rrect(320, 60, 750, 560, "#b97a42", r=8)
    for r in range(3):
        y = 80 + r * 160
        c.poly(rect_pts(338, y, 732, y + 144), "#f8ecd9", shade=0, outline=False)
        for k in range(3):
            pal = ((BLUE, TEAL, GREEN), (RED, ORANGE, YELLOW), (PURPLE, NAVY, GREY))[r]
            for j in range(4):
                x0 = 354 + k * 126
                c.rrect(x0, y + 114 - j * 28, x0 + 110, y + 141 - j * 28, mix(pal[k], "#ffffff", .12 * j), r=9, shade=0)
                c.line([(x0 + 12, y + 128 - j * 28), (x0 + 96, y + 128 - j * 28)], tint(pal[k], .2), w=2, smooth=False)

    def shirts(f):
        for j, col in enumerate((ORANGE, YELLOW, TEAL)):
            c.rrect(196, 330 - j * 24, 290, 353 - j * 24, col, r=9, shade=0)
    figure(c, 170, 560, 440, face="happy", look=.8, top=PURPLE, style="bun", arms=((14, 18, "open"), (17, 15.5, "open", 0)), after_torso=shirts)


def scene_thermal(c):
    c.poly(rect_pts(0, 0, 400, 600), "#ffe0b0", shade=0, outline=False)
    c.poly(rect_pts(400, 0, 800, 600), "#d9ecfa", shade=0, outline=False)
    c.oval(120, 120, 66, 66, YELLOW, shade=0)
    for k in range(12):
        a = math.radians(k * 30)
        c.tube([(120 + 82 * math.cos(a), 120 + 82 * math.sin(a)), (120 + 104 * math.cos(a), 120 + 104 * math.sin(a))], 5, 5, ORANGE,
               shade=0, outline=False)
    c.poly(rect_pts(382, 0, 402, 600), "#b7bdd2", shade=0)
    for i in range(11):  # rèm tổ ong
        c.poly([(410, 6 + i * 54), (440, 6 + i * 54), (456, 33 + i * 54), (440, 60 + i * 54), (410, 60 + i * 54), (426, 33 + i * 54)],
               "#f7f1e4", shade=0, ow=1.4)
        c.stroke([(410, 6 + i * 54), (440, 6 + i * 54), (456, 33 + i * 54), (440, 60 + i * 54), (410, 60 + i * 54), (426, 33 + i * 54)],
                 "#b9a988", w=3, closed=True, wobble=0, taper=False)
    for y in (250, 375, 500):
        leader(c, [(205, y - 54), (365, y), (235, y + 34)], RED, w=10, head=28)
    figure(c, 625, 960, 820, face="happy", look=-.7, top=TEAL, style="long", arms=((7, 24, "fist"), (7, 24, "fist")), legs="none")
    badge(c, 90, 330, 54, "#fff4dd")
    c.text((90, 331), "38°", 32, color=RED)
    badge(c, 510, 80, 48, "#ffffff", BLUE)
    c.text((510, 81), "23°", 32, color=BLUE)


def scene_be_lined_with(c):
    backdrop(c)
    ground(c, 400, 530, 300)
    c.poly([(150, 300), (650, 300), (610, 70), (190, 70)], "#8a5a3c", shade=0)
    c.poly([(178, 292), (622, 292), (588, 92), (212, 92)], "#c93f4c", shade=0)
    c.poly([(120, 330), (680, 330), (650, 296), (150, 296)], "#6d4429", shade=0)
    c.poly([(146, 392), (654, 392), (630, 304), (170, 304)], "#a92f3d", shade=0)
    for i in range(7):
        c.oval(190 + i * 70, 366, 40, 30, "#d9505c", shade=0)
    for r in range(3):
        for i in range(6 - r % 2):
            c.oval(236 + i * 64 + (r % 2) * 32, 130 + r * 56, 5, 5, "#8f2433", shade=0, outline=False)
    c.rrect(116, 372, 684, 520, "#a8683a", r=12, depth=14)
    c.rrect(376, 372, 424, 420, YELLOW, r=6, shade=0)
    c.stroke(ellipse_pts(280, 340, 58, 26, 40), YELLOW, w=9, closed=True, wobble=0, taper=False)
    c.stroke(ellipse_pts(520, 338, 34, 24, 40), YELLOW, w=9, closed=True, wobble=0, taper=False)
    c.poly([(500, 306), (540, 306), (552, 290), (536, 274), (504, 274), (488, 290)], "#7fd3ee", shade=0)
    marks(c, 520, 270, -90, 14, 36, color=YELLOW)


def scene_measurable_goal(c):
    backdrop(c)
    ground(c, 400, 565, 340)
    for r, col in ((150, RED), (112, "#ffffff"), (76, RED), (38, "#ffffff"), (16, RED)):
        c.oval(560, 210, r, r, col, shade=0)
    leader(c, [(690, 90), (580, 192)], NAVY, w=9, head=26)
    for s in (-1, 1):
        c.tube([(560 + s * 60, 340), (560 + s * 90, 400)], 8, 8, "#8a5a3c", shade=0)
    c.rrect(330, 410, 770, 474, YELLOW, r=6, shade=0)
    for i in range(21):
        c.line([(350 + i * 20, 410), (350 + i * 20, 434 if i % 5 == 0 else 422)], NAVY, w=3, smooth=False)
    for i, n in enumerate(("0", "25", "50", "75", "100")):
        c.text((350 + i * 100 + (-8 if i == 4 else 0), 454), n, 24, color=NAVY)
    c.rrect(330, 496, 770, 536, "#dfe4f0", r=20, shade=0)
    c.rrect(330, 496, 650, 536, GREEN, r=20, shade=0, outline=False)
    c.poly([(650, 478), (636, 494), (664, 494)], GREEN, shade=0, outline=False)
    figure(c, 180, 560, 440, face="happy", look=.8, top=TEAL, hair="blond", arms=((9, 21, "fist"), (24, 8, "point")))


def scene_metrics(c):
    backdrop(c)
    screen(c, 250, 50, 770, 440)
    c.poly([(470, 440), (550, 440), (570, 500), (450, 500)], "#2c3150", shade=0)
    c.rrect(420, 494, 600, 512, "#39405f", r=8, shade=0)
    for x0, y0, x1, y1 in ((276, 76, 500, 230), (520, 76, 744, 230), (276, 250, 500, 414), (520, 250, 744, 414)):
        c.rrect(x0, y0, x1, y1, "#ffffff", r=10, shade=0, outline=False)
    bars(c, 300, 214, (40, 66, 52, 92, 118), w=26, gap=12, colors=(BLUE, BLUE, BLUE, BLUE, ORANGE))
    c.poly([(632, 153)] + ellipse_pts(632, 153, 62, 62, 40, -90, 180), BLUE, shade=0, outline=False)
    c.poly([(632, 153)] + ellipse_pts(632, 153, 62, 62, 20, 180, 270), YELLOW, shade=0, outline=False)
    c.oval(632, 153, 34, 34, "#ffffff", shade=0, outline=False)
    c.text((632, 154), "75%", 22, color=NAVY)
    c.stroke([(296, 390), (340, 350), (380, 366), (420, 312), (478, 280)], GREEN, w=7, wobble=0, taper=False)
    for p in ((296, 390), (340, 350), (380, 366), (420, 312), (478, 280)):
        c.oval(*p, 8, 8, GREEN, shade=0, outline=False)
    for a, b, col in ((180, 240, RED), (240, 300, YELLOW), (300, 360, GREEN)):
        c.stroke(ellipse_pts(632, 376, 78, 78, 24, a, b), col, w=20, wobble=0, taper=False)
    c.tube([(632, 376), (676, 332)], 5, 2, NAVY, shade=0)
    c.oval(632, 376, 10, 10, NAVY, shade=0)
    ground(c, 150, 572, 120)
    figure(c, 135, 566, 440, face="smile", look=.9, top=PURPLE, style="bob", glasses=True, hair="black", skirt=NAVY,
           arms=((5, 26, "fist"), (23, -8, "point")))


def scene_prospect(c):
    c.poly(rect_pts(0, 0, 800, 600), "#ffe3bd", shade=0, outline=False)
    c.oval(610, 330, 190, 190, "#ffd08a", shade=0, outline=False)
    c.oval(610, 330, 110, 110, "#fdb14e", shade=0, outline=False)
    for x, h, w in ((470, 120, 50), (525, 190, 46), (576, 150, 56), (638, 230, 50), (694, 170, 54)):
        c.poly(rect_pts(x, 440 - h, x + w, 440), "#7c78b8", shade=0)
        for j in range(int(h // 34)):
            for i in (0.25, .62):
                c.poly(rect_pts(x + w * i, 440 - h + 14 + j * 32, x + w * i + 8, 440 - h + 28 + j * 32), "#ffe39a", shade=0, outline=False)
    c.shape([(380, 440), (600, 420), (830, 440), (830, 640), (380, 640)], "#8fc48f", shade=0)
    c.shape([(-60, 480), (120, 440), (300, 450), (440, 540), (520, 640), (-60, 640)], "#4f9d6b", shade=0)
    f = figure(c, 190, 470, 340, face="happy", look=.9, top="#ffffff", jacket=NAVY, bottom="#59607e", arms=((9, 21, "fist"), (15, -13, "grip")))
    x, y = f["head"]
    c.tube([(x + 14, y), (x + 76, y - 16)], 9, 12, "#6d4429", shade=0)
    c.tube([(x + 76, y - 16), (x + 130, y - 30)], 14, 17, "#d9a520", shade=0)
    leader(c, [(x + 180, y - 30), (430, 130), (560, 160)], RED, w=7, head=24, dashed=True)


def scene_unless_otherwise(c):
    backdrop(c)
    ground(c, 400, 565, 350)
    c.tube([(190, 560), (190, 80)], 8, 8, "#7d86a3", shade=0)
    c.oval(190, 150, 100, 100, RED, shade=0)
    c.oval(190, 150, 78, 78, "#ffffff", shade=0, outline=False)
    c.text((190, 153), "P", 104, color=NAVY)
    c.tube([(135, 95), (245, 205)], 11, 11, RED, shade=0, outline=False)
    c.rrect(90, 270, 290, 344, "#ffffff", r=8, shade=0)
    c.stroke(rect_pts(93, 273, 287, 341), GREEN, w=6, closed=True, wobble=0, taper=False)
    c.text((190, 308), "EXCEPT BUS", 27, color=GREEN)
    c.rrect(350, 270, 760, 520, YELLOW, r=26, depth=14)
    for i in range(4):
        c.rrect(376 + i * 82, 300, 446 + i * 82, 380, "#cfe6f5", r=8, shade=0)
    c.rrect(706, 300, 760, 400, "#cfe6f5", r=8, shade=0)
    c.poly(rect_pts(350, 420, 760, 436), RED, shade=0, outline=False)
    for x in (440, 670):
        c.oval(x, 520, 40, 40, "#2f2c40", shade=0)
        c.oval(x, 520, 18, 18, GREY, shade=0, outline=False)
    c.oval(555, 170, 62, 62, GREEN, shade=0)
    tick(c, 555, 172, 58, "#ffffff")


def hospital(c, x0, y0, x1, by):
    c.rrect(x0, y0, x1, by, "#eef2fb" if c.theme != "flat" else "#d5dff2", r=6, depth=16)
    c.poly(rect_pts(x0 - 10, y0 - 14, x1 + 10, y0 + 6), BLUE, shade=0)
    m = (x0 + x1) / 2
    c.oval(m, y0 + 66, 44, 44, "#ffffff", shade=0)
    c.poly(rect_pts(m - 9, y0 + 38, m + 9, y0 + 94), RED, shade=0, outline=False)
    c.poly(rect_pts(m - 28, y0 + 57, m + 28, y0 + 75), RED, shade=0, outline=False)
    for y in range(int(y0 + 130), int(by - 150), 74):
        for i in range(4):
            x = x0 + 26 + i * (x1 - x0 - 100) / 3
            c.rrect(x, y, x + 48, y + 48, "#8fc3ec", r=4, shade=0)
    c.rrect(m - 56, by - 124, m + 56, by, "#5e7fb8", r=4, shade=0)
    c.poly(rect_pts(m - 48, by - 116, m - 3, by), "#cfe6f5", shade=0, outline=False)
    c.poly(rect_pts(m + 3, by - 116, m + 48, by), "#cfe6f5", shade=0, outline=False)


def scene_outpatient(c):
    backdrop(c)
    ground(c, 400, 562, 370)
    hospital(c, 60, 90, 390, 556)
    leader(c, [(270, 520), (330, 470), (410, 470)], GREEN, w=9, head=28)
    c.poly([(660, 320), (790, 320), (725, 262)], RED, shade=0)
    c.poly(rect_pts(676, 320, 774, 420), "#f7d9a8", shade=0)
    c.poly(rect_pts(710, 364, 740, 420), "#8a5a3c", shade=0)
    f = figure(c, 530, 558, 420, face="happy", look=.7, legs="walk", top=ORANGE, sleeves="short", arms=((10, -20, "open"), (0, 13, "fist", 185)))
    x, y = f["hands"][1]
    c.rrect(x - 20, y - 24, x + 66, y + 14, "#ffffff", r=16, angle=8, shade=0)
    if not c.t["outline"]:
        c.stroke(rot(rect_pts(x - 14, y - 20, x + 62, y + 10), x + 23, y - 5, 8), GREY, w=2.4, closed=True, wobble=0, taper=False)
    c.line([(x - 10, y - 24), (550, 250)], "#aab3cc", w=5, smooth=False)
    c.line([(x + 50, y - 14), (585, 262)], "#aab3cc", w=5, smooth=False)


def scene_interdepartmental(c):
    backdrop(c)
    for x, col, light in ((140, BLUE, "#d3e2f8"), (400, ORANGE, "#fde0c4"), (660, GREEN, "#cdebd7")):
        c.rrect(x - 116, 200, x + 116, 570, light, r=22, shade=0, outline=False)
        c.rrect(x - 116, 540, x + 116, 570, col, r=14, shade=0, outline=False)
    figure(c, 140, 552, 310, face="happy", look=.7, coat="#ffffff", top=BLUE, style="bun", hair="brown", arms=((9, 21, "fist"), (6, 25, "open")))
    figure(c, 400, 552, 310, face="happy", look=.5, jacket=NAVY, top="#ffffff", tie=ORANGE, skin=SKIN[2], hair="black")
    f = figure(c, 660, 552, 310, face="happy", look=-.7, top=GREEN, hair="blond", arms=((6, 25, "open"), (9, 21, "fist")))
    x, y = f["head"]
    c.poly(ellipse_pts(x, y - 13, 28, 26, 24, 180, 360), YELLOW, shade=0)
    c.rrect(x - 38, y - 17, x + 30, y - 9, tint(YELLOW, .1), r=4, shade=0)
    leader(c, [(150, 186), (220, 110), (330, 92)], NAVY, w=7, head=22)
    leader(c, [(650, 186), (580, 110), (470, 92)], NAVY, w=7, head=22)
    leader(c, [(400, 150), (400, 210)], NAVY, w=7, head=22)
    sheet(c, 400, 92, 86, 104, 0, lines=4, head_=RED)


def scene_cellular(c):
    backdrop(c)
    for x, col in ((145, "#d3e2f8"), (400, "#fde0c4"), (655, "#d9efdd")):
        c.rrect(x - 118, 110, x + 118, 490, col, r=26, shade=0, outline=False)
    # điện thoại + sóng
    c.rrect(92, 230, 178, 440, NAVY, r=16, shade=0)
    c.rrect(101, 248, 169, 420, "#cfe6f5", r=6, shade=0, outline=False)
    for i in range(4):
        c.rrect(110 + i * 14, 350 - i * 16, 120 + i * 14, 360, GREEN, r=2, shade=0, outline=False)
    for r in (22, 42, 62):
        c.stroke(ellipse_pts(180, 224, r, r, 20, -80, -10), BLUE, w=7, wobble=0, taper=False)
    # tổ ong
    for dx, dy in ((0, 0), (0, -72), (0, 72), (62, -36), (62, 36), (-62, -36), (-62, 36)):
        c.poly(ellipse_pts(400 + dx, 300 + dy, 39, 39, 6), YELLOW, shade=0)
        c.poly(ellipse_pts(400 + dx, 300 + dy, 27, 27, 6), ORANGE, shade=0, outline=False)
    # tế bào
    c.shape([(565, 270), (610, 200), (690, 195), (750, 260), (745, 350), (690, 405), (610, 400), (562, 350)], "#6cc08b", shade=0)
    c.shape([(580, 275), (618, 215), (688, 212), (734, 268), (730, 345), (684, 388), (615, 384), (578, 345)], "#bfe8cc", shade=0,
            outline=False)
    c.oval(650, 300, 42, 40, PURPLE, shade=0)
    c.oval(660, 292, 15, 15, "#5a3fa8", shade=0, outline=False)
    for x, y, a in ((605, 250, 30), (705, 350, -30), (612, 350, 60), (700, 245, -50)):
        c.oval(x, y, 17, 9, ORANGE, angle=a, shade=0)


def scene_steam_carpet_cleaner(c):
    backdrop(c)
    c.poly([(60, 470), (740, 470), (800, 590), (0, 590)], "#c9566a", shade=0)
    c.poly([(120, 486), (680, 486), (722, 574), (78, 574)], "#e08a97", shade=0, outline=False)
    c.poly([(300, 486), (520, 486), (560, 574), (330, 574)], "#f7c9cf", shade=0, outline=False)
    figure(c, 190, 556, 430, face="happy", look=.8, top=TEAL, style="bun", legs="walk", arms=((18, 13, "grip"), (18, 10, "grip")))
    c.tube([(300, 268), (320, 262), (420, 460)], 7, 7, NAVY, shade=0)
    c.poly([(372, 330), (452, 300), (512, 470), (420, 490)], BLUE, depth=12)
    c.poly([(396, 352), (444, 334), (468, 404), (420, 420)], "#cfe6f5", shade=0)
    c.poly([(408, 386), (456, 370), (468, 404), (420, 420)], "#7fc0ee", shade=0, outline=False)
    c.rrect(396, 470, 576, 524, NAVY, r=16, shade=0)
    c.oval(424, 526, 20, 20, "#2f2c40", shade=0)
    for x, y, r in ((610, 470, 26), (644, 440, 32), (616, 408, 22), (660, 388, 25), (636, 350, 17), (668, 330, 12)):
        c.oval(x, y, r, r, "#ffffff" if c.theme == "soft" else "#cddcf0", shade=0, outline=False)
    for x in (610, 642, 674):
        c.stroke([(x, 300), (x + 10, 280), (x - 6, 258), (x + 6, 234)], "#9db6d8", w=6, smooth=True)


def scene_wooden_countertop(c):
    c.poly(rect_pts(0, 0, 800, 600), "#e4eef3", shade=0, outline=False)
    for y in range(0, 330, 55):
        c.line([(0, y), (800, y)], "#cfdde5", w=3, smooth=False)
        for x in range(0, 850, 110):
            c.line([(x + (y // 55 % 2) * 55, y), (x + (y // 55 % 2) * 55, y + 55)], "#cfdde5", w=3, smooth=False)
    c.poly(rect_pts(0, 430, 800, 600), "#5f83a8", shade=0)
    for x in (16, 276, 536):
        c.rrect(x, 446, x + 244, 610, "#7396ba", r=6, shade=0)
        c.tube([(x + 92, 474), (x + 152, 474)], 5, 5, YELLOW, shade=0)
    c.poly([(0, 330), (800, 330), (800, 400), (0, 400)], "#dba364", shade=0)
    c.poly(rect_pts(0, 396, 800, 434), "#b97a42", shade=0)
    for i, (x, y, L) in enumerate(((20, 346, 200), (180, 364, 260), (420, 350, 220), (560, 378, 220), (60, 384, 180), (330, 388, 190), (640, 344, 140))):
        c.line([(x, y), (x + L * .3, y - 3), (x + L * .7, y + 3), (x + L, y)], "#b97a42", w=2.6)
    leader(c, [(400, 180), (400, 300)], RED, w=11, head=30)
    c.shape([(110, 250), (210, 250), (222, 300), (200, 352), (120, 352), (98, 300)], TEAL)
    for a in (-120, -95, -70):
        leaf(c, 160, 252, 96, a)
    c.rrect(560, 326, 720, 352, "#8a5a3c", r=10, shade=0)
    c.oval(610, 306, 28, 26, RED, shade=0)
    c.oval(662, 308, 26, 25, ORANGE, shade=0)


def scene_damp(c):
    c.poly(rect_pts(0, 0, 800, 600), "#f0e2c4", shade=0, outline=False)
    c.poly(rect_pts(0, 520, 800, 600), "#b98a5e", shade=0, outline=False)
    c.poly(rect_pts(0, 500, 800, 524), "#ffffff", shade=0)
    c.shape([(360, -40), (840, -40), (840, 380), (740, 330), (690, 390), (610, 300), (540, 340), (470, 210), (390, 170)], "#d9c49a",
            shade=0, outline=False)
    c.shape([(440, -40), (840, -40), (840, 280), (750, 230), (680, 290), (610, 200), (530, 200)], "#bda878", shade=0, outline=False)
    for x, y, r in ((560, 90, 16), (600, 120, 10), (680, 70, 20), (720, 120, 12), (650, 160, 13), (760, 190, 15), (520, 60, 8), (700, 210, 9)):
        c.oval(x, y, r, r * .8, "#7e8a5a", shade=0, outline=False)
    for x, y, s in ((480, 260, 1), (560, 380, 1.2), (640, 350, .9), (700, 430, 1.1), (770, 410, .9)):
        c.shape([(x, y - 26 * s), (x + 11 * s, y), (x + 9 * s, y + 11 * s), (x, y + 15 * s), (x - 9 * s, y + 11 * s), (x - 11 * s, y)],
                "#5b9fd0", shade=0)
    c.oval(620, 560, 150, 20, "#82bfe6", shade=0)
    figure(c, 230, 590, 470, face="worried", look=.8, top=YELLOW, style="bob", hair="red", arms=((8, 21, "fist"), (23, -9, "open")))


def scene_bleach(c):
    backdrop(c)
    ground(c, 400, 556, 330)
    c.rrect(142, 120, 208, 170, RED, r=8, shade=0)
    c.shape([(140, 166), (210, 166), (232, 214), (292, 250), (300, 380), (296, 550), (80, 550), (76, 380), (84, 250), (124, 214)],
            "#ffffff" if c.theme == "soft" else "#dfe7f5", smooth=False, depth=20)
    c.rrect(236, 262, 276, 380, c.paper, r=18, shade=0)
    c.rrect(96, 396, 280, 520, BLUE, r=8, shade=0, outline=False)
    c.poly([(188, 408), (240, 500), (136, 500)], YELLOW, shade=0)
    c.text((188, 472), "!", 50, color="#2f2c40")
    # áo màu loang trắng
    c.poly([(440, 210), (520, 170), (560, 196), (610, 196), (650, 170), (730, 210), (776, 330), (716, 352), (694, 300), (694, 540),
            (476, 540), (476, 300), (454, 352), (394, 330)], PURPLE, shade=0)
    c.poly(ellipse_pts(585, 184, 36, 26, 20, 0, 180), tint(PURPLE, .3), shade=0, outline=False)
    for pts in ([(520, 300), (580, 270), (630, 310), (640, 380), (580, 420), (530, 390), (500, 350)],
                [(610, 450), (660, 440), (670, 490), (620, 505)], [(500, 460), (540, 450), (545, 490), (505, 500)]):
        c.shape(pts, "#f4efff", shade=0, outline=False)
    leader(c, [(290, 180), (400, 130), (500, 240)], RED, w=8, head=24)


def scene_abrasive(c):
    backdrop(c)
    c.poly([(30, 420), (770, 420), (770, 530), (30, 530)], "#c98a4e", shade=0)
    for y in (446, 474, 502):
        c.line([(50, y), (260, y - 5), (520, y + 5), (750, y)], "#a8683a", w=2.6)
    c.poly(rect_pts(30, 400, 400, 422), "#eac08a", shade=0)
    c.shape([(400, 400), (430, 388), (470, 404), (520, 386), (570, 402), (620, 388), (680, 402), (770, 392), (770, 424), (400, 424)],
            "#8a5a3c", shade=0)
    c.rrect(280, 326, 480, 400, YELLOW, r=10, shade=0)
    c.rrect(274, 380, 486, 406, "#8e4a2c", r=4, shade=0)
    for i in range(22):
        c.oval(284 + i * 9.2, 390 + (i * 7 % 11) - 4, 2.6, 2.6, "#e9b98f", shade=0, outline=False)
    hand(c, 400, 230, 19, 112, "open", SKIN[1], side=-1)
    c.tube([(470, 40), (406, 226)], 44, 38, RED, shade=0)
    leader(c, [(250, 290), (170, 290)], NAVY, w=9, head=26)
    leader(c, [(510, 290), (590, 290)], NAVY, w=9, head=26)
    for x, y, r in ((520, 368, 5), (545, 350, 4), (560, 374, 4), (585, 356, 5), (240, 372, 5), (215, 352, 4), (200, 380, 4), (610, 370, 3)):
        c.oval(x, y, r, r, "#a8683a", shade=0, outline=False)


def scene_paste_wax(c):
    backdrop(c)
    c.poly(rect_pts(20, 440, 780, 540), "#b06a35", shade=0)
    c.poly(rect_pts(20, 420, 780, 446), "#d98f4e", shade=0)
    c.tube([(470, 433), (740, 433)], 4, 4, "#ffe2bd", shade=0, outline=False)
    marks(c, 690, 412, -90, 14, 44, color=YELLOW)
    c.rrect(60, 320, 290, 420, "#8a5a3c", r=12, depth=12)
    c.rrect(80, 346, 270, 398, "#f3d9a8", r=6, shade=0, outline=False)
    c.oval(175, 368, 26, 20, ORANGE, shade=0, outline=False)
    c.oval(175, 320, 115, 32, "#c9cfdf", shade=0)
    c.oval(175, 318, 100, 25, "#f2cf73", shade=0)
    c.stroke([(120, 316), (160, 306), (200, 322), (240, 312)], "#d9ab3f", w=5, smooth=True)
    c.rrect(296, 300, 326, 420, "#c9cfdf", r=8, angle=12, shade=0)
    c.shape([(420, 396), (480, 366), (580, 370), (640, 400), (622, 424), (430, 424)], "#ffffff" if c.theme == "soft" else "#8fc3ec", shade=0)
    hand(c, 560, 280, 17, 116, "open", SKIN[2], side=-1)
    c.tube([(660, 70), (568, 276)], 42, 36, TEAL, shade=0)
    c.stroke(ellipse_pts(520, 330, 120, 44, 40, 150, 330), NAVY, w=6)


def scene_spectator(c):
    c.poly(rect_pts(0, 0, 800, 600), "#dcebf8", shade=0, outline=False)
    k = 0
    tops = (RED, YELLOW, GREEN, BLUE, PURPLE, ORANGE, TEAL)
    st = ("short", "long", "curly", "bun", "bob")
    poses = (((10, -20, "open"), (10, -20, "open")), ((5, 24, "fist"), (10, -20, "fist")), ((10, -20, "fist"), (5, 24, "fist")))
    for r in range(3):
        y = 178 + r * 140
        for i in range(6 - r % 2):
            x = 75 + i * 130 + (r % 2) * 65
            figure(c, x, y + 118, 250, face="happy" if k % 4 else "surprised", look=.6 if k % 2 else -.6, top=tops[(k * 3) % 7],
                   style=st[(k * 2) % 5], hair=("black", "brown", "blond", "red")[k % 4], skin=SKIN[(k * 3) % 4], arms=poses[k % 3], legs="none")
            k += 1
        c.poly(rect_pts(0, y, 800, y + 26), "#8fa3c4", shade=0)
        c.poly(rect_pts(0, y + 26, 800, y + 50), "#b4c3dc", shade=0, outline=False)
    c.poly(rect_pts(0, 500, 800, 600), "#6cb96f", shade=0, outline=False)
    c.line([(0, 530), (800, 530)], "#ffffff", w=6, smooth=False)
    c.oval(400, 560, 24, 24, "#ffffff", shade=0)
    c.poly(ellipse_pts(400, 560, 10, 10, 5), "#2f2c40", shade=0, outline=False)


def scene_erect(c):
    backdrop(c)
    c.poly(rect_pts(0, 520, 800, 600), "#8fbf7c", shade=0, outline=False)
    c.tube([(400, 530), (400, 90)], 8, 8, "#8a5a3c", shade=0)
    c.poly([(400, 100), (590, 530), (210, 530)], ORANGE, depth=20)
    c.poly([(400, 100), (450, 530), (350, 530)], "#7c3f1d", shade=0)
    c.poly([(400, 100), (450, 530), (500, 530), (412, 126)], YELLOW, shade=0)
    c.poly([(400, 70), (456, 88), (400, 106)], RED, shade=0)
    for s in (-1, 1):
        c.line([(400, 104), (400 + s * 176, 236)], "#7d86a3", w=4, smooth=False)
    figure(c, 130, 560, 390, face="happy", look=.8, top=BLUE, legs="walk", lean=-6, arms=((9, 20, "fist"), (17, -7, "grip")), hair="black", skin=SKIN[2])
    figure(c, 670, 560, 390, face="happy", look=-.8, top=GREEN, style="bun", lean=6, arms=((17, -7, "grip"), (9, 20, "fist")))
    leader(c, [(540, 250), (500, 120)], RED, w=9, head=26)


def scene_flip(c):
    backdrop(c)
    c.oval(500, 160, 86, 27, "#d9903f", angle=-24, shade=0)
    c.oval(498, 152, 82, 22, "#f7c67a", angle=-24, shade=0, outline=False)
    leader(c, [(400, 320), (372, 200), (440, 80), (590, 70), (640, 180), (612, 270)], RED, w=9, head=28)
    c.shape([(380, 350), (640, 350), (612, 396), (408, 396)], "#39405f", shade=0)
    c.oval(510, 350, 132, 20, "#565e82", shade=0)
    c.tube([(390, 364), (272, 376)], 9, 11, "#8a5a3c", shade=0)
    figure(c, 200, 572, 440, face="happy", look=.8, top="#ffffff" if c.theme != "flat" else "#cddcf0", hair="red", bottom="#59607e",
           arms=((9, 20, "fist"), (14, 26, "grip", 0)), after_torso=lambda f: c.rrect(164, 300, 236, 440, RED, r=12, shade=0))
    c.rrect(410, 442, 620, 590, GREY, r=8, shade=0)
    for x in (470, 515, 560):
        c.shape([(x, 402), (x + 13, 428), (x, 444), (x - 13, 428)], ORANGE, shade=0)


def scene_rolling_cooler(c):
    backdrop(c)
    ground(c, 410, 560, 330)
    c.tube([(652, 480), (716, 220), (640, 196)], 9, 9, "#7d86a3", shade=0)
    c.rrect(230, 300, 660, 530, BLUE, r=22, depth=18)
    c.rrect(230, 370, 660, 396, "#ffffff", r=0, shade=0, outline=False)
    c.poly([(222, 300), (650, 300), (600, 150), (190, 150)], "#ffffff" if c.theme == "soft" else "#c5d5ee", shade=0)
    c.poly([(236, 288), (630, 288), (590, 166), (210, 166)], "#e9f0fb", shade=0, outline=False)
    for i in range(9):
        c.rrect(246 + i * 44, 276 - (i % 2) * 10, 290 + i * 44, 320 - (i % 2) * 10, "#bfe3f7", r=8, angle=(i * 23) % 40 - 20, shade=0)
    for x, col in ((310, GREEN), (420, RED), (530, ORANGE)):
        c.rrect(x, 216, x + 46, 306, col, r=10, shade=0)
        c.rrect(x + 12, 188, x + 34, 222, col, r=5, shade=0)
    c.rrect(222, 298, 668, 330, tint(BLUE, .15), r=10, shade=0)
    c.oval(610, 524, 40, 40, "#2f2c40", shade=0)
    c.oval(610, 524, 17, 17, GREY, shade=0, outline=False)
    c.rrect(250, 526, 290, 558, "#2f2c40", r=6, shade=0)
    for a in range(3):
        c.stroke(rot([(400, 460), (490, 460)], 445, 460, a * 60), "#ffffff", w=6)


def scene_quart(c):
    backdrop(c)
    ground(c, 400, 540, 340)
    c.poly([(110, 220), (290, 220), (290, 536), (110, 536)], "#ffffff" if c.theme == "soft" else "#d9e6f7", depth=16)
    c.poly([(110, 220), (290, 220), (262, 140), (138, 140)], BLUE, shade=0)
    c.rrect(138, 112, 262, 146, tint(BLUE, .2), r=5, shade=0)
    c.poly(rect_pts(110, 330, 290, 430), BLUE, shade=0, outline=False)
    c.text((200, 380), "MILK", 46, color="#ffffff")
    c.text((200, 480), "0.95 L", 38, color=NAVY)
    for y in (324, 338):
        c.tube([(336, y), (376, y)], 5, 5, RED, shade=0, outline=False)
    for i in range(4):
        x, y = 470 + (i % 2) * 150, 320 + (i // 2) * 210
        c.stroke(ellipse_pts(x + 48, y - 70, 24, 32, 24, -90, 90), "#a9bbd6", w=11)
        c.poly([(x - 52, y - 130), (x + 52, y - 130), (x + 44, y), (x - 44, y)], "#e8f1fb" if c.theme != "flat" else "#c9daf0", shade=0)
        c.poly([(x - 48, y - 100), (x + 48, y - 100), (x + 41, y - 5), (x - 41, y - 5)], "#ffffff", shade=0, outline=False)
        c.text((x, y - 50), "1/4", 32, color=NAVY)


def scene_fine_sand(c):
    c.poly(rect_pts(0, 0, 800, 330), "#cdeaf7", shade=0, outline=False)
    c.poly(rect_pts(0, 250, 800, 380), "#5fb6d9", shade=0, outline=False)
    c.shape([(-60, 390), (200, 350), (460, 372), (860, 340), (860, 700), (-60, 700)], "#f3d7a0", shade=0, outline=False)
    c.shape([(250, 560), (340, 500), (400, 448), (460, 500), (560, 560), (400, 584)], "#e2ba74", shade=0)
    c.poly([(388, 170), (414, 170), (418, 470), (382, 470)], "#ecc988", shade=0, outline=False)
    import random
    random.seed(4)
    for _ in range(420):
        x = random.gauss(400, 9 + 26 * random.random())
        y = random.uniform(190, 480)
        c.oval(x, y, 1.7, 1.7, "#c99a4e", shade=0, outline=False)
    for _ in range(260):
        c.oval(random.uniform(0, 800), random.uniform(400, 596), 1.6, 1.6, "#d0a45c", shade=0, outline=False)
    hand(c, 460, 120, 20, 148, "fist", SKIN[1], side=1)
    c.tube([(640, 10), (466, 116)], 46, 40, RED, shade=0)
    badge(c, 660, 420, 104, "#fdf6e6")
    for _ in range(150):
        a, r = random.uniform(0, 6.28), 78 * math.sqrt(random.random())
        c.oval(660 + r * math.cos(a), 420 + r * math.sin(a), 4, 4, random.choice(("#e2ba74", "#c99a4e", "#f0cf92")), shade=0, outline=False)


def scene_telescoping_handle(c):
    backdrop(c)
    ground(c, 400, 562, 340)
    for x, H_ in ((170, 0), (400, 90), (630, 190)):
        top = 340 - 30 - H_
        for s in (-1, 1):
            if H_ > 90:
                c.tube([(x + s * 34, top), (x + s * 34, 340)], 5, 5, "#aab3cc", shade=0)
                c.tube([(x + s * 34, 235), (x + s * 34, 340)], 8, 8, "#7d86a3", shade=0)
            else:
                c.tube([(x + s * 34, top), (x + s * 34, 340)], 6, 6, "#aab3cc" if H_ else "#7d86a3", shade=0)
        c.rrect(x - 48, top - 14, x + 48, top + 12, "#2f2c40", r=12, shade=0)
        c.rrect(x - 84, 336, x + 84, 540, ORANGE, r=20, depth=14)
        for d in (-44, 0, 44):
            c.tube([(x + d, 364), (x + d, 512)], 4, 4, tint(ORANGE, .2), shade=0, outline=False)
        for s in (-1, 1):
            c.oval(x + s * 56, 548, 15, 15, "#2f2c40", shade=0)
    leader(c, [(262, 300), (262, 220)], RED, w=9, head=26)
    leader(c, [(498, 260), (498, 130)], RED, w=9, head=26)


def scene_steep(c):
    c.poly(rect_pts(0, 0, 800, 600), "#d8ebf8", shade=0, outline=False)
    c.poly([(60, 600), (700, 60), (800, 60), (800, 600)], "#6fae78", shade=0)
    c.poly([(60, 600), (700, 60), (752, 60), (150, 600)], "#6b7088", shade=0)
    for t in (.12, .3, .48, .66, .84):
        a, b = lerp((106, 600), (727, 60), t), lerp((106, 600), (727, 60), t + .07)
        c.stroke([a, b], "#ffffff", w=6)
    # người đạp xe leo dốc, xoay theo độ dốc
    A = -40
    ox, oy = 392, 340
    R = lambda pts: rot([(ox + x, oy + y) for x, y in pts], ox, oy, A)
    w1, w2, bb, seat, bar = R([(-62, -34), (62, -34), (-6, -34), (-26, -92), (46, -98)])
    for p in (w1, w2):
        c.stroke(ellipse_pts(*p, 32, 32), "#2f2c40", w=7, closed=True)
    for p, q in ((w1, bb), (w1, seat), (bb, seat), (bb, bar), (seat, bar), (bar, w2)):
        c.stroke([p, q], RED, w=7)
    hip, knee, foot, sh, hd, hn = R([(-26, -104), (16, -88), (2, -30), (22, -172), (44, -204), (50, -104)])
    c.tube([hip, knee, foot], 13, 9, NAVY, shade=0)
    c.tube([hip, sh], 18, 20, YELLOW, shade=0)
    c.tube([sh, lerp(lerp(sh, hn, .5), hip, .15), hn], 10, 7, SKIN[0], shade=0)
    head(c, *hd, 3.1, SKIN[0], "brown", "short", "pain", .8)
    c.poly(ellipse_pts(hd[0], hd[1] - 12, 27, 24, 24, 180, 360), BLUE, shade=0)
    for x, y in ((hd[0] - 40, hd[1] - 10), (hd[0] - 50, hd[1] + 18)):
        c.oval(x, y, 5, 9, "#5b9fd0", shade=0)
    c.tube([(120, 420), (120, 250)], 6, 6, "#7d86a3", shade=0)
    c.poly([(120, 90), (220, 262), (20, 262)], RED, shade=0)
    c.poly([(120, 126), (190, 246), (50, 246)], "#ffffff", shade=0, outline=False)
    c.poly([(76, 238), (160, 238), (160, 194)], "#2f2c40", shade=0, outline=False)


def scene_anthology(c):
    backdrop(c)
    ground(c, 400, 545, 330)
    c.poly([(400, 400), (120, 360), (120, 510), (400, 545)], RED, shade=0)
    c.poly([(400, 400), (680, 360), (680, 510), (400, 545)], RED, shade=0)
    for s in (-1, 1):
        c.shape([(400, 392), (400 + s * 90, 356), (400 + s * 262, 352), (400 + s * 262, 494), (400 + s * 90, 494), (400, 530)],
                "#fff8ea", smooth=False, shade=0)
        for i in range(5):
            y = 384 + i * 23
            c.line([(400 + s * 40, y + 14), (400 + s * 100, y), (400 + s * 236, y - 4)], "#cfc2a6", w=3.4)
    c.line([(400, 396), (400, 530)], "#cfc2a6", w=4, smooth=False)
    # nhiều tác phẩm bay vào một cuốn
    for x, y, a, col in ((150, 170, -16, BLUE), (285, 105, -6, GREEN), (400, 160, 0, YELLOW), (515, 105, 6, PURPLE), (650, 170, 16, ORANGE)):
        sheet(c, x, y, 104, 134, a, lines=5, head_=col)
        leader(c, [lerp((x, y), (400, 390), .36), lerp((x, y), (400, 390), .66)], col, w=6, head=20)


def scene_solar_shades(c):
    c.poly(rect_pts(0, 0, 800, 600), "#f1e6d6", shade=0, outline=False)
    c.poly(rect_pts(0, 500, 800, 600), "#c99b6b", shade=0, outline=False)
    c.rrect(120, 40, 680, 440, "#ffffff", r=6, shade=0)
    c.poly(rect_pts(140, 60, 660, 420), "#a9d8f5", shade=0, outline=False)
    c.oval(530, 150, 52, 52, YELLOW, shade=0, outline=False)
    marks(c, 530, 150, 0, 66, 88, n=12, spread=30, color=YELLOW, w=5)
    c.shape(None, "#7fbf86", shade=0, outline=False, m=ImageChops.multiply(
        c.mask([(100, 380), (300, 330), (480, 372), (700, 340), (740, 460), (60, 460)]), c.mask(rect_pts(140, 60, 660, 420), False)))
    m = c.mask(rect_pts(132, 56, 668, 318), False)  # rèm lưới bán trong suốt
    c.im.paste((120, 104, 88), None, m.point(lambda v: int(v * .55)))
    for x in range(140, 668, 12):
        c.line([(x, 58), (x, 316)], "#a08e7c", w=1, smooth=False)
    for y in range(62, 316, 12):
        c.line([(134, y), (666, y)], "#a08e7c", w=1, smooth=False)
    c.rrect(120, 34, 680, 66, "#6b5a4c", r=10, shade=0)
    c.rrect(126, 308, 674, 328, "#6b5a4c", r=6, shade=0)
    c.line([(690, 60), (690, 380)], "#8a7a6b", w=4, smooth=False)
    c.oval(690, 386, 7, 11, "#6b5a4c", shade=0)
    c.rrect(200, 470, 600, 540, TEAL, r=22, shade=0)
    c.rrect(230, 420, 570, 490, tint(TEAL, .1), r=22, shade=0)
    for x in (176, 584):
        c.rrect(x, 440, x + 44, 548, tint(TEAL, .18), r=18, shade=0)


def scene_riverbanks(c):
    c.poly(rect_pts(0, 0, 800, 220), "#cfe9f8", shade=0, outline=False)
    c.shape([(-60, 200), (140, 120), (320, 190), (520, 110), (860, 200), (860, 300), (-60, 300)], "#a9cfae", shade=0, outline=False)
    c.poly(rect_pts(0, 210, 800, 600), "#7fc07f", shade=0, outline=False)
    L = catmull([(385, 210), (330, 270), (360, 340), (250, 430), (170, 620)], closed=False)
    Rr = catmull([(415, 210), (410, 270), (490, 340), (520, 430), (650, 620)], closed=False)
    grow = lambda p, s: [(x + s * (4 + (y - 210) * .13), y) for x, y in p]
    c.poly(grow(L, -1) + grow(Rr, 1)[::-1], "#d9b27a", shade=0)
    c.poly(L + Rr[::-1], "#5bb0de", shade=0, outline=False)
    for x, y, w in ((380, 290, 30), (400, 370, 54), (330, 440, 70), (440, 480, 80), (330, 550, 100)):
        c.tube([(x, y), (x + w, y)], 3, 3, "#c4e6f8", shade=0, outline=False)
    for x, y, h in ((90, 330, 170), (200, 280, 110), (620, 290, 130), (730, 370, 190)):
        bush_tree(c, x, y, h, GREEN if x != 200 else "#3f9d63")
    leader(c, [(70, 420), (195, 452)], RED, w=10, head=28)
    leader(c, [(750, 450), (612, 474)], RED, w=10, head=28)


def scene_radiology(c):
    backdrop(c)
    c.rrect(330, 50, 750, 500, "#2b3357", r=18, shade=0)
    c.rrect(350, 70, 730, 480, "#141a35", r=10, shade=0, outline=False)
    B = "#bcd3f2"
    c.tube([(540, 96), (540, 460)], 11, 11, B, shade=0, outline=False)
    for i in range(12):
        c.line([(528, 110 + i * 30), (552, 110 + i * 30)], "#5b719c", w=3, smooth=False)
    for s in (-1, 1):
        c.tube([(540 + s * 14, 128), (540 + s * 130, 112)], 7, 6, B, shade=0, outline=False)
        for i in range(6):
            w, y = 92 + i * 7, 150 + i * 42
            c.stroke([(540 + s * 12, y), (540 + s * w * .7, y - 12), (540 + s * w, y + 22), (540 + s * w * .72, y + 50)], "#9db8de", w=10,
                     smooth=True)
    c.shape([(560, 270), (610, 290), (620, 350), (580, 372), (548, 330)], "#6f88b8", shade=0, outline=False)
    ground(c, 170, 572, 130)
    figure(c, 160, 566, 450, face="smile", look=.8, coat="#ffffff", top=TEAL, glasses=True, hair="black", badge_=RED,
           arms=((6, 25, "fist"), (24, -7, "point")))
    c.stroke(ellipse_pts(590, 320, 58, 58), RED, w=6, closed=True)


def scene_cardiology(c):
    backdrop(c)
    c.shape([(540, 440), (400, 300), (390, 190), (460, 140), (540, 200), (620, 140), (690, 190), (680, 300)], RED, depth=26)
    c.stroke([(330, 290), (440, 290), (466, 240), (504, 350), (542, 210), (580, 330), (604, 290), (750, 290)], "#ffffff", w=9)
    c.stroke([(330, 290), (418, 290)], NAVY, w=9)
    c.stroke([(664, 290), (770, 290)], NAVY, w=9)
    ground(c, 180, 572, 130)
    f = figure(c, 170, 566, 450, face="smile", look=.8, coat="#ffffff", top=BLUE, style="bob", hair="brown", badge_=RED,
               arms=((6, 25, "fist"), (22, 6, "grip")))
    x, y = f["hands"][1]
    c.stroke([(146, 226), (150, 300), (230, 330), (x - 10, y + 40), (x + 6, y + 4)], NAVY, w=7, smooth=True)
    c.stroke([(196, 226), (190, 290), (160, 304)], NAVY, w=7, smooth=True)
    c.tube([(x, y), (x + 60, y + 14)], 6, 6, GREY, shade=0)
    c.oval(x + 66, y + 14, 14, 24, NAVY, shade=0)


def scene_orthopedics(c):
    backdrop(c)
    ground(c, 400, 562, 350)
    c.rrect(300, 420, 760, 460, "#b9d4f0", r=14, shade=0)
    c.poly(rect_pts(320, 456, 740, 476), "#7d86a3", shade=0)
    for x in (344, 716):
        c.tube([(x, 470), (x, 556)], 8, 8, "#7d86a3", shade=0)
    c.tube([(660, 404), (520, 404)], 22, 18, NAVY, shade=0)
    figure(c, 672, 612, 440, face="smile", look=-.8, top=ORANGE, skin=SKIN[2], hair="black", style="curly", arms=((9, 20, "fist"), (6, 21, "open")), legs="none")
    c.tube([(664, 402), (520, 396)], 25, 22, NAVY, shade=0)
    white = "#ffffff" if c.theme == "soft" else "#f7f9fe"
    c.tube([(540, 394), (372, 384), (360, 336)], 27, 23, white, shade=0)
    c.stroke([(540, 367), (384, 358)], GREY, w=3)
    c.stroke([(540, 421), (366, 410), (340, 384), (337, 336)], GREY, w=3)
    for x in (420, 460, 500):
        c.stroke([(x, 362), (x - 10, 412)], GREY, w=3)
    c.tube([(358, 330), (356, 318)], 15, 12, SKIN[2], shade=0)
    figure(c, 160, 560, 440, face="smile", look=.8, coat="#ffffff", top=GREEN, style="bun", hair="blond", badge_=RED, arms=((6, 25, "fist"), (22, 11, "open")))
    badge(c, 420, 150, 108, "#e3effc", BLUE)
    for a in (45,):  # xương
        p, q = (375, 195), (465, 105)
        c.shape(None, "#ffffff", m=union(c.tube_mask([p, q], 13, 13), *[c.tube_mask([(x, y), (x + 1, y)], 18, 18) for x, y in
                ((362, 190), (380, 208), (460, 92), (478, 110))]), shade=0)
        c.stroke([(414, 134), (426, 146), (416, 156), (430, 168)], RED, w=5)


# Bối cảnh cho theme story (mặc định "room")
SET = {k: s for s, ks in {
    "studio": "indentation offset be-lined-with cellular abrasive paste-wax",
    "snow": "momentum",
    "kitchen": "harsh flip quart",
    "street": "valet valet-parking-station unless-otherwise outpatient",
    "park": "alike competitive-edge united overarching erect rolling-cooler ecological",
    "office": "on-track-to-surpass drawback past-the-deadline measurable-goal metrics interdepartmental telescoping-handle",
    "warehouse": "heavy-duty",
    "clinic": "radiology cardiology orthopedics"}.items() for k in ks.split()}


def render(job):
    slug, assets, tmp, theme = job
    c = Toon(theme)
    c.setting = SET.get(slug, "room")
    globals()["scene_" + slug.replace("-", "_")](c)
    c.finish(f"{assets}/vocabulary-{slug}.webp", preview_dir=tmp)
    return slug


if __name__ == "__main__":
    a = sys.argv[1:]
    theme = "flat"
    if "--theme" in a:
        i = a.index("--theme")
        theme = a[i + 1]
        del a[i:i + 2]
    slugs = a[2:] or [k[6:].replace("_", "-") for k in list(globals()) if k.startswith("scene_")]
    with Pool() as p:
        for s in p.imap_unordered(render, [(s, a[0], a[1], theme) for s in slugs]):
            print(s)
