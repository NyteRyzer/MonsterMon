"""Remastered designs, part 5: swamp, rats, the railway, the grimoire, the marsh mother."""
import math
from creatures import *


@design("Boggle")
def boggle(c):
    with c.group():
        c.ell(32, 44, 18, 13, B)
        c.ell(32, 30, 15, 10, B)
    c.ell(20, 22, 7, 6, B); c.ell(44, 22, 7, 6, B)
    c.eye(16, 19, w=7, h=5)
    c.eye(41, 19, w=7, h=5)
    c.line(19, 20, 21, 24, K); c.line(44, 20, 46, 24, K)                          # rectangular pupils
    c.line(18, 34, 46, 34, K, w=1)
    c.ell(32, 47, 11, 8, X, sep=False)
    for x, y in ((18, 40), (46, 42), (26, 32), (40, 30), (14, 48)):
        c.ell(x, y, 2, 1.6, A, sep=False)                                         # peat crust
    c.cap(16, 50, 8, 60, 3.5, 3, B); c.cap(48, 50, 56, 60, 3.5, 3, B)
    for dx in (-3, 0, 3):
        c.px(8 + dx, 61, Bl); c.px(56 + dx, 61, Bl)


@design("Boglord", rim=True)
def boglord(c):
    # the undead swamp king: bloated, mossy, a crown of will-o-wisps
    for x, y in ((14, 6), (24, 2), (34, 0), (44, 2), (52, 8)):
        c.ell(x, y + 3, 3, 3, G, sep=False); c.px(x, y + 2, H)
    with c.group():
        c.ell(32, 42, 24, 19, B)
        c.ell(32, 22, 18, 11, B)
    c.ell(18, 16, 8, 6, B); c.ell(46, 16, 8, 6, B)
    c.eye(13, 13, w=8, h=5, mat=E)
    c.eye(43, 13, w=8, h=5, mat=E)
    c.poly([(12, 28), (52, 28), (46, 34), (18, 34)], K, sep=False)
    for x in range(16, 49, 5):
        c.poly([(x, 28), (x + 2, 32), (x + 3, 28)], Xl, sep=False)
    c.ell(32, 46, 14, 11, X, sep=False)
    for x, y in ((10, 38), (54, 40), (22, 56), (44, 56), (32, 36)):
        c.ell(x, y, 3, 2, A, sep=False)
        c.line(x, y + 2, x, y + 6, A)                                            # dripping moss
    for y in (44, 48, 52):
        c.line(26, y, 38, y, Xd)                                                 # exposed ribs


@design("Lurefin", rim=True)
def lurefin(c):
    # an anglerfish lurking in the dark water, all teeth
    c.curve([(30, 18), (26, 4), (12, 2), (8, 10)], 1.2, 0.8, Bd)
    c.ell(8, 12, 4, 4, G); c.ell(7, 11, 2, 2, H, sep=False)
    c.poly([(50, 34), (62, 22), (60, 34), (62, 48)], A)                          # tail fin
    c.poly([(28, 20), (40, 12), (44, 22)], A)                                     # dorsal fin
    with c.group():
        c.ell(32, 34, 20, 15, B)
    c.poly([(12, 30), (40, 34), (14, 46)], K, sep=False)                          # gaping jaw
    for k in range(6):
        x = 14 + k * 4
        c.poly([(x, 31 + k * 0.6), (x + 2, 31 + k * 0.6), (x + 1, 36 + k * 0.4)], W, sep=False)
        c.poly([(x, 45 - k * 1.6), (x + 2, 45 - k * 1.6), (x + 1, 41 - k * 1.2)], W, sep=False)
    c.ell(36, 42, 10, 5, X, sep=False)
    c.poly([(30, 44), (36, 54), (40, 44)], A)                                    # pectoral fin
    c.eye(24, 24, w=4, h=4, mat=G)
    for x, y in ((44, 28), (48, 36), (40, 24)):
        c.px(x, y, Xl)


