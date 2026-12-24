"""Remastered designs, part 2: ghoul king, moths, demons, cats, cryptids, gargoyle."""
from creatures import *


@design("Ghoulord")
def ghoulord(c):
    # hulking corpse-king, grave-fire bursting from its shoulders, chains across the chest
    c.flame(12, 26, 24, 8, lean=-3)
    c.flame(52, 26, 24, 8, lean=3)
    with c.group():
        c.poly([(8, 24), (56, 24), (52, 50), (12, 50)], B)
        c.ell(32, 22, 11, 9, B)
    c.cap(12, 28, 6, 52, 6, 5, B)
    c.cap(52, 28, 58, 52, 6, 5, B)
    c.cap(22, 48, 20, 62, 6, 5, Bd)
    c.cap(42, 48, 44, 62, 6, 5, Bd)
    c.poly([(16, 46), (48, 46), (46, 54), (18, 54)], A)                         # rotten loincloth
    for i in range(7):                                                         # chain
        x, y = 12 + i * 6, 28 + i * 2.6
        c.ell(x, y, 2.4, 1.6, X, sep=False)
        c.ell(x, y, 1, 0.5, O, sep=False)
    c.eye(26, 19, w=3, h=2, mat=G)
    c.eye(35, 19, w=3, h=2, mat=G)
    c.mouth(26, 39, 25, open_=3)
    c.fangs(27, 25, n=4, gap=3, length=2)
    for dx in (-3, 0, 3):
        c.line(6 + dx, 52, 5 + dx, 56, Xl); c.line(58 + dx, 52, 59 + dx, 56, Xl)


@design("Mothkin")
def mothkin(c):
    for s in (1,):
        c.ell(15, 22, 13, 12, A, rot=-0.4)
        c.ell(17, 42, 9, 8, A, rot=0.5)
    c.ell(13, 22, 5, 5, Xl, sep=False); c.ell(13, 22, 3, 3, E, sep=False); c.ell(13, 22, 1.5, 1.5, K, sep=False)
    c.ell(16, 43, 3, 3, Xl, sep=False)
    c.mirror()
    with c.group():
        c.ell(32, 30, 8, 9, Xl)                                                 # fluffy ruff
        c.ell(32, 44, 6, 10, B)
    for y in (40, 44, 48):
        c.line(27, y, 37, y, Bd)
    c.horn(28, 22, 18, 4, -4, 1.2, Bd)
    c.horn(36, 22, 46, 4, 4, 1.2, Bd)
    for k in range(4):
        c.line(18 + k * 2, 5 + k * 3, 16 + k * 2, 6 + k * 3, Bd); c.line(46 - k * 2, 5 + k * 3, 48 - k * 2, 6 + k * 3, Bd)
    c.eye(26, 27, w=4, h=4, mat=E)
    c.eye(34, 27, w=4, h=4, mat=E)


@design("Mothman", rim=True)
def mothman(c):
    # tall shadow on a bridge: vast ragged wings, two burning red eyes
    c.poly([(30, 16), (2, 4), (0, 30), (6, 44), (4, 56), (14, 50), (22, 58), (28, 44)], A)
    c.poly([(28, 20), (8, 12), (6, 28), (12, 40), (26, 40)], Ad, sep=False)
    c.mirror()
    with c.group():
        c.poly([(24, 18), (40, 18), (42, 44), (36, 62), (28, 62), (22, 44)], B)
        c.ell(32, 16, 8, 8, B)
    c.horn(27, 10, 20, 0, -3, 1, Bd)
    c.horn(37, 10, 44, 0, 3, 1, Bd)
    c.ell(27, 16, 3.5, 3, E, sep=False); c.ell(37, 16, 3.5, 3, E, sep=False)
    c.ell(27, 16, 1.5, 1.5, G, sep=False); c.ell(37, 16, 1.5, 1.5, G, sep=False)
    c.px(26, 15, W); c.px(36, 15, W)
    for y in range(26, 44, 4):
        c.line(28, y, 36, y + 1, Bd)


