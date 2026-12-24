#!/usr/bin/env python3
"""Convert the third-party sprite packs into GBA data for MonsterMons.

usage: import_assets.py <extracted-packs-dir> <vex-sheet.png>

The raw packs are NOT kept in the repository (several licenses forbid
redistributing the art on its own). This script writes the converted data:
  src/imported.c / src/imported.h  - battle effects, trainer portraits, hunter frames
  tools/imported_mons.py           - 32x32 and 64x64 indexed sprites for new Monstermons
Run it again whenever the packs change; the outputs are committed.
"""
import os
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ------------------------------------------------------------------ helpers
def load(path, key=None):
    im = Image.open(path).convert("RGBA")
    if key is not None:
        px = im.load()
        for y in range(im.size[1]):
            for x in range(im.size[0]):
                r, g, b, a = px[x, y]
                if abs(r - key[0]) + abs(g - key[1]) + abs(b - key[2]) < 24:
                    px[x, y] = (0, 0, 0, 0)
    return im


def crop_cell(im, x, y, w, h):
    return im.crop((x, y, x + w, y + h))


def fit(im, bw, bh, upscale_max=2, anchor="bottom", resample=Image.NEAREST):
    """Trim to content and scale (nearest, integer when possible) to fit a bw x bh box."""
    bb = im.split()[3].getbbox()
    if not bb:
        return Image.new("RGBA", (bw, bh))
    im = im.crop(bb)
    w, h = im.size
    s = min(bw / w, bh / h)
    if s >= 1:
        s = min(int(s), upscale_max)
    if s != 1:
        im = im.resize((max(1, round(w * s)), max(1, round(h * s))), resample)
    out = Image.new("RGBA", (bw, bh))
    ox = (bw - im.size[0]) // 2
    oy = bh - im.size[1] if anchor == "bottom" else (bh - im.size[1]) // 2
    out.paste(im, (ox, oy), im)
    return out


