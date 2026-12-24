"""Remastered designs, part 3: Cerberus, neon ghost, cryptids, light sprites, legends."""
import math
from creatures import *


@design("Cerberus")
def cerberus(c):
    # the gatekeeper: three snarling heads, molten collar, hellfire mane
    c.flame(10, 30, 22, 7, lean=-4)
    c.flame(54, 30, 22, 7, lean=4)
    c.flame(32, 22, 20, 8)
    with c.group():
        c.poly([(10, 36), (54, 36), (56, 54), (8, 54)], B)
    c.cap(14, 50, 12, 62, 5, 4, Bd); c.cap(50, 50, 52, 62, 5, 4, Bd)
    c.cap(26, 50, 26, 62, 4.5, 4, B); c.cap(38, 50, 38, 62, 4.5, 4, B)
    for k, (x, y, d) in enumerate(((13, 34, -1), (32, 28, 0), (51, 34, 1))):
        with c.group():
            c.ell(x, y, 9, 8, B)
            c.poly([(x - 6 + d * 3, y + 2), (x + 6 + d * 3, y + 2), (x + 4 + d * 5, y + 10), (x - 4 + d * 5, y + 10)], B)
        c.poly([(x - 8, y - 2), (x - 9, y - 13), (x - 3, y - 6)], B)
        c.poly([(x + 8, y - 2), (x + 9, y - 13), (x + 3, y - 6)], B)
        c.eye(x - 6 + d, y - 2, w=4, h=2, mat=G, slit=True)
        c.eye(x + 2 + d, y - 2, w=4, h=2, mat=G, slit=True)
        c.mouth(x - 4 + d * 4, x + 5 + d * 4, y + 6, open_=3)
        c.fangs(x - 3 + d * 4, y + 6, n=2, gap=6, length=2)
    c.rect(10, 42, 54, 45, A, sep=False)
    for x in range(12, 54, 5):
        c.poly([(x, 42), (x + 2, 38), (x + 4, 42)], Xl, sep=False)


@design("Glitchost", rim=True)
def glitchost(c):
    with c.group():
        c.ell(32, 26, 16, 16, B)
        c.poly([(16, 28), (48, 28), (46, 56), (40, 50), (34, 60), (28, 50), (22, 58), (18, 48)], B)
    # scanline tears
    for y in (12, 20, 33, 44, 52):
        sh = 4 if y % 3 else -4
        row = [c.m[y][x] for x in range(64)]
        prow = [c.p[y][x] for x in range(64)]
        for x in range(64):
            c.m[y][x] = row[(x - sh) % 64]
            c.p[y][x] = prow[(x - sh) % 64]
    c.rect(22, 20, 29, 27, K, sep=False); c.rect(24, 22, 27, 25, A, sep=False)
    c.rect(35, 20, 42, 27, K, sep=False); c.rect(37, 22, 40, 25, A, sep=False)
    c.rect(26, 33, 38, 35, K, sep=False)
    for y in range(8, 60, 4):
        for x in range(64):
            if c.m[y][x] == B and x % 3 == 0:
                c.m[y][x] = Bl
    for x, y, w in ((4, 10, 6), (52, 16, 8), (6, 40, 5), (54, 46, 6), (10, 58, 8)):
        c.rect(x, y, x + w, y + 2, G, sep=False)
        c.rect(x + 2, y + 3, x + w + 2, y + 4, A, sep=False)


@design("Chupa")
def chupa(c):
    # the goat-sucker: hunched reptile, quills down its spine, a long tongue
    c.curve([(46, 46), (56, 52), (62, 44)], 3, 1, B)
    with c.group():
        c.ell(38, 42, 16, 11, B)
        c.ell(16, 32, 10, 8, B)
        c.poly([(8, 30), (0, 36), (2, 40), (12, 38)], B)
    for i in range(8):
        x = 18 + i * 4.4
        c.poly([(x - 2, 33 + abs(i - 3) * 0.8), (x + 1, 18 + abs(i - 3) * 1.6), (x + 3, 33 + abs(i - 3) * 0.8)], A)
    c.cap(26, 48, 22, 62, 4, 3, Bd); c.cap(48, 48, 52, 62, 4, 3, Bd)
    c.cap(20, 40, 12, 52, 2.6, 2, B)
    for dx in (-2, 0, 2):
        c.line(12 + dx, 52, 11 + dx * 2, 56, Xl)
    c.ell(38, 46, 10, 5, X, sep=False)
    c.eye(10, 28, w=5, h=3, mat=E, slit=True)
    c.mouth(1, 12, 38, open_=2)
    c.curve([(4, 40), (2, 46), (6, 50)], 1, 0.6, A, sep=False)                  # tongue
    c.px(4, 40, W); c.px(8, 40, W)


