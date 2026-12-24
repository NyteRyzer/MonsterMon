"""Remastered designs, part 4: crows, pumpkins, spiders, slime, golem, nightmare, foxes."""
import math
from creatures import *


@design("Crowling")
def crowling(c):
    c.poly([(40, 36), (58, 44), (60, 52), (44, 46)], B)                         # tail feathers
    with c.group():
        c.ell(34, 38, 13, 11, B)
        c.ell(24, 24, 9, 8, B)
    c.poly([(16, 22), (4, 27), (16, 28)], Xl)                                   # beak
    c.line(6, 27, 15, 26, Xd)
    c.poly([(28, 34), (50, 32), (54, 42), (34, 46)], Bd)                          # folded wing
    for y in (36, 39, 42):
        c.line(34, y, 50, y - 1, O)
    c.cap(30, 48, 28, 58, 1.2, 1, Xd); c.cap(38, 48, 40, 58, 1.2, 1, Xd)
    c.line(25, 58, 31, 58, Xd); c.line(37, 58, 43, 58, Xd)
    c.eye(20, 21, w=3, h=3)
    c.ell(14, 50, 3, 3, G, sep=False); c.ell(14, 50, 1.4, 1.4, H, sep=False)       # shiny trinket
    c.line(17, 47, 24, 40, Xd)


@design("Murdercrow", rim=True)
def murdercrow(c):
    # a crow lord wrapped in its own flock
    for x, y, s in ((8, 10, 1), (54, 8, -1), (4, 40, 1), (58, 38, -1), (14, 56, 1)):
        c.poly([(x, y), (x + 6 * s, y - 3), (x + 4 * s, y + 1), (x + 8 * s, y + 3), (x, y + 2)], Bd)
        c.px(x + 2 * s, y, E)
    c.wing(24, 26, [(4, 12), (2, 28), (8, 42), (18, 46)], B, bone=Bd)
    c.mirror()
    with c.group():
        c.ell(32, 38, 11, 15, B)
        c.ell(32, 20, 9, 9, B)
    c.poly([(28, 22), (36, 22), (32, 34)], Xl)
    c.line(32, 24, 32, 33, Xd)
    for i in range(5):
        c.poly([(24 + i * 4, 14), (26 + i * 4, 4 + abs(i - 2) * 2), (28 + i * 4, 14)], Bd)   # crest
    c.eye(26, 18, w=3, h=3, slit=True)
    c.eye(35, 18, w=3, h=3, slit=True)
    for y in (40, 45, 50):
        c.line(26, y, 32, y + 2, O); c.line(38, y, 32, y + 2, O)
    c.cap(28, 52, 26, 62, 1.4, 1, Xd); c.cap(36, 52, 38, 62, 1.4, 1, Xd)


@design("Pumpkit", rim=True)
def pumpkit(c):
    c.curve([(32, 18), (34, 10), (40, 6)], 2.2, 1.4, X)                          # stem
    c.ell(42, 8, 5, 2.5, X, rot=-0.4)
    with c.group():
        for x, w in ((18, 10), (46, 10), (26, 11), (38, 11), (32, 11)):
            c.ell(x, 38, w, 18, A)
    for x in (22, 30, 34, 42):
        c.line(x, 22, x, 54, Ad)
    c.poly([(20, 32), (28, 32), (24, 26)], G, sep=False)                         # carved face, lit
    c.poly([(36, 32), (44, 32), (40, 26)], G, sep=False)
    c.poly([(18, 40), (46, 40), (42, 48), (38, 44), (34, 48), (30, 44), (26, 48), (22, 44)], G, sep=False)
    c.poly([(21, 30), (27, 30), (24, 27)], H, sep=False)
    c.poly([(37, 30), (43, 30), (40, 27)], H, sep=False)
    c.curve([(12, 50), (6, 56), (10, 60)], 1.6, 1, X)                           # little vine feet
    c.curve([(52, 50), (58, 56), (54, 60)], 1.6, 1, X)


