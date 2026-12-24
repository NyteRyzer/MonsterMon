"""64x64 creature toolkit and the remastered Monstermon designs.

Designs paint flat materials; tools/remaster.py turns them into lit, volumetric pixel art.
Every primitive is its own "part": where a later part overlaps an earlier one, a 1px line is
drawn on the part behind, so limbs, wings and heads read clearly (the Fantasy Enemy Pack look).
Use `with c.group():` to fuse several shapes into one part, and sep=False for surface details.

Material codes (old palette roles, mapped by remaster.py):
  O outline/dark line   B body (Bd dark, Bl light)   A accent (Ad, Al)   X extra (Xd, Xl)
  W white   E eye glow   K mouth/pupil dark   G glow   H highlight
"""
import math
from contextlib import contextmanager

R = 64
O, Bd, B, Bl, Ad, A, Al, W, E, K, Xd, X, Xl, G, H = 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15


class Canvas:
    def __init__(self):
        self.m = [[0] * R for _ in range(R)]
        self.p = [[0] * R for _ in range(R)]   # part id per pixel; -1 = surface detail
        self.next_part = 1
        self._group = None
        self.rim = False

    # ---- parts
    @contextmanager
    def group(self):
        self._group = self.next_part
        self.next_part += 1
        yield
        self._group = None

    def _pid(self, sep):
        if not sep:
            return -1
        if self._group is not None:
            return self._group
        self.next_part += 1
        return self.next_part - 1

    def _fill(self, test, box, mat, sep=True):
        pid = self._pid(sep)
        x0, y0, x1, y1 = box
        for y in range(max(0, int(y0) - 1), min(R, int(y1) + 2)):
            for x in range(max(0, int(x0) - 1), min(R, int(x1) + 2)):
                if test(x + .5, y + .5):
                    self.m[y][x] = mat
                    self.p[y][x] = pid

    # ---- shapes
    def ell(self, cx, cy, rx, ry, mat, rot=0.0, sep=True):
        ca, sa = math.cos(rot), math.sin(rot)
        r = max(rx, ry)

        def t(x, y):
            dx, dy = x - cx, y - cy
            u, v = dx * ca + dy * sa, -dx * sa + dy * ca
            return (u / rx) ** 2 + (v / ry) ** 2 <= 1
        self._fill(t, (cx - r, cy - r, cx + r, cy + r), mat, sep)

    def poly(self, pts, mat, sep=True):
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        n = len(pts)

        def t(px, py):
            inside, j = False, n - 1
            for i in range(n):
                xi, yi = pts[i]
                xj, yj = pts[j]
                if (yi > py) != (yj > py) and px < (xj - xi) * (py - yi) / (yj - yi + 1e-9) + xi:
                    inside = not inside
                j = i
            return inside
        self._fill(t, (min(xs), min(ys), max(xs), max(ys)), mat, sep)

    def cap(self, x0, y0, x1, y1, r0, r1, mat, sep=True):
        """Tapered capsule from (x0,y0) radius r0 to (x1,y1) radius r1."""
        dx, dy = x1 - x0, y1 - y0
        ll = dx * dx + dy * dy or 1e-9

        def t(x, y):
            u = max(0.0, min(1.0, ((x - x0) * dx + (y - y0) * dy) / ll))
            qx, qy = x0 + dx * u - x, y0 + dy * u - y
            r = r0 + (r1 - r0) * u
            return qx * qx + qy * qy <= r * r
        r = max(r0, r1)
        self._fill(t, (min(x0, x1) - r, min(y0, y1) - r, max(x0, x1) + r, max(y0, y1) + r), mat, sep)

    def curve(self, pts, r0, r1, mat, sep=True, steps=24):
        """Smooth tapered stroke through control points (Catmull-Rom)."""
        samples = _spline(pts, steps)
        n = len(samples)
        with self._maybe_group(sep):
            for i in range(n - 1):
                a, b = samples[i], samples[i + 1]
                ra = r0 + (r1 - r0) * i / (n - 1)
                rb = r0 + (r1 - r0) * (i + 1) / (n - 1)
                self.cap(a[0], a[1], b[0], b[1], ra, rb, mat, sep)

    @contextmanager
    def _maybe_group(self, sep):
        if sep and self._group is None:
            with self.group():
                yield
        else:
            yield

    def horn(self, x0, y0, x1, y1, bend, r0, mat, sep=True):
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        nx, ny = -(y1 - y0), x1 - x0
        nl = math.hypot(nx, ny) or 1
        self.curve([(x0, y0), (mx + nx / nl * bend, my + ny / nl * bend), (x1, y1)], r0, 0.5, mat, sep)

    def wing(self, sx, sy, tips, mat, bone=None, scallop=2.5, sep=True):
        """Bat wing: membrane from the shoulder through finger tips, scalloped between them."""
        pts = [(sx, sy)]
        for i, (tx, ty) in enumerate(tips):
            pts.append((tx, ty))
            if i + 1 < len(tips):
                nx, ny = tips[i + 1]
                mx, my = (tx + nx) / 2, (ty + ny) / 2
                # pull the edge back toward the shoulder between fingers
                pts.append((mx + (sx - mx) * scallop / 10, my + (sy - my) * scallop / 10))
        pts.append((sx + (tips[-1][0] - sx) * 0.15, sy + (tips[-1][1] - sy) * 0.6))
        with self._maybe_group(sep):
            self.poly(pts, mat, sep)
            if bone:
                for tx, ty in tips:
                    self.cap(sx, sy, tx, ty, 1.2, 0.5, bone, sep)

    def spikes(self, pts, length, mat, width=2.0, sep=True, outward=(0, -1)):
        for (x, y) in pts:
            ox, oy = outward
            px, py = -oy, ox
            self.poly([(x - px * width, y - py * width), (x + ox * length, y + oy * length),
                       (x + px * width, y + py * width)], mat, sep)

    def flame(self, x, y, h, w, mat=G, core=H, lean=0.0, sep=True):
        """Flickering flame rising from (x, y): three tongues around a bright core."""
        with self._maybe_group(sep):
            self.poly([(x - w, y), (x - w * 0.9, y - h * 0.45), (x - w * 0.45 + lean * 0.5, y - h * 0.7),
                       (x - w * 0.2 + lean * 0.7, y - h * 0.5), (x + lean, y - h), (x + w * 0.35 + lean * 0.6, y - h * 0.55),
                       (x + w * 0.6 + lean * 0.5, y - h * 0.75), (x + w * 0.95, y - h * 0.35), (x + w, y)], mat, sep)
        self.poly([(x - w * 0.5, y), (x - w * 0.3, y - h * 0.35), (x + lean * 0.6, y - h * 0.65),
                   (x + w * 0.35, y - h * 0.3), (x + w * 0.5, y)], core, sep=False)

    def rect(self, x0, y0, x1, y1, mat, sep=True):
        self._fill(lambda x, y: x0 <= x < x1 and y0 <= y < y1, (x0, y0, x1, y1), mat, sep)

    # ---- details (no part lines)
    def px(self, x, y, mat):
        x, y = int(x), int(y)
        if 0 <= x < R and 0 <= y < R:
            self.m[y][x] = mat
            self.p[y][x] = -1

    def line(self, x0, y0, x1, y1, mat, w=1):
        n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
        for i in range(n + 1):
            t = i / n
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            for a in range(w):
                for b in range(w):
                    self.px(x + a - w // 2, y + b - w // 2, mat)

    def eye(self, x, y, mat=E, w=2, h=2, pupil=True, slit=False, shine=True):
        """Glowing eye with a dark socket rim."""
        for yy in range(y - 1, y + h + 1):
            for xx in range(x - 1, x + w + 1):
                if self.m[yy][xx] not in (0,):
                    self.px(xx, yy, K)
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.px(xx, yy, mat)
        if slit:
            for yy in range(y, y + h):
                self.px(x + w // 2, yy, K)
        elif pupil and w * h >= 6:
            self.px(x + w - 1, y + h - 1, K)
        if shine:
            self.px(x, y, W)

    def fangs(self, x, y, n=2, gap=3, length=2):
        for i in range(n):
            for k in range(length):
                self.px(x + i * gap, y + k, W)

    def mouth(self, x0, x1, y, teeth=True, open_=2):
        for yy in range(y, y + open_):
            for xx in range(x0, x1):
                self.px(xx, yy, K)
        if teeth:
            for xx in range(x0, x1, 2):
                self.px(xx, y, W)

    def mirror(self, keep_right=False):
        for y in range(R):
            for x in range(R // 2):
                if keep_right:
                    self.m[y][x], self.p[y][x] = self.m[y][R - 1 - x], self.p[y][R - 1 - x]
                else:
                    self.m[y][R - 1 - x], self.p[y][R - 1 - x] = self.m[y][x], self.p[y][x]

    def recolor(self, src, dst, region=None):
        for y in range(R):
            for x in range(R):
                if self.m[y][x] == src and (region is None or region(x, y)):
                    self.m[y][x] = dst

    # ---- finish
    def finish(self):
        m, p = self.m, self.p
        # separation lines on the part behind wherever a later part overlaps it
        lines = []
        for y in range(R):
            for x in range(R):
                if m[y][x] in (0, O) or p[y][x] <= 0:
                    continue
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    a, b = x + dx, y + dy
                    if 0 <= a < R and 0 <= b < R and p[b][a] > p[y][x] and m[b][a] not in (0, O):
                        lines.append((x, y))
                        break
        for x, y in lines:
            m[y][x] = O
        # silhouette outline
        add = []
        for y in range(R):
            for x in range(R):
                if m[y][x] == 0:
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        a, b = x + dx, y + dy
                        if 0 <= a < R and 0 <= b < R and m[b][a] not in (0, O):
                            add.append((x, y))
                            break
        for x, y in add:
            m[y][x] = O
        return m


def _spline(pts, steps):
    if len(pts) == 2:
        return [(pts[0][0] + (pts[1][0] - pts[0][0]) * i / steps, pts[0][1] + (pts[1][1] - pts[0][1]) * i / steps)
                for i in range(steps + 1)]
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    seg = len(pts) - 1
    per = max(4, steps // seg)
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(per):
            t = k / per
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in range(2)))
    out.append(pts[-1])
    return out


DESIGNS = {}


def design(name, rim=False):
    def deco(fn):
        def run():
            c = Canvas()
            c.rim = rim
            fn(c)
            return c.finish(), rim
        DESIGNS[name] = run
        return fn
    return deco