@design("Wrapling")
def wrapling(c):
    with c.group():
        c.ell(32, 22, 12, 12, X)
        c.poly([(22, 30), (42, 30), (44, 58), (20, 58)], X)
    c.cap(22, 34, 12, 44, 3.5, 3, X)
    c.cap(42, 34, 52, 30, 3.5, 3, X)
    c.cap(26, 56, 24, 62, 4, 3.5, X); c.cap(38, 56, 40, 62, 4, 3.5, X)
    c.curve([(52, 30), (58, 36), (56, 46), (60, 54)], 1.5, 1, Xl)              # unravelling strip
    for y in range(12, 60, 4):                                                  # bandage wraps
        for x in range(64):
            if c.m[y][x] == X and c.p[y][x] > 0:
                c.m[y][x] = Xd
        for x in range(64):
            if c.m[y + 1][x] == X and (x + y) % 9 == 0:
                c.m[y + 1][x] = Xl
    c.ell(27, 21, 4, 3, K, sep=False)
    c.ell(27, 21, 2, 1.5, G, sep=False)
    c.px(26, 20, W)
    c.line(33, 20, 40, 19, Xd, w=2)


@design("Candlewick", rim=True)
def candlewick(c):
    c.ell(32, 59, 18, 4, A)                                                    # wax puddle
    with c.group():
        c.poly([(20, 30), (44, 30), (44, 58), (20, 58)], Xl)
        c.ell(32, 30, 12, 4, Xl)
    for x, l in ((22, 10), (30, 6), (41, 14)):
        c.cap(x, 31, x, 31 + l, 2, 1.6, X)                                      # drips
    c.line(32, 27, 32, 22, O, w=1)
    c.flame(32, 23, 20, 7, mat=G, core=H)
    c.ell(26, 40, 3.5, 4, K, sep=False); c.ell(38, 40, 3.5, 4, K, sep=False)
    c.ell(26, 41, 1.5, 2, G, sep=False); c.ell(38, 41, 1.5, 2, G, sep=False)
    c.ell(32, 50, 3, 3, K, sep=False)
    c.cap(20, 44, 12, 50, 2.5, 2, Xl); c.cap(44, 44, 52, 50, 2.5, 2, Xl)


@design("Halofly", rim=True)
def halofly(c):
    c.ell(32, 10, 9, 3, G); c.ell(32, 10, 6, 1.4, O, sep=False)
    c.ell(18, 24, 12, 7, Xl, rot=-0.5); c.ell(20, 38, 9, 5, Xl, rot=0.4)
    c.mirror()
    with c.group():
        c.ell(32, 24, 7, 7, B)
        c.ell(32, 40, 6, 10, B)
    c.ell(32, 44, 6, 7, G, sep=False)
    c.ell(32, 46, 3, 4, H, sep=False)
    c.horn(29, 18, 24, 10, 2, 1, Bd); c.horn(35, 18, 40, 10, -2, 1, Bd)
    c.eye(27, 22, w=4, h=4, mat=E)
    c.eye(33, 22, w=4, h=4, mat=E)
    for x, y in ((8, 50), (56, 52), (50, 8), (12, 8)):
        c.ell(x, y, 1.5, 1.5, G, sep=False)