@design("Impish")
def impish(c):
    c.curve([(40, 48), (54, 50), (58, 38), (54, 34)], 2, 1, B)                   # tail
    c.poly([(51, 30), (58, 34), (52, 38)], B)
    c.wing(24, 34, [(8, 24), (8, 34), (14, 40)], A, bone=Ad)
    c.mirror()
    c.curve([(40, 48), (54, 50), (58, 38), (54, 34)], 2, 1, B)
    with c.group():
        c.ell(32, 44, 10, 10, B)
        c.ell(32, 26, 12, 11, B)
    c.horn(24, 18, 16, 4, 3, 2.5, Xl)
    c.horn(40, 18, 48, 4, -3, 2.5, Xl)
    c.ell(32, 46, 6, 6, Bl, sep=False)
    c.eye(24, 23, w=5, h=4, mat=G)
    c.eye(35, 23, w=5, h=4, mat=G)
    # the grin
    c.poly([(22, 30), (42, 30), (38, 35), (26, 35)], K, sep=False)
    for x in range(24, 41, 3):
        c.poly([(x, 30), (x + 2, 30), (x + 1, 32)], W, sep=False)
    c.cap(26, 53, 25, 60, 2.5, 2, Bd); c.cap(38, 53, 39, 60, 2.5, 2, Bd)


@design("Hellion")
def hellion(c):
    # greater demon: forge-hot horns, bat wings, a contract scroll in one claw
    c.wing(22, 22, [(0, 2), (0, 22), (4, 38), (14, 40)], A, bone=Bd)
    c.mirror()
    with c.group():
        c.poly([(18, 22), (46, 22), (42, 46), (22, 46)], B)
        c.ell(32, 18, 9, 9, B)
    c.horn(26, 12, 12, 0, 5, 3, G)
    c.horn(38, 12, 52, 0, -5, 3, G)
    c.horn(26, 12, 18, 6, 2, 1.5, H, sep=False)
    c.horn(38, 12, 46, 6, -2, 1.5, H, sep=False)
    c.ell(32, 32, 9, 7, Bl, sep=False)
    for y in (36, 40):
        c.line(26, y, 38, y, Bd)
    c.cap(18, 26, 10, 42, 4, 3, B)
    c.cap(46, 26, 52, 40, 4, 3, B)
    c.cap(24, 44, 20, 62, 5, 3.5, Bd)
    c.cap(40, 44, 44, 62, 5, 3.5, Bd)
    c.rect(48, 38, 60, 50, Xl)                                                 # contract
    for y in (41, 44, 47):
        c.line(50, y, 58, y, Xd)
    c.ell(56, 47, 1.5, 1.5, A, sep=False)
    c.eye(26, 16, w=4, h=2, mat=G, slit=True)
    c.eye(34, 16, w=4, h=2, mat=G, slit=True)
    c.mouth(28, 37, 22, open_=2)


@design("Hexcat")
def hexcat(c):
    c.curve([(42, 52), (56, 50), (58, 36), (52, 30)], 3, 1.5, B)
    with c.group():
        c.ell(34, 48, 12, 10, B)
        c.ell(30, 32, 11, 10, B)
    c.poly([(20, 30), (18, 18), (27, 25)], B)
    c.poly([(40, 30), (42, 18), (33, 25)], B)
    # the old witch's hat, crooked
    c.poly([(14, 24), (48, 20), (44, 16), (18, 18)], A)
    c.poly([(20, 19), (44, 16), (40, 4), (34, 0), (36, 6)], A)
    c.poly([(21, 19), (43, 16.5), (42, 13), (22, 15.5)], X, sep=False)
    c.ell(34, 17, 2, 2, G, sep=False)
    c.eye(22, 30, w=5, h=4, slit=True)
    c.eye(33, 30, w=5, h=4, slit=True)
    c.poly([(29, 37), (31, 37), (30, 38)], A, sep=False)
    c.line(26, 39, 34, 39, K)
    c.cap(28, 56, 28, 61, 2.5, 2, B); c.cap(40, 56, 40, 61, 2.5, 2, B)


