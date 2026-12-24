"""Remastered designs, part 1: vampires, wolves, spirits, bats, ghouls."""
from creatures import *


@design("Fangling")
def fangling(c):
    c.wing(25, 32, [(3, 14), (2, 30), (8, 42), (17, 44)], A, bone=Bd)
    c.mirror()
    with c.group():
        c.ell(32, 36, 12, 11, B)
        c.poly([(22, 30), (19, 14), (28, 26)], B)
        c.poly([(42, 30), (45, 14), (36, 26)], B)
    c.poly([(21.5, 27), (20.5, 18), (26, 26)], A, sep=False)
    c.poly([(42.5, 27), (43.5, 18), (38, 26)], A, sep=False)
    c.ell(32, 42, 7, 4.5, Bl, sep=False)            # pale belly fluff
    c.cap(27, 46, 26, 51, 1.6, 1.2, Bd)
    c.cap(37, 46, 38, 51, 1.6, 1.2, Bd)
    c.eye(25, 32, w=4, h=3)
    c.eye(35, 32, w=4, h=3)
    c.mouth(29, 36, 38, teeth=False, open_=1)
    c.fangs(29, 39, n=2, gap=5, length=3)


@design("Countess")
def countess(c):
    # cape flaring out like folded wings, lined in blood red
    c.poly([(32, 14), (6, 26), (2, 50), (10, 60), (32, 62)], A)
    c.poly([(32, 18), (10, 30), (8, 50), (14, 57), (32, 58)], Ad, sep=False)
    c.mirror()
    with c.group():
        c.poly([(24, 26), (40, 26), (44, 62), (20, 62)], B)
    c.poly([(30, 28), (34, 28), (35, 62), (29, 62)], Ad, sep=False)          # bodice ribbon
    c.poly([(14, 10), (26, 22), (24, 28), (12, 22)], A)               # high collar
    c.poly([(50, 10), (38, 22), (40, 28), (52, 22)], A)
    c.cap(32, 21, 32, 27, 3, 3, X)                                       # neck
    c.ell(32, 16, 7, 8, X)
    c.poly([(24, 13), (32, 6), (40, 13), (38, 8), (32, 3), (26, 8)], B)      # widow's peak
    c.poly([(25, 12), (32, 16), (25, 22)], B, sep=False)
    c.poly([(39, 12), (32, 16), (39, 22)], B, sep=False)
    c.px(32, 8, B); c.px(32, 9, B)
    c.eye(27, 15, w=3, h=2, shine=False)
    c.eye(34, 15, w=3, h=2, shine=False)
    c.line(30, 21, 34, 21, A)
    c.px(30, 22, W); c.px(34, 22, W)
    c.ell(32, 30, 2, 2, E, sep=False)                                     # ruby brooch
    c.cap(21, 40, 15, 48, 2, 1.5, X)                                      # clawed hands
    c.cap(43, 40, 49, 48, 2, 1.5, X)


@design("Dawnfang")
def dawnfang(c):
    # a sun-touched vampire: halo of light rays, white-gold cloak, wings of dawn
    for i in range(9):
        a = math.pi * (0.9 + i * 0.15)
        c.cap(32, 20, 32 + math.cos(a) * 29, 20 + math.sin(a) * 19, 1.6, 0.6, G)
    c.wing(24, 30, [(2, 22), (3, 38), (10, 48), (19, 50)], A, bone=Ad)
    c.mirror()
    with c.group():
        c.poly([(22, 28), (42, 28), (48, 62), (16, 62)], B)
    c.poly([(30, 28), (34, 28), (36, 62), (28, 62)], Xl, sep=False)
    c.poly([(20, 22), (32, 30), (44, 22), (40, 32), (24, 32)], A)            # mantle
    c.ell(32, 17, 7, 8, Xl)
    c.poly([(24, 16), (25, 8), (32, 5), (39, 8), (40, 16), (36, 10), (28, 10)], A)   # golden hair
    c.eye(27, 16, w=3, h=2)
    c.eye(34, 16, w=3, h=2)
    c.px(30, 22, W); c.px(34, 22, W); c.line(30, 21, 34, 21, Ad)
    c.ell(32, 36, 3, 3, G, sep=False)
    c.ell(32, 36, 1.5, 1.5, H, sep=False)


@design("Pupwolf")
def pupwolf(c):
    c.curve([(44, 48), (54, 42), (58, 30)], 4, 2, B)                         # wagging tail
    with c.group():
        c.ell(36, 46, 13, 9, B)
        c.ell(23, 30, 11, 10, B)
        c.ell(20, 36, 6, 4, Bl)
    c.poly([(14, 25), (12, 10), (21, 21)], B)
    c.poly([(26, 22), (31, 8), (32, 23)], B)
    c.poly([(15, 23), (14, 14), (19, 21)], A, sep=False)
    c.poly([(27.5, 21), (30.5, 12), (30.5, 22)], A, sep=False)
    c.ell(32, 48, 7, 5, Xl, sep=False)                                        # chest fluff
    c.ell(14, 36, 3, 2.2, K, sep=False)                                       # nose
    c.px(13, 35, Bl)
    c.line(15, 39, 20, 41, K)
    c.cap(26, 50, 25, 60, 3, 2.6, B)
    c.cap(44, 52, 45, 60, 3, 2.6, B)
    c.eye(18, 27, w=3, h=4)
    c.eye(26, 27, w=3, h=4)


