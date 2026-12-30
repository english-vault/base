"""Cảnh vẽ cho Part 2/assets (3 cảnh)."""
from common import *


# Yes, it was a lot = Nhiều quá, quá nhiều việc
@s("Part 2/assets/vocabulary-yes-it-was-a-lot.webp")
def _(c):
    room(c, "#eef0f8")
    [box(c, 110 + (i % 3) * 120, 575 - (i // 3) * 104, 116, 100) for i in range(9)]
    [box(c, 170 + i * 120, 575 - 312, 110, 90) for i in range(2)]
    box(c, 560, 575, 150, 104)
    f = who(c, "bo", 560, 590, 420, "head", "down", "tired", look=.4, legs="sit")
    drops(c, f)
    drops(c, f, -1)
    say(c, 660, 90, 200, 110, (600, 210), "Phew...", size=44, ink=NAVY)
    bottle(c, 720, 580, 90, "#c9e6f5", BLUE)


# in place = đúng vị trí; sẵn sàng, đã được thiết lập
@s("Part 2/assets/vocabulary-in-place.webp")
def _(c):
    full(c, "#e4f1fb")
    S = 116
    for j in (2, 1, 0):
        for i in (3, 2, 1, 0):
            puzzle(c, 226 + i * S, 170 + j * S, S, ORANGE if (i, j) == (2, 1) else (BLUE, "#8fb4ee")[(i + j) % 2], (0, 1 if i < 3 else 0, 1 if j < 2 else 0, 0))
    hand(c, 226 + 2 * S + 60, 170 + S + 50, 12, 220, "point", SKIN[0])
    c.tube([(790, 620), (570, 380)], 60, 38, NAVY, **F)
    marks(c, 226 + 2 * S, 170 + S, -90, 84, 110, 5, 24, YELLOW, 8)
    okc(c, 130, 90, 46)


# in place of = thay vì, thay cho
@s("Part 2/assets/vocabulary-in-place-of.webp")
def _(c):
    full(c, "#8fcf8a")
    [c.poly(rect_pts(i * 160, -5, i * 160 + 80, 605), "#a3d99c", **F) for i in range(6)]
    seg(c, -5, 420, 805, 420, WHITE, 8)
    f = who(c, "gus", 400, 585, 400, "down", (3, -23, "grip"), "neutral", look=.3, role="referee")
    c.rrect(330, 50, 550, 150, DARK, r=12, **F)
    c.text((385, 101), "7", 64, color="#ff6b5c")
    c.text((490, 101), "10", 64, color="#62e08a")
    seg(c, 440, 64, 440, 136, "#565370", 4)
    who(c, "leo", 160, 585, 380, "down", "head", "tired", look=-.9, legs="walk", top=RED, sleeves="short")
    c.text((160, 385), "7", 40, color=WHITE)
    leader(c, [(110, 150), (50, 150)], RED, w=13, head=36)
    who(c, "jo", 650, 585, 380, (15, 6, "fist"), "down", "happy", look=-.9, legs="run", top=RED, sleeves="short")
    c.text((646, 385), "10", 36, color=WHITE)
    leader(c, [(760, 150), (660, 150)], GREEN, w=13, head=36)