@design("Grimalkin", rim=True)
def grimalkin(c):
    for i, s in enumerate((1, -1)):
        c.curve([(36, 50), (48 + i * 6, 44), (52 + i * 8, 26), (46 + i * 10, 14)], 3, 1.2, B)
    c.poly([(20, 36), (44, 36), (48, 61), (16, 61)], A)                          # sorceress robe
    c.poly([(30, 36), (34, 36), (33, 61), (31, 61)], G, sep=False)
    c.poly([(18, 34), (32, 42), (46, 34), (42, 40), (22, 40)], Al)               # collar
    with c.group():
        c.ell(32, 25, 11, 10, B)
        c.ell(32, 30, 6, 4, Bl)
    c.poly([(22, 22), (19, 6), (29, 17)], B)
    c.poly([(42, 22), (45, 6), (35, 17)], B)
    c.poly([(23, 20), (21, 10), (27, 17)], A, sep=False)
    c.poly([(41, 20), (43, 10), (37, 17)], A, sep=False)
    c.eye(24, 22, w=4, h=4, slit=True)
    c.eye(36, 22, w=4, h=4, slit=True)
    c.poly([(31, 29), (33, 29), (32, 30)], A, sep=False)
    c.line(14, 28, 24, 30, Bl); c.line(40, 30, 50, 28, Bl)                       # whiskers
    import math as _m
    for k in range(6):                                                         # orbiting runes
        a = k * _m.pi / 3 + 0.3
        x, y = 32 + _m.cos(a) * 28, 30 + _m.sin(a) * 22
        c.rect(int(x) - 1, int(y) - 2, int(x) + 2, int(y) + 2, G, sep=False)
        c.px(int(x), int(y) - 1, H)


@design("Bonehop")
def bonehop(c):
    # skeletal rabbit mid-hop
    c.cap(24, 20, 18, 2, 3, 2, Xl)
    c.cap(30, 20, 32, 2, 3, 2, Xl)
    c.cap(24, 18, 19, 5, 1, 0.6, Xd, sep=False); c.cap(30, 18, 31, 5, 1, 0.6, Xd, sep=False)
    with c.group():
        c.ell(26, 26, 9, 8, Xl)
        c.ell(22, 31, 6, 4, Xl)
    for i in range(6):                                                         # ribcage
        c.cap(30 + i * 2, 32, 34 + i * 2, 44 - abs(i - 2), 1.2, 1, Xl)
    c.curve([(30, 32), (40, 34), (46, 40)], 1.5, 1.5, Xl)
    c.ell(48, 46, 7, 5, Xl)                                                    # pelvis
    c.curve([(48, 46), (56, 52), (50, 58), (58, 61)], 2.5, 1.5, Xl)            # big back leg
    c.cap(34, 44, 30, 58, 1.6, 1.4, Xl)
    c.cap(30, 58, 25, 60, 1.6, 1.2, Xl)
    c.ell(25, 25, 3, 3.5, K, sep=False); c.px(25, 26, E); c.px(24, 25, E)
    c.ell(18, 30, 1.6, 1.2, K, sep=False)
    c.line(19, 33, 25, 33, K)
    for x in (20, 22, 24):
        c.px(x, 33, W)


@design("Squatchy")
def squatchy(c):
    with c.group():
        c.ell(32, 44, 15, 16, B)
        c.ell(32, 22, 11, 11, B)
    for x in range(20, 46, 4):                                                 # shaggy fur fringe
        c.poly([(x, 52), (x + 2, 60), (x + 4, 52)], B)
    c.cap(18, 32, 10, 50, 5, 4, B)
    c.cap(46, 32, 54, 50, 5, 4, B)
    c.ell(32, 24, 7, 7, X, sep=False)
    c.ell(32, 46, 8, 9, Bl, sep=False)
    c.eye(27, 21, w=3, h=3)
    c.eye(34, 21, w=3, h=3)
    c.ell(32, 27, 2, 1.4, K, sep=False)
    c.line(29, 29, 35, 29, Xd)
    for x, y in ((14, 12), (16, 40), (48, 14), (24, 56)):
        c.line(x, y, x + 2, y + 2, Bd)