def quantize(frames, ncolors=15):
    """Quantize a list of RGBA frames to one shared palette; returns (index grids, hex palette)."""
    w = sum(f.size[0] for f in frames)
    h = max(f.size[1] for f in frames)
    strip = Image.new("RGBA", (w, h))
    x = 0
    for f in frames:
        strip.paste(f, (x, 0))
        x += f.size[0]
    data = strip.get_flattened_data() if hasattr(strip, "get_flattened_data") else strip.getdata()
    opaque = [p[:3] for p in data if p[3] >= 128]
    if not opaque:
        opaque = [(0, 0, 0)]
    sample = Image.new("RGB", (len(opaque), 1))
    sample.putdata(opaque)
    q = sample.quantize(colors=ncolors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    pal = (q.getpalette() or [])[: ncolors * 3]
    pal += [0] * (ncolors * 3 - len(pal))
    grids = []
    for f in frames:
        rgb = f.convert("RGB").quantize(palette=q, dither=Image.Dither.NONE)
        idx = rgb.load()
        al = f.split()[3].load()
        g = [[(idx[x, y] + 1) if al[x, y] >= 128 else 0 for x in range(f.size[0])] for y in range(f.size[1])]
        grids.append(g)
    hexpal = ["#000000"] + ["#%02x%02x%02x" % tuple(pal[i * 3:i * 3 + 3]) for i in range(ncolors)]
    while len(hexpal) < 16:
        hexpal.append("#000000")
    return grids, hexpal


def hunterize(im):
    """Recolour the template mannequin as a MonsterMons hunter: crimson coat, dark trousers."""
    import colorsys
    im = im.copy()
    px = im.load()
    bb = im.split()[3].getbbox() or (0, 0, im.size[0], im.size[1])
    waist = bb[1] + (bb[3] - bb[1]) * 0.52
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            r, g, b, a = px[x, y]
            if a < 128:
                continue
            h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
            if s < 0.2:
                continue
            if not (0.18 < h < 0.80):  # leave skin and hair alone
                continue
            base = (0.62, 0.12, 0.20) if y < waist else (0.20, 0.18, 0.24)  # crimson coat / charcoal trousers
            k = 0.45 + l
            px[x, y] = tuple(min(255, int(c * k * 255)) for c in base) + (a,)
    return im


def recolor(im, shirt=None, pants=None, hair=None, waist_split=False):
    """Recolour a sprite by material: light/neutral cloth -> shirt, blue/green cloth -> pants,
    near-black low-saturation -> hair. Each colour keeps the original shading."""
    import colorsys
    im = im.copy()
    px = im.load()
    bb = im.split()[3].getbbox() or (0, 0, im.size[0], im.size[1])
    waist = bb[1] + (bb[3] - bb[1]) * 0.52
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            r, g, b, a = px[x, y]
            if a < 128:
                continue
            h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
            target = None
            if waist_split and s >= 0.2 and 0.18 < h < 0.80:
                target = shirt if y < waist else pants
            elif s < 0.18 and l > 0.55:
                target = shirt
            elif s >= 0.25 and 0.45 < h < 0.80:
                target = pants
            elif s < 0.25 and l < 0.22:
                target = hair
            if target is None:
                continue
            k = 0.35 + l * 1.1
            px[x, y] = tuple(min(255, int(c * k)) for c in target) + (a,)
    return im


def outline(im, col=(18, 14, 24, 255)):
    im = im.copy()
    px = im.load()
    w, h = im.size
    add = []
    for y in range(h):
        for x in range(w):
            if px[x, y][3] >= 128:
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                a, b = x + dx, y + dy
                if 0 <= a < w and 0 <= b < h and px[a, b][3] >= 128:
                    add.append((x, y))
                    break
    for x, y in add:
        px[x, y] = col
    return im


def grid_hex(g):
    return ["".join("%x" % v for v in row) for row in g]


def player_variants(pal):
    """Palette variants for hunter customisation: 4 shirt colours x 3 hair colours."""
    import colorsys
    coats = [(160, 34, 52), (30, 132, 132), (100, 52, 150), (120, 120, 132)]
    hairs = [(110, 70, 40), (225, 225, 238), None]
    out = []
    rgb = [tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in pal]
    for coat in coats:
        for hair in hairs:
            v = []
            for i, (r, g, b) in enumerate(rgb):
                if i == 0:
                    v.append("#000000")
                    continue
                h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
                if s < 0.18 and l > 0.55:
                    k = 0.45 + l * 0.8
                    r2, g2, b2 = (min(255, int(c * k)) for c in coat)
                elif hair and 0.06 < l < 0.25 and (s < 0.3 or h < 0.1 or h > 0.9):
                    k = 0.5 + l * 2.5
                    r2, g2, b2 = (min(255, int(c * k)) for c in hair)
                else:
                    r2, g2, b2 = r, g, b
                v.append("#%02x%02x%02x" % (r2, g2, b2))
            out.append(v)
    return out


def tiles(grid):
    """OBJ 1D order: 8x8 tiles row-major; each tile = 8 u32 words (4bpp)."""
    h, w = len(grid), len(grid[0])
    words = []
    for ty in range(h // 8):
        for tx in range(w // 8):
            for y in range(8):
                v = 0
                for x in range(8):
                    v |= (grid[ty * 8 + y][tx * 8 + x] & 15) << (4 * x)
                words.append(v)
    return words


def rgb15(h):
    h = h.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return (r >> 3) | ((g >> 3) << 5) | ((b >> 3) << 10)


class CWriter:
    def __init__(self):
        self.c = ['// Generated by tools/import_assets.py from third-party sprite packs - do not edit.',
                  '#include "imported.h"', ""]
        self.h = ["// Generated by tools/import_assets.py - do not edit.", "#ifndef IMPORTED_H", "#define IMPORTED_H",
                  "#include <stdint.h>", ""]

    def arr(self, ctype, name, data, per=8, fmt="0x%08X"):
        self.h.append("extern const %s %s[%d];" % (ctype, name, len(data)))
        body = ",\n".join("    " + ",".join(fmt % v for v in data[i:i + per]) for i in range(0, len(data), per))
        self.c.append("const %s %s[%d] = {\n%s\n};" % (ctype, name, len(data), body))

    def define(self, k, v):
        self.h.append("#define %s %s" % (k, v))

    def save(self):
        self.h += ["", "#endif"]
        open(os.path.join(ROOT, "src", "imported.c"), "w").write("\n".join(self.c) + "\n")
        open(os.path.join(ROOT, "src", "imported.h"), "w").write("\n".join(self.h) + "\n")


# ------------------------------------------------------------------ main
def main(src, vex_sheet):
    P = lambda *a: os.path.join(src, *a)
    out = CWriter()

    # ---- battle effects (one shared 16-colour palette) ----
    eff = P("Effects")
    thr = P("Thrust")
    fb = P("Fireballs_by_Weentermakesgames", "Fireballs by Weentermakesgames", "FireballPixelart")
    fx_specs = []  # (name, frames[], wide)

    def vstrip(path, fw, fh, n, cx=None):
        im = load(path)
        frames = []
        for i in range(n):
            f = crop_cell(im, 0, i * fh, fw, fh)
            if f.split()[3].getbbox() is None:
                continue
            if cx is not None:
                f = f.crop((cx - 16, 0, cx + 16, fh))
            frames.append(f)
        return frames

    fx_specs.append(("burst", vstrip(os.path.join(eff, "Effect 1 - Sprite Sheet.png"), 64, 32, 6, cx=32), False))
    fx_specs.append(("star", vstrip(os.path.join(eff, "Effect 2 - Sprite Sheet.png"), 64, 32, 5, cx=32), False))
    fx_specs.append(("slash", vstrip(os.path.join(eff, "Effect 3 - Sprite Sheet.png"), 32, 32, 5), False))
    fx_specs.append(("swirl", vstrip(os.path.join(eff, "Effect 4 - Sprite Sheet.png"), 32, 32, 5), False))
    fx_specs.append(("thrust1", vstrip(os.path.join(thr, "Thrusts 1 SpriteSheet.png"), 64, 32, 6), True))
    fx_specs.append(("thrust2", vstrip(os.path.join(thr, "Thrust 2 SpriteSheet.png"), 64, 32, 6), True))
    fballs = []
    for i in range(0, 24, 4):
        p = os.path.join(fb, "PixelartFireBall-%d.png" % (i + 1))
        if os.path.exists(p):
            fballs.append(fit(load(p), 32, 32, upscale_max=1, anchor="center", resample=Image.LANCZOS))
    fx_specs.append(("fireball", fballs, False))

    all_frames = [f for _, frames, _ in fx_specs for f in frames]
    grids, pal = quantize(all_frames)
    words, table = [], []
    gi = 0
    for name, frames, wide in fx_specs:
        first_tile = len(words) // 8
        per = 32 if wide else 16
        for _ in frames:
            words += tiles(grids[gi])
            gi += 1
        table += [first_tile, len(frames), 1 if wide else 0]
        out.define("IFX_%s" % name.upper(), len(table) // 3 - 1)
    out.define("IFX_COUNT", len(fx_specs))
    out.arr("uint32_t", "ifx_tiles", words)
    out.arr("uint16_t", "ifx_table", table, per=3, fmt="%d")
    out.arr("uint16_t", "ifx_pal", [rgb15(c) for c in pal], per=16, fmt="0x%04X")

    # ---- trainer portraits (64x64, facing right; the game flips them) ----
    sms = P("SMS_BRAWLER_Character_Renegade_FREE_FILES", "SMS BRAWLER Character Renegade FREE FILES")
    nes = P("NES_BRAWLER_Character_Renegade_FREE_FILES", "NES BRAWLER Character Renegade FREE FILES")
    yel = P("yellowman_-_animated_character", "yellowman - animated character", "png sequence", "idle")
    yframes = sorted(os.listdir(yel))
    portraits = [
        ("vex", fit(crop_cell(load(vex_sheet, key=(27, 102, 147)), 0, 0, 64, 128), 64, 64, resample=Image.LANCZOS)),
        ("grunt", fit(crop_cell(load(os.path.join(sms, "Renegade_Idle_1_strip4.png")), 0, 0, 16, 32), 64, 64)),
        ("hunter", fit(crop_cell(load(os.path.join(nes, "NES_Renegade_Idle_1_strip4.png")), 0, 0, 16, 32), 64, 64)),
        ("knight", fit(crop_cell(load(P("Char_3", "Char_3.png")), 0, 0, 64, 64), 64, 64)),
        ("warden", fit(crop_cell(load(P("Char_3", "Char_3_No_Armor.png")), 0, 0, 64, 64), 64, 64)),
        ("scifi", fit(crop_cell(load(P("sci-fi_hero_asset_pack", "sci-fi hero asset pack", "science-fiction hero.png")),
                                0, 0, 64, 64), 64, 64)),
        ("council", fit(load(os.path.join(yel, yframes[0])), 64, 64, resample=Image.LANCZOS)),
    ]
    pw, pp = [], []
    for i, (name, im) in enumerate(portraits):
        g, p = quantize([im])
        pw += tiles(g[0])
        pp += [rgb15(c) for c in p]
        out.define("PORTRAIT_%s" % name.upper(), i)
    out.define("PORTRAIT_COUNT", len(portraits))
    out.arr("uint32_t", "portrait_tiles", pw)
    out.arr("uint16_t", "portrait_pals", pp, per=16, fmt="0x%04X")

    split = P("Split_animations", "Split animations")

    # ---- overworld cast: 16x32 sprites, 9 frames each (down x3, up x3, side x3; side faces right) ----
    vexim = load(vex_sheet, key=(27, 102, 147))
    male_idle = load(os.path.join(split, "Male_spritesheet_idle.png"))
    male_run = load(os.path.join(split, "Male_spritesheet_run.png"))
    char3 = load(P("Char_3", "Char_3.png"))
    char3n = load(P("Char_3", "Char_3_No_Armor.png"))
    scifi = load(P("sci-fi_hero_asset_pack", "sci-fi hero asset pack", "science-fiction hero.png"))
    sms_idle = load(os.path.join(sms, "Renegade_Idle_1_strip4.png"))
    sms_walk = load(os.path.join(sms, "Renegade_Walk_1_strip4.png"))
    nes_idle = load(os.path.join(nes, "NES_Renegade_Idle_1_strip4.png"))
    nes_walk = load(os.path.join(nes, "NES_Renegade_Walk_1_strip4.png"))

    def cell(im, c, r, w, h):
        return crop_cell(im, c * w, r * h, w, h)

    def scale_for(ref, box_h=32):
        bb = ref.split()[3].getbbox()
        return min(1.0, box_h / (bb[3] - bb[1]), 16 / (bb[2] - bb[0]))

    def small(im, box_h=32, big=False, scale=None):
        if scale is not None:
            bb = im.split()[3].getbbox()
            im = im.crop(bb)
            if scale != 1:
                im = im.resize((max(1, round(im.size[0] * scale)), max(1, round(im.size[1] * scale))), Image.LANCZOS)
            f = Image.new("RGBA", (16, box_h))
            f.paste(im, ((16 - im.size[0]) // 2, box_h - im.size[1]), im)
            f = f.crop((0, 0, 16, box_h))
        else:
            f = fit(im, 16, box_h, upscale_max=1, resample=Image.LANCZOS if big else Image.NEAREST)
        if box_h < 32:
            full = Image.new("RGBA", (16, 32))
            full.paste(f, (0, 32 - box_h), f)
            f = full
        return outline(f) if big else f

    def frames3(idle, w1, w2):
        return [idle, w1, w2]

    def renegade(idle, walk, box_h=32, **rc):
        i = small(cell(idle, 0, 0, 16, 32), box_h)
        a = small(cell(walk, 1, 0, 16, 32), box_h)
        b = small(cell(walk, 3, 0, 16, 32), box_h)
        if rc:
            i, a, b = (recolor(x, **rc) for x in (i, a, b))
        side = frames3(i, a, b)
        return side + side + side

    def male(**rc):
        sc = scale_for(cell(male_idle, 0, 0, 128, 128), 31)
        i = small(cell(male_idle, 0, 0, 128, 128), big=True, scale=sc)
        a = small(cell(male_run, 2, 0, 128, 128), big=True, scale=sc)
        b = small(cell(male_run, 6, 0, 128, 128), big=True, scale=sc)
        i, a, b = (recolor(x, waist_split=True, **rc) for x in (i, a, b))
        side = frames3(i, a, b)
        return side + side + side

    def char3_set(sheet):
        sc = scale_for(cell(sheet, 0, 0, 64, 64), 31)
        i = small(cell(sheet, 0, 0, 64, 64), big=True, scale=sc)
        a = small(cell(sheet, 3, 0, 64, 64), big=True, scale=sc)
        b = small(cell(sheet, 6, 0, 64, 64), big=True, scale=sc)
        side = frames3(i, a, b)
        return side + side + side

    def vex_set():
        sc = scale_for(cell(vexim, 0, 0, 64, 128), 31)
        i = small(cell(vexim, 0, 0, 64, 128), big=True, scale=sc)
        a = small(cell(vexim, 1, 2, 64, 128), big=True, scale=sc)
        b = small(cell(vexim, 4, 2, 64, 128), big=True, scale=sc)
        bi = small(cell(vexim, 0, 3, 64, 128), big=True, scale=sc)
        ba = small(cell(vexim, 0, 8, 64, 128), big=True, scale=sc)
        bb = small(cell(vexim, 1, 8, 64, 128), big=True, scale=sc)
        return [i, a, b, bi, ba, bb, i, a, b]

    def scifi_set(**rc):
        i = small(cell(scifi, 0, 0, 64, 64))
        a = small(cell(scifi, 2, 3, 64, 64))
        b = small(cell(scifi, 8, 3, 64, 64))
        if rc:
            i, a, b = (recolor(x, **rc) for x in (i, a, b))
        side = frames3(i, a, b)
        return side + side + side

    # the hunter you play: SMS Renegade, plus battle frames that share its palette
    player_frames = renegade(sms_idle, sms_walk)
    hunter_battle = [fit(cell(sms_idle, 0, 0, 16, 32), 64, 64)]
    for f in ("Renegade_Punch_1.png", "Renegade_Punch_2.png", "Renegade_Kick_2.png"):
        hunter_battle.append(fit(load(os.path.join(sms, f)), 64, 64))
    pg, ppal = quantize(player_frames + hunter_battle)
    player_grids, hunter_grids = pg[:9], pg[9:]

    cast = [
        ("player", None),
        ("vex", vex_set()),
        ("ash", char3_set(char3n)),
        ("man", male(shirt=(70, 110, 60), pants=(92, 64, 40))),
        ("woman", male(shirt=(130, 60, 130), pants=(60, 40, 70))),
        ("grunt", renegade(nes_idle, nes_walk, shirt=(235, 220, 160), pants=(230, 228, 220))),
        ("mira", scifi_set()),
        ("wren", male(shirt=(235, 232, 240), pants=(200, 40, 56))),
        ("solenne", char3_set(char3)),
        ("kid", renegade(sms_idle, sms_walk, box_h=26, shirt=(200, 50, 50), pants=(60, 90, 150))),
        ("hunter", renegade(nes_idle, nes_walk)),
        ("keeper", male(shirt=(40, 60, 110), pants=(40, 40, 60))),
    ]
    lines = ['"""Generated by tools/import_assets.py from third-party sprite packs - do not edit."""', "",
             "PEOPLE = {"]
    for pid, frames in cast:
        if pid == "player":
            grids, pal = player_grids, ppal
        else:
            grids, pal = quantize(frames)
        lines.append("    %r: {\"pal\": %r, \"frames\": %r}," % (pid, pal, [grid_hex(g) for g in grids]))
    lines.append("}")
    lines.append("PLAYER_VARIANTS = %r" % (player_variants(ppal),))
    open(os.path.join(ROOT, "tools", "imported_people.py"), "w").write("\n".join(lines) + "\n")

    # ---- title-screen lineup: Vex, your hunter and the knight standing together ----
    lineup = Image.new("RGBA", (120, 72))
    hero = cell(sms_idle, 0, 0, 16, 32)
    hero = hero.crop(hero.split()[3].getbbox())
    hero = hero.resize((hero.size[0] * 2, hero.size[1] * 2), Image.NEAREST)
    vexs = cell(vexim, 0, 0, 64, 128)
    vexs = vexs.crop(vexs.split()[3].getbbox())
    vexs = vexs.resize((round(vexs.size[0] * 64 / vexs.size[1]), 64), Image.LANCZOS)
    kn = cell(char3, 0, 0, 64, 64)
    kn = kn.crop(kn.split()[3].getbbox())
    kn = kn.resize((round(kn.size[0] * 62 / kn.size[1]), 62), Image.NEAREST)
    kn = kn.transpose(Image.FLIP_LEFT_RIGHT)
    lineup.paste(vexs, (4, 72 - vexs.size[1]), vexs)
    lineup.paste(kn, (78, 72 - kn.size[1]), kn)
    lineup.paste(hero, (44, 72 - hero.size[1]), hero)
    lineup.save(os.path.join(ROOT, "tools", "imported_title.png"))

    # battle hunter now shares the overworld player's palette
    hw = []
    for gr in hunter_grids:
        hw += tiles(gr)
    hframes = hunter_battle
    out.define("HUNTER_FRAMES", len(hframes))
    out.arr("uint32_t", "hunter_tiles", hw)
    out.arr("uint16_t", "hunter_pal", [rgb15(c) for c in ppal], per=16, fmt="0x%04X")
    out.save()

    # ---- new Monstermons from the Fantasy Enemy Pack (32x32 battle sprites) ----
    fe = P("Free_Fantasy_Enemy_Pack_1", "Free Fantasy Enemy Pack 1", "With Outlines")
    mons = [("Hexshade", "CursedSpirit.png"), ("Stormwisp", "CloudMonster.png"), ("Gourdghast", "Pumpkin.png")]
    lines = ['"""Generated by tools/import_assets.py from the Free Fantasy Enemy Pack - do not edit."""', "", "MONS = ["]
    for name, f in mons:
        src = crop_cell(load(os.path.join(fe, f)), 0, 0, 112, 112)
        big = fit(src, 62, 62, resample=Image.LANCZOS)
        im64 = Image.new("RGBA", (64, 64)); im64.paste(big, (1, 1), big)
        im = fit(src, 32, 32, resample=Image.LANCZOS)
        g, p = quantize([im, im64])
        rows = ["".join("%x" % v for v in row) for row in g[0]]
        rows64 = ["".join("%x" % v for v in row) for row in g[1]]
        lines.append("    {\"name\": %r, \"pal\": %r, \"rows\": %r, \"rows64\": %r}," % (name, p, rows, rows64))
    lines.append("]")
    open(os.path.join(ROOT, "tools", "imported_mons.py"), "w").write("\n".join(lines) + "\n")
    print("imported: %d effect frames, %d portraits, %d hunter frames, %d monsters" %
          (len(all_frames), len(portraits), len(hframes), len(mons)))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