@design("Direwolf")
def direwolf(c):
    c.curve([(48, 40), (58, 38), (62, 26)], 5, 2, B)
    with c.group():
        c.ell(38, 38, 16, 12, B)
        c.ell(20, 26, 10, 9, B)
        c.poly([(12, 24), (2, 30), (3, 34), (14, 34)], B)                      # snout
    c.poly([(26, 18), (36, 26), (44, 24), (40, 30), (28, 34)], Bd, sep=False)   # mane
    c.poly([(14, 20), (14, 6), (22, 16)], B)
    c.poly([(22, 18), (26, 4), (29, 18)], B)
    c.poly([(16, 18), (16, 10), (20, 16)], A, sep=False)
    c.cap(26, 46, 24, 61, 4, 3, B)
    c.cap(48, 46, 52, 61, 4, 3, B)
    c.cap(34, 48, 34, 61, 3.4, 3, Bd)
    c.ell(3, 31, 2, 1.5, K, sep=False)
    c.mouth(4, 13, 34, open_=2)
    c.fangs(6, 35, n=2, gap=4, length=3)
    c.eye(14, 24, w=4, h=2, slit=True)
    for x, y in ((22, 30), (30, 28), (40, 30)):
        c.line(x, y, x + 3, y + 6, A)                                         # battle scars
    for x in (22, 25, 50, 53):
        c.px(x, 61, Xl)


@design("Moonhowl", rim=True)
def moonhowl(c):
    c.ell(46, 14, 13, 13, Xl)                                                   # full moon
    c.ell(51, 11, 3, 3, X, sep=False); c.ell(42, 18, 2, 2, X, sep=False)
    c.curve([(48, 50), (58, 46), (62, 34)], 5, 2, B)
    with c.group():
        c.poly([(16, 30), (30, 26), (50, 40), (52, 58), (20, 58)], B)
        c.ell(20, 22, 9, 9, B)
        c.poly([(16, 16), (8, 2), (14, 4), (24, 14)], B)                        # muzzle raised, howling
    c.poly([(22, 16), (26, 4), (30, 16)], B)
    c.poly([(26, 28), (40, 34), (46, 46), (34, 40)], Bd, sep=False)
    c.cap(24, 52, 22, 62, 4, 3, B)
    c.cap(44, 52, 46, 62, 4, 3, B)
    c.line(10, 6, 16, 14, K)
    c.eye(19, 18, w=4, h=2, slit=True)
    for i in range(5):                                                         # shadow wisps
        c.curve([(30 + i * 5, 58), (28 + i * 5, 50), (33 + i * 5, 44)], 1.2, 0.5, A, sep=False)


@design("Wispette", rim=True)
def wispette(c):
    with c.group():
        c.ell(32, 28, 15, 15, X)
        c.poly([(17, 30), (47, 30), (44, 50), (38, 46), (34, 58), (29, 48), (24, 54), (20, 44)], X)
    c.ell(32, 26, 10, 10, Xl, sep=False)
    c.ell(25, 31, 3, 4, K, sep=False)
    c.ell(39, 31, 3, 4, K, sep=False)
    c.px(24, 29, W); c.px(38, 29, W)
    c.ell(22, 37, 2.5, 1.5, A, sep=False); c.ell(42, 37, 2.5, 1.5, A, sep=False)
    c.ell(32, 39, 2, 1.5, K, sep=False)
    c.cap(18, 34, 10, 42, 3, 2, X)
    for x, y in ((8, 12), (54, 18), (50, 52), (12, 54)):
        c.ell(x, y, 2, 2, G, sep=False)


@design("Lanternis", rim=True)
def lanternis(c):
    with c.group():
        c.ell(30, 24, 14, 14, X)
        c.poly([(16, 26), (44, 26), (40, 50), (34, 46), (30, 60), (25, 46), (18, 50)], X)
    c.poly([(14, 22), (18, 12), (30, 5), (42, 12), (46, 22), (44, 40), (40, 20), (30, 14), (20, 20), (16, 42)], A)   # hood
    c.ell(25, 26, 3, 4, K, sep=False); c.ell(35, 26, 3, 4, K, sep=False)
    c.px(24, 24, G); c.px(34, 24, G)
    c.cap(40, 34, 50, 38, 2.5, 2, X)                                          # arm holding lantern
    c.line(51, 36, 51, 42, O)
    c.rect(46, 42, 57, 44, Ad)
    c.rect(47, 44, 56, 54, G)
    c.rect(46, 54, 57, 56, Ad)
    c.rect(48, 46, 55, 52, H, sep=False)
    c.line(51, 44, 51, 54, Ad)