@design("Seraphly", rim=True)
def seraphly(c):
    # six wings of living light around a golden body; many-eyed and unblinking
    for a, l in ((-2.5, 30), (-3.0, 26), (-3.5, 20)):
        c.ell(32 + math.cos(a) * l * 0.55, 30 + math.sin(a) * l * 0.55, l * 0.55, 5, Xl, rot=a)
    c.mirror()
    for a, l in ((-2.5, 30), (-3.0, 26), (-3.5, 20)):
        c.ell(32 + math.cos(a) * l * 0.55, 30 + math.sin(a) * l * 0.55, l * 0.4, 2.5, X, rot=a, sep=False)
    c.mirror()
    c.ell(32, 7, 10, 3, G); c.ell(32, 7, 7, 1.4, O, sep=False)
    with c.group():
        c.ell(32, 24, 8, 8, B)
        c.poly([(26, 28), (38, 28), (36, 56), (32, 62), (28, 56)], B)
    for y in (34, 40, 46):
        c.line(27, y, 37, y, Bd)
    c.eye(27, 21, w=4, h=4)
    c.eye(33, 21, w=4, h=4)
    c.eye(30, 14, w=4, h=2, shine=False)
    for x, y in ((16, 20), (48, 20), (14, 40), (50, 40)):
        c.eye(x, y, w=2, h=2, shine=False)


@design("Lochling")
def lochling(c):
    # long-necked lake cryptid rising from the water, a stone in its mouth
    c.poly([(0, 50), (64, 50), (64, 64), (0, 64)], A)
    for x in range(2, 64, 8):
        c.line(x, 52, x + 4, 52, Al)
        c.line(x + 4, 57, x + 8, 57, Ad)
    with c.group():
        c.ell(40, 50, 14, 7, B)
        c.curve([(32, 48), (24, 36), (20, 22), (24, 12)], 6, 4, B)
        c.ell(20, 12, 8, 6, B)
    c.ell(42, 46, 3, 2, Bd); c.ell(52, 48, 2.5, 1.5, Bd)
    for i in range(4):
        c.poly([(27 - i * 1.5, 40 - i * 7), (32 - i * 1.5, 38 - i * 7), (28 - i * 1.5, 36 - i * 7)], X)
    c.ell(22, 36, 4, 8, Bl, sep=False)
    c.eye(18, 9, w=3, h=3)
    c.ell(13, 15, 3, 2, Xl, sep=False)                                          # skipping stone
    c.line(12, 12, 14, 12, K)
    c.poly([(0, 50), (64, 50), (64, 52), (0, 52)], Al, sep=False)


@design("Wendigo")
def wendigo(c):
    # skeletal, antlered, impossibly thin; the skull face glows with cold
    c.horn(26, 10, 6, 0, 6, 2, Xl)
    c.horn(16, 6, 10, -2, -3, 1.2, Xl)
    c.horn(12, 6, 2, 12, 2, 1.2, Xl)
    c.mirror()
    with c.group():
        c.poly([(24, 18), (40, 18), (38, 40), (26, 40)], B)
        c.cap(32, 20, 32, 40, 6, 4, B)
    c.cap(25, 22, 12, 42, 2.2, 1.6, B); c.cap(12, 42, 8, 56, 1.6, 1.2, B)
    c.cap(39, 22, 52, 42, 2.2, 1.6, B); c.cap(52, 42, 56, 56, 1.6, 1.2, B)
    for x in (6, 8, 10):
        c.line(x, 56, x - 1, 61, Xl)
    for x in (54, 56, 58):
        c.line(x, 56, x + 1, 61, Xl)
    c.cap(28, 40, 26, 62, 2.4, 1.8, B); c.cap(36, 40, 38, 62, 2.4, 1.8, B)
    for y in range(24, 38, 3):
        c.line(27, y, 37, y, Xd)
    with c.group():
        c.ell(32, 13, 7, 8, Xl)
        c.poly([(27, 16), (37, 16), (35, 23), (29, 23)], Xl)
    c.ell(29, 12, 2, 2.5, K, sep=False); c.ell(35, 12, 2, 2.5, K, sep=False)
    c.px(29, 12, E); c.px(35, 12, E)
    c.poly([(31, 16), (33, 16), (32, 18)], K, sep=False)
    for x in range(29, 36, 2):
        c.line(x, 20, x, 22, K)