@design("Jacklord")
def jacklord(c):
    # scarecrow king: jack-o-lantern head, tattered coat, scythe, crows on its arms
    c.cap(56, 4, 50, 62, 1.6, 1.6, Xd)                                         # scythe handle
    c.curve([(56, 4), (46, 0), (36, 6)], 2.5, 0.6, Xl)                          # blade
    c.cap(4, 26, 60, 26, 2, 2, Xd)                                               # cross-beam arms
    with c.group():
        c.poly([(18, 26), (46, 26), (52, 60), (44, 54), (40, 62), (32, 54), (24, 62), (20, 54), (12, 60)], B)
    c.poly([(14, 24), (4, 30), (8, 34), (18, 32)], B)
    c.poly([(50, 24), (60, 30), (56, 34), (46, 32)], B)
    for x, y in ((6, 34), (8, 38), (56, 34), (58, 38)):
        c.line(x, y, x + (2 if x < 32 else -2), y + 4, X)                         # straw tufts
    c.rect(22, 40, 42, 43, A, sep=False)                                         # belt
    with c.group():
        for x, w in ((26, 8), (38, 8), (32, 9)):
            c.ell(x, 16, w, 10, A)
    c.poly([(26, 15), (30, 15), (28, 11)], G, sep=False)
    c.poly([(34, 15), (38, 15), (36, 11)], G, sep=False)
    c.poly([(22, 19), (42, 19), (38, 24), (26, 24)], G, sep=False)
    for x in range(24, 41, 4):
        c.poly([(x, 19), (x + 2, 21), (x + 4, 19)], Ad, sep=False)
    c.poly([(18, 9), (46, 9), (40, 2), (32, -2), (24, 2)], Bd)                    # crown of thorns
    for x in range(20, 46, 5):
        c.poly([(x, 4), (x + 2, -2), (x + 4, 4)], Bd)


@design("Spidrot")
def spidrot(c):
    for k in range(4):
        a = -0.4 + k * 0.42
        x1, y1 = 32 - math.cos(a) * 18, 34 - math.sin(a) * 18
        c.curve([(28, 36), (x1, y1 - 8), (x1 - 6, y1 + 18)], 1.8, 1, Xl)
    c.mirror()
    with c.group():
        c.ell(32, 30, 11, 10, B)
        c.ell(32, 44, 9, 8, B)
    c.poly([(26, 24), (32, 32), (38, 24), (32, 28)], A, sep=False)              # hourglass
    for y in (26, 30, 34):
        c.line(24, y, 40, y, Xl)                                                 # bone ribs
    for x, y in ((28, 42), (32, 41), (36, 42), (30, 46), (34, 46)):
        c.eye(x - 1, y - 1, w=2, h=2, shine=False)
    c.line(27, 50, 26, 54, W); c.line(37, 50, 38, 54, W)
    for k in range(5):                                                         # cobweb strands
        c.line(32, 20, 8 + k * 12, 0, Xl)


@design("Widoweb", rim=True)
def widoweb(c):
    # a giant widow hanging in a web of curses
    for k in range(8):
        a = k * math.pi / 4
        c.line(32, 30, 32 + math.cos(a) * 34, 30 + math.sin(a) * 34, Xl)
    for r in (10, 18, 26):
        for k in range(16):
            a0, a1 = k * math.pi / 8, (k + 1) * math.pi / 8
            c.line(32 + math.cos(a0) * r, 30 + math.sin(a0) * r, 32 + math.cos(a1) * r, 30 + math.sin(a1) * r, Xl)
    for k in range(4):
        a = -0.6 + k * 0.5
        x1, y1 = 32 - math.cos(a) * 22, 30 - math.sin(a) * 22
        c.curve([(28, 30), (x1, y1 - 10), (x1 - 8, y1 + 16)], 2.2, 1, B)
    c.mirror()
    with c.group():
        c.ell(32, 22, 9, 8, B)
        c.ell(32, 40, 13, 14, B)
    c.poly([(26, 34), (38, 34), (32, 40), (38, 46), (26, 46), (32, 40)], A, sep=False)
    for x, y in ((27, 19), (31, 18), (35, 19), (29, 22), (34, 22)):
        c.eye(x, y, w=2, h=2, shine=False)
    c.line(28, 28, 27, 32, G); c.line(36, 28, 37, 32, G)