@design("Sirenne", rim=True)
def sirenne(c):
    # a drowned singer: long hair drifting like seaweed, a fish tail coiled beneath
    c.curve([(30, 40), (22, 52), (36, 58), (54, 54), (60, 44)], 7, 3, A)
    c.poly([(56, 44), (64, 34), (62, 46), (64, 56)], Al)
    for y in range(44, 60, 3):
        for x in range(64):
            if c.m[y][x] == A and (x + y) % 5 == 0:
                c.m[y][x] = Ad
    c.curve([(30, 10), (18, 16), (12, 32), (6, 46)], 5, 2, B)                   # drifting hair
    c.curve([(34, 10), (44, 18), (48, 30), (54, 40)], 5, 2, B)
    with c.group():
        c.ell(31, 16, 8, 9, Xl)
        c.poly([(24, 24), (38, 24), (36, 42), (26, 42)], Xl)
    c.poly([(23, 10), (32, 4), (40, 10), (40, 20), (34, 10), (26, 12), (22, 22)], B)
    c.cap(25, 28, 18, 18, 2, 1.6, Xl)                                              # hand raised, singing
    c.eye(26, 15, w=3, h=2, shine=False)
    c.eye(33, 15, w=3, h=2, shine=False)
    c.ell(31, 21, 1.5, 2, K, sep=False)
    for k in range(4):                                                          # song notes
        x, y = 8 + k * 6, 10 - k * 2
        c.ell(x, y + 3, 1.6, 1.2, G, sep=False); c.line(x + 1, y, x + 1, y + 3, G)


@design("Rattling")
def rattling(c):
    c.curve([(42, 44), (54, 48), (60, 40), (56, 32)], 1.2, 0.6, Xl)               # bony tail
    with c.group():
        c.ell(20, 34, 10, 8, Xl)
        c.poly([(12, 32), (2, 38), (12, 40)], Xl)
    for i in range(5):
        c.cap(28 + i * 3, 34, 30 + i * 3, 44, 1.1, 1, Xl)
    c.curve([(26, 34), (36, 32), (44, 40)], 1.3, 1.3, Xl)
    c.ell(18, 26, 4, 4, Xl); c.ell(18, 26, 2, 2, Xd, sep=False)
    c.ell(16, 32, 3, 3, K, sep=False); c.px(16, 32, E); c.px(15, 31, E)
    c.line(3, 38, 12, 38, K)
    c.px(4, 39, W); c.px(6, 39, W)
    for x in (28, 36, 42):
        c.cap(x, 44, x - 2, 54, 1, 0.8, Xl)


@design("Ratking")
def ratking(c):
    # five rat skulls bound by one knotted tail under a single crown
    c.curve([(10, 50), (22, 58), (40, 54), (52, 60), (60, 50)], 2.2, 1.2, Xd)
    c.ell(32, 50, 8, 5, Xd)
    for k in range(5):
        c.curve([(32, 50), (10 + k * 11, 40)], 1.6, 1.6, Xd)
    for k, (x, y) in enumerate(((10, 36), (21, 30), (32, 26), (43, 30), (54, 36))):
        with c.group():
            c.ell(x, y, 6, 5.5, Xl)
            c.poly([(x - 3, y + 3), (x + 3, y + 3), (x, y + 9)], Xl)
        c.ell(x - 3, y - 4, 2.5, 2.5, Xl); c.ell(x + 3, y - 4, 2.5, 2.5, Xl)
        c.ell(x - 2, y, 1.6, 1.8, K, sep=False); c.ell(x + 2, y, 1.6, 1.8, K, sep=False)
        c.px(x - 2, y, E); c.px(x + 2, y, E)
        c.px(x - 1, y + 7, W); c.px(x + 1, y + 7, W)
    c.poly([(24, 20), (40, 20), (42, 12), (37, 16), (32, 8), (27, 16), (22, 12)], G)   # crown
    c.ell(32, 16, 1.5, 1.5, E, sep=False)


