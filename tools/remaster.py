"""Remaster pass for Monstermon sprites, in the style of the Free Fantasy Enemy Pack.

Each design is rasterised natively at 64x64 (and 32x32 for small views), then relit:
a height field from the distance to each part's outline gives every part a rounded
volume, lit from the top-left with a five-step body ramp (hue-shifted shadows,
warm highlights), plus a rim of the creature's glow colour on the moonlit edge.

Palette layout (new): 0 clear, 1 outline, 2-6 body (deep..highlight),
7-9 accent, 10-12 extra, 13 white, 14 eye, 15 glow.
"""
import colorsys
import math

# old role index -> (material, level)
OLD = {1: ("out", 0), 10: ("out", 0), 2: ("body", 1), 3: ("body", 2), 4: ("body", 3),
       5: ("acc", 0), 6: ("acc", 1), 7: ("acc", 2), 11: ("ext", 0), 12: ("ext", 1), 13: ("ext", 2),
       8: ("white", 0), 15: ("white", 0), 9: ("eye", 0), 14: ("glow", 0)}
BASE = {"out": 1, "body": 2, "acc": 7, "ext": 10, "white": 13, "eye": 14, "glow": 15}
LEVELS = {"body": 5, "acc": 3, "ext": 3}
LIGHT = (-0.55, -0.75, 0.62)


def _rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _hex(c):
    return "#%02x%02x%02x" % tuple(max(0, min(255, int(round(v)))) for v in c)


def _mix(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def _shift(c, dh, ds=0.0, dl=0.0):
    h, l, s = colorsys.rgb_to_hls(*(v / 255 for v in c))
    r, g, b = colorsys.hls_to_rgb((h + dh) % 1, max(0, min(1, l + dl)), max(0, min(1, s + ds)))
    return (r * 255, g * 255, b * 255)


def palette(old):
    """Build the 16-colour remastered palette from an old role palette."""
    o = [_rgb(c) for c in old]
    out_c = _mix(o[1], (10, 6, 22), 0.35)
    d, m, l = o[2], o[3], o[4]
    deep = _shift(_mix(d, (24, 14, 48), 0.45), 0.02, 0.05)          # cool, hue-shifted shadow
    hi = _mix(_shift(l, -0.02, 0.0, 0.08), (255, 246, 220), 0.35)    # warm highlight
    pal = [(0, 0, 0), out_c, deep, d, m, l, hi, o[5], o[6], o[7], o[11], o[12], o[13], o[8], o[9], o[14]]
    return [_hex(c) for c in pal]


def relight(H, rim=False):
    """H: RxR grid of old role indices -> RxR grid of new palette indices."""
    R = len(H)
    S = R // 32
    solid = [[H[y][x] not in (0, 1, 10) for x in range(R)] for y in range(R)]
    # distance (in pixels) to the nearest outline/empty pixel, per part
    INF = 99
    d = [[0 if not solid[y][x] else INF for x in range(R)] for y in range(R)]
    for y in range(R):
        for x in range(R):
            if d[y][x]:
                up = d[y - 1][x] if y else 0
                lf = d[y][x - 1] if x else 0
                ul = d[y - 1][x - 1] if x and y else 0
                ur = d[y - 1][x + 1] if y and x + 1 < R else 0
                d[y][x] = min(d[y][x], up + 1, lf + 1, ul + 1.41, ur + 1.41)
    for y in range(R - 1, -1, -1):
        for x in range(R - 1, -1, -1):
            if d[y][x]:
                dn = d[y + 1][x] if y + 1 < R else 0
                rt = d[y][x + 1] if x + 1 < R else 0
                dr = d[y + 1][x + 1] if y + 1 < R and x + 1 < R else 0
                dl = d[y + 1][x - 1] if y + 1 < R and x else 0
                d[y][x] = min(d[y][x], dn + 1, rt + 1, dr + 1.41, dl + 1.41)
    D = 4.0 * S

    def height(x, y):
        if not (0 <= x < R and 0 <= y < R) or not solid[y][x]:
            return 0.0
        t = min(d[y][x], D) / D
        return math.sqrt(1 - (1 - t) ** 2)

    L = LIGHT
    ln = math.sqrt(sum(v * v for v in L))
    L = tuple(v / ln for v in L)
    out = [[0] * R for _ in range(R)]
    for y in range(R):
        for x in range(R):
            v = H[y][x]
            if v == 0:
                continue
            mat, lvl = OLD.get(v, ("body", 2))
            if mat not in LEVELS:
                out[y][x] = BASE[mat]
                continue
            gx = (height(x + 1, y) - height(x - 1, y)) * D / (2 * S)
            gy = (height(x, y + 1) - height(x, y - 1)) * D / (2 * S)
            nx, ny, nz = -gx, -gy, 1.0
            nl = math.sqrt(nx * nx + ny * ny + nz * nz)
            nx, ny, nz = nx / nl, ny / nl, nz / nl
            lam = nx * L[0] + ny * L[1] + nz * L[2]
            n = LEVELS[mat]
            base = lvl / (4 if mat == "body" else 2)
            val = 0.55 * base + 0.45 * 0.5 + 0.95 * (lam - L[2])
            k = max(0, min(n - 1, int(round(val * (n - 1)))))
            if mat == "body" and k == n - 1 and lam < L[2] + 0.12:
                k = n - 2      # the brightest step only on surfaces that face the light
            # moonlit rim on edges facing away from the light
            if rim and d[y][x] <= 1.0 * S - 0.5 and nx > 0.45 and ny > -0.2 and mat == "body":
                out[y][x] = BASE["glow"]
                continue
            out[y][x] = BASE[mat] + k
    return out