@design("Sasquatch")
def sasquatch(c):
    # the forest king: towering, hunched, arms to the ground
    with c.group():
        c.poly([(12, 18), (52, 18), (50, 46), (14, 46)], B)
        c.ell(32, 14, 10, 10, B)
        c.ell(32, 20, 20, 8, B)
    c.cap(12, 22, 4, 56, 7, 5, B)
    c.cap(52, 22, 60, 56, 7, 5, B)
    c.cap(22, 44, 20, 62, 7, 6, Bd)
    c.cap(42, 44, 44, 62, 7, 6, Bd)
    c.ell(32, 15, 7, 7, X, sep=False)
    c.ell(32, 34, 11, 9, Bl, sep=False)
    c.ell(32, 10, 9, 3, Bd, sep=False)                                          # heavy brow
    c.eye(27, 12, w=3, h=2)
    c.eye(34, 12, w=3, h=2)
    c.mouth(28, 37, 18, open_=2)
    c.fangs(28, 18, n=2, gap=7, length=2)
    for x in range(4, 62, 5):
        c.line(x, 58, x + 1, 62, Bd)
    for x, y in ((16, 26), (46, 28), (24, 40), (40, 42), (8, 40), (56, 40)):
        c.line(x, y, x - 1, y + 4, Bd)


@design("Gargoyl")
def gargoyl(c):
    # crouched stone guardian on its plinth
    c.rect(10, 52, 54, 63, X)
    c.rect(10, 52, 54, 54, Xl, sep=False)
    c.wing(22, 20, [(2, 4), (0, 22), (6, 34), (16, 38)], A, bone=B)
    c.mirror()
    with c.group():
        c.ell(32, 38, 13, 13, B)
        c.ell(32, 20, 10, 9, B)
    c.horn(25, 14, 18, 2, 3, 2, Bd)
    c.horn(39, 14, 46, 2, -3, 2, Bd)
    c.cap(20, 40, 16, 54, 4, 3.5, B)
    c.cap(44, 40, 48, 54, 4, 3.5, B)
    c.ell(32, 38, 7, 8, Bl, sep=False)
    for x, y, l in ((22, 28, 6), (40, 34, 5), (30, 46, 4), (18, 46, 3)):
        c.line(x, y, x + 2, y + l, Bd)                                         # cracks
    for x, y in ((14, 26), (44, 48), (26, 12)):
        c.ell(x, y, 2.5, 1.5, X, sep=False)                                     # moss
    c.eye(25, 18, w=4, h=2, mat=E, shine=False)
    c.eye(35, 18, w=4, h=2, mat=E, shine=False)
    c.mouth(27, 38, 24, open_=2)
    c.fangs(28, 24, n=2, gap=8, length=3)


@design("Cerberpup")
def cerberpup(c):
    c.curve([(44, 50), (54, 48), (58, 38)], 3, 1.5, B)
    with c.group():
        c.ell(32, 48, 14, 10, B)
    for k, (x, y) in enumerate(((16, 30), (32, 24), (48, 30))):
        with c.group():
            c.ell(x, y, 8, 7.5, B)
            c.ell(x, y + 5, 4.5, 3, Bl)
        c.poly([(x - 7, y - 3), (x - 8, y - 12), (x - 2, y - 6)], B)
        c.poly([(x + 7, y - 3), (x + 8, y - 12), (x + 2, y - 6)], B)
        c.eye(x - 5, y - 2, w=3, h=3, mat=G if k == 1 else E)
        c.eye(x + 2, y - 2, w=3, h=3, mat=G if k == 1 else E)
        c.ell(x, y + 4, 1.6, 1.1, K, sep=False)
    c.mouth(13, 19, 36, open_=1)                                               # left head yawns
    c.cap(24, 54, 23, 61, 3, 2.5, B); c.cap(40, 54, 41, 61, 3, 2.5, B)
    c.ell(32, 40, 10, 2, A, sep=False)                                          # spiked collar
    for x in range(24, 41, 4):
        c.px(x, 39, Xl)