@design("Rustwraith", rim=True)
def rustwraith(c):
    # the last conductor: a lantern-eyed spectre in a rotting uniform
    with c.group():
        c.poly([(20, 24), (44, 24), (48, 54), (42, 50), (38, 62), (32, 52), (26, 62), (22, 50), (16, 54)], B)
    c.poly([(30, 24), (34, 24), (33, 46), (31, 46)], Bd, sep=False)
    for y in (30, 36, 42):
        c.px(28, y, G); c.px(36, y, G)                                            # brass buttons
    c.cap(20, 28, 10, 40, 3, 2.5, B); c.cap(44, 28, 54, 36, 3, 2.5, B)
    c.rect(52, 32, 60, 38, Xl)                                                    # ticket
    c.px(56, 35, K)
    c.ell(32, 16, 8, 9, Xl)
    c.rect(22, 4, 42, 11, A)                                                     # conductor's cap
    c.rect(20, 10, 44, 13, Ad)
    c.rect(29, 6, 35, 9, G, sep=False)
    c.ell(28, 17, 2.4, 2.6, K, sep=False); c.ell(36, 17, 2.4, 2.6, K, sep=False)
    c.ell(28, 17, 1.2, 1.4, E, sep=False); c.ell(36, 17, 1.2, 1.4, E, sep=False)
    c.line(28, 22, 36, 22, K)
    for x in range(29, 36, 2):
        c.px(x, 23, K)


@design("Coalimp", rim=True)
def coalimp(c):
    with c.group():
        c.poly([(14, 50), (10, 36), (18, 24), (30, 18), (44, 22), (54, 34), (52, 50), (40, 58), (24, 58)], B)
    for pts in (((18, 30), (24, 38), (20, 46)), ((40, 26), (36, 34), (44, 42)), ((28, 48), (34, 44), (38, 52))):
        c.line(*pts[0], *pts[1], G); c.line(*pts[1], *pts[2], G)                    # glowing cracks
    c.flame(26, 22, 14, 5, lean=-2)
    c.flame(38, 22, 12, 4.5, lean=2)
    c.eye(22, 32, w=5, h=3, mat=G)
    c.eye(36, 32, w=5, h=3, mat=G)
    c.poly([(26, 42), (38, 42), (36, 44), (28, 44)], G, sep=False)                 # offended frown
    c.cap(16, 56, 14, 62, 2.5, 2, Bd); c.cap(46, 56, 48, 62, 2.5, 2, Bd)


@design("Stoker", rim=True)
def stoker(c):
    # a furnace spirit: iron boiler body, open firebox heart, smokestack head
    with c.group():
        c.ell(32, 40, 18, 16, B)
    c.rect(24, 4, 40, 20, Bd)                                                    # smokestack
    c.rect(22, 2, 42, 6, B)
    for k in range(3):
        c.ell(36 + k * 7, 2 - k * 1, 4 + k, 3 + k, X, sep=False)                    # smoke
    c.rect(20, 34, 44, 52, K, sep=False)                                         # firebox
    c.flame(32, 52, 16, 10)
    c.rect(20, 32, 44, 34, A, sep=False)
    for x in range(22, 44, 5):
        c.line(x, 34, x, 52, A)                                                  # grate
    for x, y in ((16, 30), (48, 30), (16, 50), (48, 50), (32, 26)):
        c.ell(x, y, 1.5, 1.5, Xl, sep=False)                                      # rivets
    c.eye(26, 22, w=4, h=3, mat=G)
    c.eye(35, 22, w=4, h=3, mat=G)
    c.cap(14, 36, 4, 48, 4, 3, A); c.cap(50, 36, 60, 48, 4, 3, A)
    c.cap(24, 54, 22, 62, 4, 3.5, Bd); c.cap(40, 54, 42, 62, 4, 3.5, Bd)


