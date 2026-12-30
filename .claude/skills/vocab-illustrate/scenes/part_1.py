"""Cảnh vẽ cho Part 1/assets (1 cảnh)."""
from common import *


# reposition = đặt lại vị trí
@s("Part 1/assets/vocabulary-reposition.webp")
def _(c):
    room(c, "#eaf3ee")
    window(c, 400, 160, 200, 180)
    [seg(c, x0, y0, x1, y1, "#9a7a5a", 6) for x0, y0, x1, y1 in [(50 + i * 34, 390, 70 + i * 34, 390) for i in range(7)] + [(50 + i * 34, 560, 70 + i * 34, 560) for i in range(7)] + [(48, 400 + i * 34, 48, 420 + i * 34) for i in range(5)] + [(282, 400 + i * 34, 282, 420 + i * 34) for i in range(5)]]
    sofa(c, 562, 560, 290, BLUE)
    curve(c, (150, 350), (590, 412), -240, ORANGE, 13, 38)
    f = who(c, "bo", 366, 590, 380, (24, 22, "open"), (17, 33, "open"), "happy", look=.8, legs="walk", lean=14)
    drops(c, f, -1)
    g = who(c, "cy", 714, 590, 370, (8, 28, "open"), "hip", "happy", look=-.8)