@design("Banshriek", rim=True)
def banshriek(c):
    # screaming wraith: hair streaming, jaw unhinged, tattered shroud
    c.poly([(32, 6), (6, 14), (2, 34), (10, 30), (12, 50), (18, 40)], B)
    c.mirror()
    with c.group():
        c.poly([(20, 24), (44, 24), (50, 50), (44, 46), (40, 62), (34, 50), (28, 62), (24, 48), (14, 52)], Bd)
    c.ell(32, 20, 9, 11, X)
    c.poly([(23, 14), (32, 6), (41, 14), (38, 10), (32, 9), (26, 10)], B)
    c.ell(28, 17, 2.5, 3, K, sep=False); c.ell(36, 17, 2.5, 3, K, sep=False)
    c.px(28, 17, E); c.px(36, 17, E)
    c.ell(32, 27, 3.5, 6, K, sep=False)                                       # the scream
    c.ell(32, 28, 2, 4, A, sep=False)
    c.cap(20, 30, 8, 22, 2.5, 1.2, X)
    c.cap(44, 30, 56, 22, 2.5, 1.2, X)
    for i in range(3):
        c.curve([(48 + i * 4, 10 + i * 6), (56 + i * 2, 12 + i * 6), (62, 6 + i * 8)], 1, 0.4, Xl, sep=False)


@design("Batling")
def batling(c):
    c.wing(27, 30, [(4, 20), (6, 34), (14, 42), (22, 40)], A, bone=Bd)
    c.mirror()
    with c.group():
        c.ell(32, 33, 8, 9, B)
        c.poly([(25, 28), (22, 14), (30, 25)], B)
        c.poly([(39, 28), (42, 14), (34, 25)], B)
    c.ell(32, 38, 4, 4, Bl, sep=False)
    c.eye(27, 30, w=3, h=3)
    c.eye(34, 30, w=3, h=3)
    c.fangs(30, 37, n=2, gap=3, length=2)
    c.cap(29, 42, 28, 47, 1.2, 1, Bd); c.cap(35, 42, 36, 47, 1.2, 1, Bd)


@design("Chirovamp")
def chirovamp(c):
    # huge bat demon, wings spanning the frame, ears like horns
    c.wing(24, 24, [(1, 6), (0, 26), (4, 44), (12, 54), (22, 52)], A, bone=Bd)
    c.mirror()
    with c.group():
        c.ell(32, 34, 11, 15, B)
        c.ell(32, 20, 9, 8, B)
    c.poly([(24, 18), (18, 0), (29, 14)], B)
    c.poly([(40, 18), (46, 0), (35, 14)], B)
    c.poly([(23.5, 15), (20, 4), (27, 13)], A, sep=False)
    c.poly([(40.5, 15), (44, 4), (37, 13)], A, sep=False)
    c.ell(32, 38, 7, 9, Bl, sep=False)
    c.line(32, 30, 32, 46, B)
    c.poly([(29, 22), (32, 26), (35, 22), (32, 23)], K, sep=False)              # pug nose
    c.eye(25, 17, w=4, h=2, slit=True)
    c.eye(35, 17, w=4, h=2, slit=True)
    c.mouth(27, 38, 26, open_=3)
    c.fangs(28, 27, n=2, gap=8, length=4)
    c.cap(26, 48, 22, 60, 2.5, 1.5, Bd)
    c.cap(38, 48, 42, 60, 2.5, 1.5, Bd)
    for x in (19, 22, 25, 39, 42, 45):
        c.line(x - (2 if x < 32 else -2), 59, x - (2 if x < 32 else -2), 62, W)


@design("Ghoulet")
def ghoulet(c):
    # a little ghoul crawling out of its grave
    c.poly([(8, 50), (56, 50), (60, 63), (4, 63)], A)                            # grave dirt
    c.ell(16, 54, 3, 1.5, Ad, sep=False); c.ell(46, 57, 4, 1.5, Al, sep=False)
    with c.group():
        c.ell(32, 40, 13, 12, B)
        c.ell(32, 24, 12, 11, B)
    c.cap(20, 40, 10, 50, 3, 2.5, B)                                            # arms clawing out
    c.cap(44, 40, 54, 50, 3, 2.5, B)
    for dx in (-2, 0, 2):
        c.line(10 + dx, 50, 9 + dx * 2, 54, Xl)
        c.line(54 + dx, 50, 55 + dx * 2, 54, Xl)
    c.ell(25, 23, 4, 4.5, K, sep=False)
    c.ell(39, 23, 3, 3.5, K, sep=False)
    c.ell(25, 23, 2, 2.5, Xl, sep=False); c.px(25, 23, K)
    c.ell(39, 23, 1.6, 1.8, Xl, sep=False); c.px(39, 23, K)
    c.mouth(26, 39, 30, open_=3)
    c.line(26, 31, 38, 31, W)
    c.line(22, 14, 26, 18, Bd); c.line(40, 12, 37, 17, Bd)                         # stitches
    c.px(23, 17, Xl); c.px(25, 15, Xl)
    c.ell(32, 44, 5, 4, Bl, sep=False)