@design("Grimoire", rim=True)
def grimoire(c):
    # an open spellbook with a fanged spine, pages flapping like wings
    c.poly([(32, 30), (2, 18), (4, 46), (32, 54)], A)                             # covers
    c.poly([(32, 30), (62, 18), (60, 46), (32, 54)], A)
    c.poly([(32, 32), (6, 22), (8, 44), (32, 50)], Xl)                            # pages
    c.poly([(32, 32), (58, 22), (56, 44), (32, 50)], Xl)
    for k in range(5):
        y = 27 + k * 4
        c.line(10, y - 2 + k * 0.3, 28, y + 2, X)
        c.line(36, y + 2, 54, y - 2 + k * 0.3, X)
    c.eye(26, 12, w=4, h=4, mat=E)                                                # floating eyes above
    c.eye(34, 12, w=4, h=4, mat=E)
    c.poly([(30, 52), (34, 52), (32, 60)], A)
    c.poly([(26, 52), (38, 52), (36, 56), (28, 56)], K, sep=False)
    c.px(28, 52, W); c.px(35, 52, W)
    for x, y in ((14, 8), (50, 6), (8, 54), (56, 56)):
        c.rect(x, y, x + 3, y + 4, G, sep=False)                                   # loose runes
    c.ell(18, 36, 3, 3, G, sep=False); c.ell(46, 36, 3, 3, G, sep=False)
    c.line(32, 30, 32, 52, Ad)


@design("Strawman")
def strawman(c):
    c.cap(32, 20, 32, 62, 1.8, 1.8, A)                                             # the pole
    c.cap(4, 28, 60, 28, 1.6, 1.6, A)
    with c.group():
        c.poly([(20, 26), (44, 26), (48, 52), (16, 52)], X)
    c.poly([(20, 26), (8, 28), (6, 34), (20, 34)], X); c.poly([(44, 26), (56, 28), (58, 34), (44, 34)], X)
    for x in range(16, 48, 4):
        c.poly([(x, 50), (x + 2, 58 + (x % 3)), (x + 3, 50)], B)                  # straw spilling
    for x, y in ((4, 32), (6, 36), (58, 32), (56, 36)):
        c.line(x, y, x + (-2 if x < 32 else 2), y + 4, B)
    c.rect(26, 34, 32, 40, Xd, sep=False)                                        # patch
    c.line(26, 34, 32, 40, Xl)
    c.ell(32, 16, 9, 9, B)                                                       # sack head
    c.poly([(18, 10), (46, 10), (40, 4), (32, 0), (24, 4)], A)                    # hat
    c.rect(14, 9, 50, 12, A)
    c.eye(26, 14, w=3, h=3, mat=E, shine=False)
    c.eye(35, 14, w=3, h=3, mat=E, shine=False)
    c.line(25, 21, 39, 21, K)
    for x in range(26, 39, 3):
        c.line(x, 20, x + 1, 22, K)                                                # stitched grin


@design("Tidemother", rim=True)
def tidemother(c):
    # the marsh's guardian: a woman of water and reeds, her skirt a rising wave
    c.poly([(4, 62), (8, 44), (18, 36), (32, 40), (46, 36), (56, 44), (60, 62)], A)
    for k in range(5):
        x = 8 + k * 12
        c.curve([(x, 60), (x + 4, 52), (x + 1, 46)], 1.4, 0.6, Al, sep=False)        # foam crests
    with c.group():
        c.poly([(24, 22), (40, 22), (42, 44), (22, 44)], B)
        c.ell(32, 14, 7, 8, B)
    c.curve([(25, 10), (16, 20), (12, 36), (6, 44)], 4, 1.6, X)                  # reed hair
    c.curve([(39, 10), (48, 20), (52, 36), (58, 44)], 4, 1.6, X)
    c.cap(24, 26, 12, 16, 2.2, 1.6, B); c.cap(40, 26, 52, 16, 2.2, 1.6, B)       # arms raised
    c.ell(12, 14, 3, 3, G); c.ell(52, 14, 3, 3, G)
    c.eye(27, 12, w=3, h=2, shine=False)
    c.eye(34, 12, w=3, h=2, shine=False)
    c.line(28, 19, 28, 26, G); c.line(36, 19, 36, 26, G)                         # tears
    c.ell(32, 32, 3, 3, G, sep=False); c.ell(32, 32, 1.5, 1.5, H, sep=False)