@design("Slimooze", rim=True)
def slimooze(c):
    c.ell(32, 58, 24, 5, B)
    with c.group():
        c.poly([(10, 58), (12, 36), (20, 22), (32, 16), (44, 22), (52, 36), (54, 58)], B)
    c.ell(24, 26, 5, 4, Xl, sep=False)
    c.ell(22, 24, 2, 1.5, H, sep=False)
    for x, y, r in ((20, 46, 3), (42, 42, 4), (34, 52, 2.5)):
        c.ell(x, y, r, r, Bd, sep=False)                                         # things it absorbed
    c.ell(42, 42, 2, 2.5, Xl, sep=False)
    c.px(20, 46, Xl)
    c.eye(24, 32, w=5, h=6)
    c.eye(36, 32, w=5, h=6)
    c.poly([(26, 42), (38, 42), (35, 46), (29, 46)], K, sep=False)
    for x in (12, 50):
        c.cap(x, 40, x + (-4 if x < 32 else 4), 50, 2, 1.4, B)


@design("Kapplet")
def kapplet(c):
    c.ell(46, 42, 12, 14, A)                                                    # shell
    for y in (34, 42, 50):
        c.line(38, y, 56, y, Ad)
    with c.group():
        c.ell(30, 42, 11, 13, B)
        c.ell(26, 22, 12, 11, B)
    c.ell(30, 46, 7, 8, Xl, sep=False)
    c.ell(26, 12, 10, 3, Al)                                                    # the water dish
    c.ell(26, 11, 8, 1.6, G, sep=False)
    c.poly([(14, 24), (6, 26), (14, 29)], Xl)                                   # beak
    c.eye(18, 19, w=4, h=4)
    c.eye(29, 19, w=4, h=4)
    c.cap(20, 38, 10, 44, 2.5, 2, B); c.cap(10, 44, 8, 40, 1.6, 1.2, B)           # bowing hand
    c.cap(26, 54, 24, 61, 3, 2.5, B); c.cap(36, 54, 38, 61, 3, 2.5, B)