@design("Hollowking")
def hollowking(c):
    # a skeletal king on its throne, crowned by a cage of iron
    c.poly([(10, 6), (54, 6), (56, 62), (8, 62)], A)                           # throne
    c.poly([(14, 10), (50, 10), (52, 60), (12, 60)], Ad, sep=False)
    for x in (10, 32, 54):
        c.poly([(x - 4, 6), (x, -2), (x + 4, 6)], A)
    with c.group():
        c.poly([(18, 28), (46, 28), (50, 62), (14, 62)], B)
    c.poly([(30, 28), (34, 28), (33, 62), (31, 62)], G, sep=False)
    for y in (36, 44, 52):
        c.line(20, y, 44, y, Bd)
    c.ell(32, 21, 8, 9, Xl)
    c.ell(28, 20, 2.5, 3, K, sep=False); c.ell(36, 20, 2.5, 3, K, sep=False)
    c.px(28, 20, E); c.px(36, 20, E)
    c.poly([(31, 24), (33, 24), (32, 26)], K, sep=False)
    for x in range(28, 37, 2):
        c.line(x, 27, x, 29, K)
    c.rect(22, 8, 42, 14, G)                                                  # cage crown
    for x in range(22, 43, 4):
        c.poly([(x, 9), (x + 2, 2), (x + 4, 9)], G)
        c.line(x + 2, 9, x + 2, 14, Ad)
    c.cap(18, 32, 10, 48, 3, 2.5, Xl); c.cap(46, 32, 54, 48, 3, 2.5, Xl)
    c.ell(10, 50, 3, 3, Xl); c.ell(54, 50, 3, 3, Xl)


@design("Eclipsa", rim=True)
def eclipsa(c):
    # dragon between night and day: an eclipse ring behind its horned head
    for k in range(48):
        a = k * math.pi / 24
        c.ell(32 + math.cos(a) * 27, 26 + math.sin(a) * 23, 2.2, 2.2, G, sep=False)
    c.wing(24, 30, [(2, 10), (0, 32), (6, 48), (16, 50)], A, bone=Ad)
    c.mirror()
    with c.group():
        c.ell(32, 42, 11, 14, B)
        c.cap(32, 34, 32, 18, 7, 6, B)
        c.ell(32, 16, 9, 8, B)
        c.poly([(26, 18), (38, 18), (36, 28), (28, 28)], B)
    c.horn(26, 12, 16, 0, 4, 2.5, Xl)
    c.horn(38, 12, 48, 0, -4, 2.5, Xl)
    c.ell(32, 46, 6, 10, Xl, sep=False)
    for y in (40, 45, 50):
        c.line(27, y, 37, y, X)
    c.eye(25, 15, w=4, h=2, mat=E, slit=True)
    c.eye(35, 15, w=4, h=2, mat=E, slit=True)
    c.ell(29, 25, 1, 0.8, K, sep=False); c.ell(35, 25, 1, 0.8, K, sep=False)
    c.cap(24, 52, 20, 62, 4, 3, B); c.cap(40, 52, 44, 62, 4, 3, B)


@design("Lycanth")
def lycanth(c):
    # the alpha, upright and broad, claws out, torn shirt
    with c.group():
        c.poly([(12, 22), (52, 22), (44, 48), (20, 48)], B)
        c.ell(32, 16, 9, 9, B)
        c.poly([(26, 18), (38, 18), (36, 28), (28, 28)], B)
    c.poly([(23, 12), (20, 0), (29, 8)], B); c.poly([(41, 12), (44, 0), (35, 8)], B)
    c.poly([(16, 22), (48, 22), (44, 30), (32, 26), (20, 30)], Xl)              # neck ruff
    c.poly([(20, 30), (44, 30), (42, 48), (22, 48)], A)                         # torn shirt
    c.poly([(28, 30), (36, 30), (32, 40)], B, sep=False)
    c.line(24, 42, 28, 46, B); c.line(38, 38, 41, 44, B)
    c.cap(14, 26, 6, 48, 5, 4, B); c.cap(50, 26, 58, 48, 5, 4, B)
    for dx in (-3, 0, 3):
        c.line(6 + dx, 50, 5 + dx * 2, 56, Xl); c.line(58 + dx, 50, 59 + dx * 2, 56, Xl)
    c.poly([(20, 46), (44, 46), (46, 54), (18, 54)], Ad)
    c.cap(24, 52, 20, 62, 5, 4, B); c.cap(40, 52, 44, 62, 5, 4, B)
    c.eye(26, 13, w=4, h=2, slit=True)
    c.eye(34, 13, w=4, h=2, slit=True)
    c.ell(32, 22, 2, 1.4, K, sep=False)
    c.mouth(28, 37, 25, open_=2)
    c.fangs(28, 25, n=2, gap=8, length=3)