@design("Golemite")
def golemite(c):
    # a walking castle wall: brickwork body, rune heart, battlement head
    with c.group():
        c.rect(14, 18, 50, 50, B)
    for y in range(20, 50, 6):
        c.line(14, y, 50, y, Bd)
        for x in range(14 + (y // 6 % 2) * 4, 50, 8):
            c.line(x, y, x, y + 6, Bd)
    c.rect(18, 4, 46, 18, B)
    for x in range(18, 46, 8):
        c.rect(x, 0, x + 5, 5, B)
    c.cap(14, 24, 4, 48, 6, 5, B)
    c.cap(50, 24, 60, 48, 6, 5, B)
    c.rect(18, 48, 28, 62, Bd); c.rect(36, 48, 46, 62, Bd)
    for x, y in ((8, 30), (54, 36), (40, 22), (20, 42)):
        c.ell(x, y, 3, 1.6, X, sep=False)
    c.ell(32, 34, 6, 6, K, sep=False)
    c.ell(32, 34, 4, 4, G, sep=False)
    c.poly([(32, 30), (35, 34), (32, 38), (29, 34)], H, sep=False)
    c.rect(22, 10, 28, 13, E, sep=False); c.rect(36, 10, 42, 13, E, sep=False)


@design("Dreadmare", rim=True)
def dreadmare(c):
    # a nightmare horse rearing, mane and tail of black fire
    for k in range(5):
        c.flame(24 + k * 5, 14 + k * 3, 14, 5, mat=A, core=Al, lean=6)
    c.curve([(52, 34), (60, 30), (62, 44), (58, 54)], 5, 1.5, A)
    with c.group():
        c.ell(40, 36, 15, 10, B, rot=-0.3)
        c.curve([(30, 30), (22, 18), (14, 12)], 6, 5, B)
        c.poly([(16, 6), (6, 16), (2, 22), (8, 24), (18, 16)], B)
    c.cap(26, 40, 16, 50, 3, 2.4, B); c.cap(16, 50, 12, 42, 2.4, 2, B)          # rearing forelegs
    c.cap(30, 42, 24, 52, 3, 2.4, Bd)
    c.cap(48, 42, 50, 62, 3.5, 2.6, B); c.cap(40, 44, 38, 62, 3.2, 2.4, Bd)
    for x, y in ((10, 42), (22, 52), (48, 62), (36, 62)):
        c.rect(x, y - 1, x + 5, y + 1, G, sep=False)                             # burning hooves
    c.eye(10, 12, w=3, h=2, mat=E, slit=True)
    c.ell(4, 20, 1, 1, K, sep=False)


@design("Foxfire", rim=True)
def foxfire(c):
    for k, a in enumerate((-0.6, -0.2)):
        c.curve([(40, 46), (54, 40 - k * 8), (58, 22 - k * 10), (50, 12 - k * 6)], 4.5, 2, B)
        c.curve([(56, 26 - k * 10), (52, 14 - k * 6)], 2.4, 1, Xl, sep=False)
    with c.group():
        c.ell(36, 46, 12, 10, B)
        c.ell(24, 30, 10, 9, B)
        c.poly([(16, 30), (6, 36), (16, 38)], B)
    c.poly([(18, 24), (14, 8), (24, 20)], B)
    c.poly([(28, 22), (32, 8), (34, 24)], B)
    c.poly([(19, 22), (16, 12), (22, 20)], K, sep=False)
    c.ell(14, 36, 6, 3, Xl, sep=False)
    c.ell(36, 50, 7, 5, Xl, sep=False)
    c.ell(6, 36, 1.4, 1, K, sep=False)
    c.eye(18, 27, w=4, h=2, slit=True)
    c.cap(28, 52, 26, 61, 2.6, 2, B); c.cap(44, 52, 46, 61, 2.6, 2, B)
    c.flame(8, 56, 12, 4, mat=G, core=H)                                         # blue lantern flames
    c.flame(58, 60, 10, 3.5, mat=G, core=H)


@design("Kyubi", rim=True)
def kyubi(c):
    # nine tails fanned like a halo behind a seated sage-fox
    for k in range(9):
        a = math.pi * (1.05 + k * 0.1125)
        x1, y1 = 32 + math.cos(a) * 30, 38 + math.sin(a) * 34
        c.curve([(32, 44), ((32 + x1) / 2 + math.sin(a) * 4, (38 + y1) / 2), (x1, y1)], 4, 2.5, B)
        c.ell(x1, y1, 3, 3, Xl, sep=False)
    with c.group():
        c.ell(32, 46, 11, 13, B)
        c.ell(32, 26, 10, 9, B)
    c.poly([(24, 22), (20, 8), (30, 18)], B); c.poly([(40, 22), (44, 8), (34, 18)], B)
    c.ell(32, 30, 5, 4, Xl, sep=False)
    c.ell(32, 48, 7, 9, Xl, sep=False)
    c.eye(25, 23, w=4, h=2, mat=E, slit=True)
    c.eye(35, 23, w=4, h=2, mat=E, slit=True)
    c.poly([(30, 15), (34, 15), (32, 19)], G, sep=False)                          # third-eye mark
    c.ell(32, 29, 1.4, 1, K, sep=False)
    for x, y in ((10, 56), (54, 56)):
        c.flame(x, y, 10, 3.5, mat=G, core=H)
