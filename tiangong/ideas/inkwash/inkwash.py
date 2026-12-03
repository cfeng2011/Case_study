#!/usr/bin/env python3
"""墨韵云阙 —— 水墨随《云阙》生长的 192 秒无缝循环画面.

每个音在宣纸上留下一笔：古筝=墨滴/点苔，箫=连绵笔触(山脊、鹤迹)，古琴低音=远山湿笔，
古琴泛音=留白微光，编钟=朱印/日晕/灯火，碰铃=金点，笙=赭石/花青/石青铺染。
末段整幅画被云雾吞没，第 5760 帧回到第 0 帧的空白宣纸。

实现：所有"墨迹"预先计算为 (显现时间图 R, 墨量图 D)；第 t 秒某像素的墨量 = D * ramp((t-R)/τ)。
因此任意帧都可独立渲染（可多进程并行），且严格对齐时间轴。

用法：
  python3 inkwash.py preview 0 40 100 150 175 --scale 0.5   # 预览若干时刻 → previews/
  python3 inkwash.py render --out inkwash_192s.mp4 --workers 4
  python3 inkwash.py render --start 140 --dur 10 --out test.mp4
"""
import argparse, json, math, os, subprocess, sys, time
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1920, 1080
FPS = 30
LOOP = 192.0
NFRAMES = int(LOOP * FPS)
INF = np.float32(1e9)
LW, LH = 480, 270           # 低分辨率层（色彩铺染、云雾）
GW, GH = 960, 540           # 光点层
FONT = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"

EV = json.load(open(os.path.join(HERE, "yunque_events.json")))
E = EV["events"]

# 吸收系数 (Beer–Lambert)：out = paper * exp(-Σ k*c)
K_INK = np.array([2.35, 2.25, 2.05], np.float32)     # 偏冷的松烟墨
K_OCHRE = np.array([0.35, 0.95, 1.9], np.float32)    # 赭石
K_INDIGO = np.array([1.7, 0.95, 0.45], np.float32)   # 花青
K_CYAN = np.array([1.5, 0.55, 0.85], np.float32)     # 石青(淡)
K_VERM = np.array([0.12, 1.9, 2.1], np.float32)      # 朱砂
K_SEAL = np.array([0.18, 2.6, 2.4], np.float32)      # 印泥
GLOW_COL = np.array([1.0, 0.86, 0.58], np.float32)


# ----------------------------------------------------------------------------- 工具
def noise2(h, w, cell, seed, octaves=4, persist=0.5):
    rng = np.random.default_rng(seed)
    out = np.zeros((h, w), np.float32); amp = 1.0; tot = 0.0
    for _ in range(octaves):
        gh, gw = max(2, int(h / cell) + 2), max(2, int(w / cell) + 2)
        g = rng.random((gh, gw)).astype(np.float32)
        out += amp * cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)
        tot += amp; amp *= persist; cell /= 2.0
        if cell < 1.5: break
    return out / tot


def noise1(n, cell, seed, octaves=3):
    rng = np.random.default_rng(seed)
    x = np.arange(n, dtype=np.float32); out = np.zeros(n, np.float32); amp = 1; tot = 0
    for _ in range(octaves):
        m = int(n / cell) + 3
        g = rng.random(m).astype(np.float32) * 2 - 1
        xp = np.arange(m) * cell
        out += amp * np.interp(x, xp, g); tot += amp; amp *= 0.5; cell /= 2
    return out / tot


def smooth1(a, sigma):
    if sigma <= 0: return a
    r = int(3 * sigma) + 1
    k = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma) ** 2); k /= k.sum()
    return np.convolve(np.pad(a, r, mode="edge"), k, mode="valid")


def sstep(x):
    x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)


# ----------------------------------------------------------------------------- 宣纸
def make_paper():
    rng = np.random.default_rng(1)
    base = np.array([0.935, 0.905, 0.842], np.float32)
    n1 = noise2(H, W, 220, 11, 5) - 0.5
    n2 = noise2(H, W, 18, 12, 3) - 0.5
    fib = np.zeros((H, W), np.float32)
    for _ in range(4200):                    # 宣纸纤维
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        L = rng.uniform(8, 40); a = rng.normal(0, 0.6)
        pts = []
        for s in np.linspace(0, 1, 6):
            pts.append((x + math.cos(a + s * rng.normal(0, .4)) * L * s, y + math.sin(a) * L * s))
        cv2.polylines(fib, [np.int32(np.array(pts) * 4)], False, float(rng.choice([-1, 1]) * rng.uniform(.4, 1)), 1, cv2.LINE_8, 2)
    fib = cv2.GaussianBlur(fib, (0, 0), 0.7)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vig = 1 - 0.10 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) ** 1.5
    lum = (1 + 0.035 * n1 + 0.02 * n2 + 0.025 * fib) * vig
    paper = base[None, None, :] * lum[..., None]
    fiber = np.clip(2.2 * n2 + 0.8 * fib, -1, 1).astype(np.float32)   # 用于调制墨的渗化
    return paper.astype(np.float32), fiber


PAPER, FIBER = make_paper()


# ----------------------------------------------------------------------------- 墨层
class Group:
    """一组墨迹：bbox 内的显现时间图 R 与墨量图 D."""
    def __init__(self, name, x0, y0, x1, y1, ramp=0.6, kind="ink"):
        self.name, self.kind, self.ramp = name, kind, ramp
        self.x0, self.y0 = max(0, int(x0)), max(0, int(y0))
        self.x1, self.y1 = min(W, int(x1)), min(H, int(y1))
        h, w = self.y1 - self.y0, self.x1 - self.x0
        self.R = np.full((h, w), INF, np.float32)
        self.D = np.zeros((h, w), np.float32)

    def sl(self, x0, y0, x1, y1):
        """global bbox → (local slice tuple, clipped global coords)"""
        x0, y0 = max(int(x0), self.x0), max(int(y0), self.y0)
        x1, y1 = min(int(x1), self.x1), min(int(y1), self.y1)
        if x1 <= x0 or y1 <= y0: return None
        return (slice(y0 - self.y0, y1 - self.y0), slice(x0 - self.x0, x1 - self.x0)), (x0, y0, x1, y1)

    def merge(self, gx0, gy0, Rp, Dp):
        h, w = Rp.shape
        r = self.sl(gx0, gy0, gx0 + w, gy0 + h)
        if r is None: return
        (sy, sx), (x0, y0, x1, y1) = r
        ps = (slice(y0 - gy0, y1 - gy0), slice(x0 - gx0, x1 - gx0))
        np.minimum(self.R[sy, sx], Rp[ps], out=self.R[sy, sx])
        self.D[sy, sx] += Dp[ps]

    def finalize(self, fiber=True):
        m = self.R < INF * 0.5
        if not m.any():
            self.empty = True; return self
        self.empty = False
        ys, xs = np.where(m | (self.D != 0))
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        self.R, self.D = self.R[y0:y1, x0:x1].copy(), self.D[y0:y1, x0:x1].copy()
        self.x0 += x0; self.y0 += y0; self.x1 = self.x0 + (x1 - x0); self.y1 = self.y0 + (y1 - y0)
        if fiber and self.kind == "ink":
            f = FIBER[self.y0:self.y1, self.x0:self.x1]
            self.D *= np.where(self.D > 0, 1 + 0.22 * f, 1)
        self.D[self.R >= INF * 0.5] = 0
        self.rmin = float(self.R[self.R < INF * 0.5].min())
        self.rmax = float(self.R[self.R < INF * 0.5].max())
        self.inv = 1.0 / self.ramp
        return self

    def value(self, t):
        if self.empty or t < self.rmin: return None
        if t >= self.rmax + self.ramp: return self.D
        a = np.clip((t - self.R) * self.inv, 0, 1)
        return self.D * (a * a * (3 - 2 * a))


def stroke_pts(points, n=None, step=1.5):
    """polyline (控制点) → Catmull-Rom 平滑密集点."""
    P = np.asarray(points, np.float32)
    if len(P) == 2:
        L = np.linalg.norm(P[1] - P[0]); m = max(2, int(L / step))
        s = np.linspace(0, 1, m)[:, None]; return P[0] * (1 - s) + P[1] * s
    P = np.vstack([P[0] * 2 - P[1], P, P[-1] * 2 - P[-2]])
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        L = np.linalg.norm(p2 - p1); m = max(2, int(L / step))
        for s in np.linspace(0, 1, m, endpoint=False):
            s2, s3 = s * s, s * s * s
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * s + (2 * p0 - 5 * p1 + 4 * p2 - p3) * s2 + (-p0 + 3 * p1 - 3 * p2 + p3) * s3))
    out.append(P[-2])
    return np.array(out, np.float32)


def brush(g, pts, ts, ws, dens, dry=0.35, seed=0, wet=0.0, nb=None):
    """毛笔笔触：多根笔毫（枯笔飞白）+ 沿路径的显现时间."""
    pts = np.asarray(pts, np.float32); N = len(pts)
    ts = np.broadcast_to(np.asarray(ts, np.float32), (N,)); ws = np.broadcast_to(np.asarray(ws, np.float32), (N,))
    dens = np.broadcast_to(np.asarray(dens, np.float32), (N,))
    pad = int(ws.max() * (1 + wet * 2)) + 8
    gx0, gy0 = int(pts[:, 0].min()) - pad, int(pts[:, 1].min()) - pad
    gx1, gy1 = int(pts[:, 0].max()) + pad, int(pts[:, 1].max()) + pad
    h, w = gy1 - gy0, gx1 - gx0
    Rp = np.full((h, w), INF, np.float32); Dp = np.zeros((h, w), np.float32)
    lp = pts - np.array([gx0, gy0], np.float32)
    for i in range(N - 1, -1, -1):
        cv2.circle(Rp, (int(lp[i, 0] * 4), int(lp[i, 1] * 4)), int((ws[i] / 2 + 2 + wet * ws[i]) * 4), float(ts[i]), -1, cv2.LINE_8, 2)
    d = np.gradient(lp, axis=0); d /= (np.linalg.norm(d, axis=1, keepdims=True) + 1e-6)
    nrm = np.stack([-d[:, 1], d[:, 0]], 1)
    seglen = np.r_[0, np.linalg.norm(np.diff(lp, axis=0), axis=1)]; arc = np.cumsum(seglen); Lt = arc[-1] + 1e-3
    rng = np.random.default_rng(seed)
    nb = nb or int(np.clip(ws.max() / 1.3, 4, 26))
    for k in range(nb):
        off = (k + 0.5) / nb - 0.5 + rng.normal(0, 0.04)
        e0 = 0.85 + 0.3 * rng.random()
        nz = noise1(N, max(6, N / 12), seed * 131 + k) * 0.45
        edge = 1 - 0.55 * abs(off) * 2
        ink = e0 - dry * (arc / Lt) * (0.6 + 0.9 * rng.random()) * (0.5 + abs(off) * 1.6) + nz
        th = max(1, int(round(ws.mean() / nb * 1.7)))
        q = lp + nrm * (off * ws[:, None])
        for i in range(N - 1):
            if ink[i] < 0.22: continue
            v = float(dens[i] * min(1.0, ink[i]) * edge)
            cv2.line(Dp, (int(q[i, 0] * 4), int(q[i, 1] * 4)), (int(q[i + 1, 0] * 4), int(q[i + 1, 1] * 4)), v, th, cv2.LINE_8, 2)
    Dp = cv2.GaussianBlur(Dp, (0, 0), 0.75)
    if wet > 0:
        core = cv2.GaussianBlur(Dp, (0, 0), max(1.0, ws.mean() * wet))
        Dp = Dp + 0.5 * core
    g.merge(gx0, gy0, Rp, Dp)


def stamp_drop(g, cx, cy, r, t0, dens, seed, spread=None, rim=0.6):
    """墨滴落纸晕开：中心先出现，向外渗化，边缘积墨."""
    rng = np.random.default_rng(seed)
    R2 = r * 1.9; pad = int(R2) + 3
    gx0, gy0 = int(cx) - pad, int(cy) - pad
    n = 2 * pad + 1
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    dx, dy = xx + gx0 - cx, yy + gy0 - cy
    ang = np.arctan2(dy, dx)
    nz = noise2(n, n, max(3, r / 1.5), seed, 3) - 0.5
    wob = 1 + 0.18 * np.sin(3 * ang + rng.uniform(0, 6)) + 0.12 * np.sin(5 * ang + rng.uniform(0, 6)) + 0.5 * nz
    d = np.sqrt(dx * dx + dy * dy) / (r * wob)
    inside = d < 1
    edge = np.clip(1 - np.abs(d - 0.9) / 0.14, 0, 1)
    D = np.where(inside, dens * (0.62 + rim * edge), 0).astype(np.float32)
    halo = (d >= 1) & (d < 1.6)
    D += np.where(halo, dens * 0.22 * (1 - (d - 1) / 0.6) * (0.5 + nz * 2).clip(0, 1), 0).astype(np.float32)
    sp = spread if spread is not None else 0.18 + 0.03 * r
    Rp = np.where(d < 1.6, t0 + sp * np.minimum(d, 1.6) ** 1.5, INF).astype(np.float32)
    g.merge(gx0, gy0, Rp, D)


# ----------------------------------------------------------------------------- 箫旋律 → 笔路
def xiao_curve(t0, t1, dt=0.01, sig=0.35):
    notes = [n for n in E["xiao"] if n[0] >= t0 - 1e-3 and n[1] <= t1 + 1e-3]
    ts = np.arange(t0, t1, dt)
    p = np.full(ts.shape, float(notes[0][2])); v = np.full(ts.shape, notes[0][3]); on = np.zeros(ts.shape)
    for a, b, m, vel in notes:
        p[ts >= a] = m; v[ts >= a] = vel
        on[(ts >= a) & (ts < b)] = 1
    return ts, smooth1(p, sig / dt), smooth1(v, sig / dt), on


def bezier(S, C, Ee, u):
    u = np.asarray(u)[..., None]
    return (1 - u) ** 2 * np.array(S) + 2 * (1 - u) * u * np.array(C) + u * u * np.array(Ee)


# ----------------------------------------------------------------------------- 仙鹤
def draw_crane(canvas, ox, oy, s, flap, facing=1, ink=1.0):
    """在 canvas(局部)上画一只鹤：白身（负墨提亮）、墨线勾勒、黑颈黑翎、红顶返回坐标."""
    def P(pts):
        a = np.array(pts, np.float32) * s
        a[:, 0] *= facing
        return np.int32((a + [ox, oy]) * 4)
    sh, ln = 2, cv2.LINE_8
    ty = -2.3 * math.sin(flap)
    tx = -0.25 - 0.4 * math.cos(flap)
    wing_far = [(0.25, -0.12), (0.15 + 0.1, ty * 0.55 - 0.1), (tx + 0.35, ty * 1.0 + 0.05), (tx, ty), (tx - 0.3, ty * 0.85), (-0.55, ty * 0.45), (-0.45, -0.05)]
    for wpts, scale in ((wing_far, 0.85), (wing_far, 1.0)):
        sc = [(x * scale + (0.1 if scale < 1 else 0), y * scale - (0.08 if scale < 1 else 0)) for x, y in wpts]
        cv2.fillPoly(canvas, [P(sc)], -0.55 * ink, ln, sh)
        tip = [sc[2], sc[3], sc[4], ((sc[4][0] + sc[5][0]) / 2, (sc[4][1] + sc[5][1]) / 2), ((sc[1][0] + sc[2][0]) / 2, (sc[1][1] + sc[2][1]) / 2)]
        cv2.fillPoly(canvas, [P(tip)], 0.85 * ink, ln, sh)
        cv2.polylines(canvas, [P(sc)], True, 0.45 * ink, max(1, int(s * 0.07)), ln, sh)
    body = cv2.ellipse2Poly((0, 0), (100, 32), -8, 0, 360, 12)
    bp = [(x / 100.0, y / 100.0) for x, y in body]
    cv2.fillPoly(canvas, [P(bp)], -0.55 * ink, ln, sh)
    cv2.polylines(canvas, [P(bp)], True, 0.5 * ink, max(1, int(s * 0.07)), ln, sh)
    cv2.fillPoly(canvas, [P([(-0.85, -0.05), (-1.35, -0.18), (-1.25, 0.12), (-0.8, 0.18)])], 0.85 * ink, ln, sh)
    cv2.polylines(canvas, [P([(0.85, -0.1), (1.35, -0.2), (1.8, -0.28), (2.1, -0.3)])], False, 0.9 * ink, max(2, int(s * 0.13)), ln, sh)
    cv2.circle(canvas, tuple(P([(2.15, -0.31)])[0]), int(s * 0.13 * 4), 0.9 * ink, -1, ln, sh)
    cv2.polylines(canvas, [P([(2.2, -0.3), (2.65, -0.24)])], False, 0.7 * ink, max(1, int(s * 0.05)), ln, sh)
    for dy in (0.08, 0.16):
        cv2.polylines(canvas, [P([(-0.75, dy), (-1.6, dy + 0.12), (-2.3, dy + 0.18)])], False, 0.6 * ink, max(1, int(s * 0.05)), ln, sh)
    c = np.array([2.12 * facing, -0.43]) * s + [ox, oy]
    return c


# ----------------------------------------------------------------------------- 场景构建
class Scene:
    pass


def build():
    S = Scene()
    G = []            # ink groups
    REDG = []         # seal / crown groups (full-res red)
    rng = np.random.default_rng(5)

    # ---------- 远山：古琴低音（湿笔淡墨晕开）
    low = [n for n in E["guqin"] if n[1] < 45 and n[0] < 176]
    xs = [960, 520, 1450, 220, 1180, 760, 1700, 380, 1320, 900, 110, 1580, 650, 1060]
    far = [Group("farA", 0, 250, W, 820, 1.6), Group("farB", 0, 250, W, 820, 1.6)]
    yy_full = np.arange(250, 820, dtype=np.float32)[:, None]
    xx_full = np.arange(0, W, dtype=np.float32)[None, :]
    for i, (t0, m, vel, dur) in enumerate(low):
        xc = xs[i % len(xs)]; hgt = 70 + (m - 33) * 13 + rng.uniform(-10, 10)
        wid = rng.uniform(260, 360)
        base = 640 + rng.uniform(-15, 20)
        nz = noise1(W, 90, 100 + i) * 26 + noise1(W, 25, 200 + i) * 7
        bump = np.exp(-((xx_full[0] - xc) / wid) ** 2)
        b2 = np.exp(-((xx_full[0] - xc - rng.uniform(-1, 1) * wid * 0.8) / (wid * 0.45)) ** 2) * rng.uniform(.3, .6)
        ridge = base - hgt * (bump + b2 * 0.8) - nz * (bump + b2 + 0.05)
        dd = yy_full - ridge[None, :]
        mask = (dd > 0) & ((bump + b2)[None, :] > 0.015)
        amt = (0.13 if t0 < 32 else 0.2) * (vel / 0.5)
        Dm = amt * (np.exp(-dd / 75.0) * 0.85 + 0.15) * sstep(((bump + b2)[None, :] - 0.015) / 0.3)
        rim = np.clip(1 - dd / 5.0, 0, 1) * 0.35 * amt / 0.2
        Dm = np.where(mask, Dm + rim * 0.6, 0).astype(np.float32) * np.clip((760 - yy_full) / 120, 0, 1)
        py = ridge[int(np.clip(xc, 0, W - 1))]
        dist = np.sqrt((xx_full - xc) ** 2 + ((yy_full - py) * 1.4) ** 2)
        nzd = noise2(570, W, 120, 300 + i, 3)
        dist = dist * (0.75 + 0.5 * nzd)
        Rm = np.where(mask, t0 + 0.05 + dur * 0.9 * np.clip(dist / (wid * 1.6), 0, 1.3) ** 0.85, INF).astype(np.float32)
        far[i % 2].merge(0, 250, Rm, Dm)
    G += far

    # ---------- 箫·A：天际一线淡墨
    gA = Group("horizon", 0, 0, W, H, 0.5)
    ts, p, v, on = xiao_curve(16.063, 31.651)
    u = (ts - ts[0]) / (ts[-1] - ts[0])
    x = 180 + u * 1560; y = 575 - (p - 72) * 7 + noise1(len(ts), 60, 7) * 6
    brush(gA, np.c_[x, y], ts, 2.0 + 2.5 * v * on, 0.13 * (0.4 + on), dry=0.9, seed=3)
    # 古筝上行刮奏 31.206：一道飞白云纹
    t0, dur = 31.206, 0.85
    cp = [(140, 790), (520, 735), (980, 760), (1420, 712), (1700, 690), (1790, 640), (1745, 612)]
    sp = stroke_pts(cp, step=2.0); uu = np.linspace(0, 1, len(sp))
    brush(gA, sp, t0 + dur * uu ** 0.9, 14 * (1 - 0.6 * uu) + 3, 0.42, dry=1.2, seed=31, nb=16)
    G.append(gA)

    # ---------- 箫·B：主山与次山（山脊=旋律轮廓，山体湿笔随后渗下）
    S.ridges = {}
    def mountain(name, t0, t1, xa, xb, base, h0, k, seed):
        g = Group(name, xa - 40, 0, xb + 40, 860, 1.1)
        ts, p, v, on = xiao_curve(t0, t1)
        u = (ts - ts[0]) / (ts[-1] - ts[0])
        env = np.sin(np.pi * u) ** 0.7
        xq = xa + u * (xb - xa)
        rq = base - env * (h0 + (p - 69) * k) - noise1(len(ts), 70, seed) * 22 * env - noise1(len(ts), 15, seed + 1) * 6 * env
        brush(g, np.c_[xq, rq], ts, 3 + 7 * v * (0.4 + 0.6 * env), 0.85, dry=0.5, seed=seed, wet=0.15)
        X = np.arange(int(xa), int(xb))
        r = np.interp(X, xq, rq); tp = np.interp(X, xq, ts)
        yy = np.arange(0, 860, dtype=np.float32)[:, None]
        dd = yy - r[None, :]
        cun = noise2(860 // 6 + 1, len(X), 9, seed + 5, 3)
        cun = cv2.resize(cun, (len(X), 860), interpolation=cv2.INTER_LINEAR)
        tex = noise2(860, len(X), 40, seed + 6, 4)
        Dm = (0.48 * np.exp(-dd / 95) + 0.13 * np.exp(-dd / 420)) * (0.55 + 0.9 * cun * tex)
        Dm *= np.clip((830 - yy) / 190, 0, 1)
        uc = (X - xa) / (xb - xa)
        Dm *= sstep(np.minimum(uc, 1 - uc) / 0.14)[None, :]
        Dm = np.where(dd > 0, Dm, 0).astype(np.float32)
        Rm = np.where(dd > 0, tp[None, :] + 0.35 + dd / 85.0 * (0.8 + 0.4 * tex), INF).astype(np.float32)
        g.merge(int(xa), 0, Rm, Dm)
        # 皴笔：顺坡短笔
        rr = np.random.default_rng(seed)
        for j in range(26):
            xi = rr.uniform(xa + 30, xb - 30); ri = np.interp(xi, xq, rq); ti = np.interp(xi, xq, ts)
            y0 = ri + rr.uniform(15, 110); L = rr.uniform(40, 110); sl = rr.uniform(-0.5, 0.5)
            pts = stroke_pts([(xi, y0), (xi + sl * L * 0.5 + rr.normal(0, 6), y0 + L * 0.5), (xi + sl * L, y0 + L)], step=2)
            brush(g, pts, ti + 0.8 + (pts[:, 1] - y0) / 80, rr.uniform(3, 6), 0.32, dry=1.0, seed=seed * 7 + j, nb=5)
        S.ridges[name] = (xq, rq, ts)
        G.append(g)
    mountain("main", 32.145, 47.566, 980, 1720, 640, 150, 24, 41)
    mountain("left", 48.063, 63.595, 300, 1060, 655, 105, 18, 42)

    def ridge_y(name, x):
        xq, rq, _ = S.ridges[name]; return float(np.interp(x, xq, rq))
    def top_y(x):
        c = []
        for nm in ("main", "left"):
            xq, rq, _ = S.ridges[nm]
            if xq[0] + 40 < x < xq[-1] - 40: c.append(np.interp(x, xq, rq))
        return min(c) if c else None
    def pen_x(name, t):
        xq, rq, ts = S.ridges[name]; return float(np.interp(t, ts, xq))

    # ---------- 箫·C：左崖与前景坡石（更浓、更内省）
    gC = Group("cliff", 0, 0, W, H, 1.0)
    ts, p, v, on = xiao_curve(98.105, 111.576)
    u = (ts - ts[0]) / (ts[-1] - ts[0])
    cy = -30 + u * 900
    cx = 300 + (p - 73) * 16 + noise1(len(ts), 50, 77) * 22 + 40 * np.sin(u * 3.3)
    brush(gC, np.c_[cx, cy], ts, 4 + 9 * v / 0.35 * (0.35 + 0.65 * np.sin(np.pi * u) ** 0.5), 0.9, dry=0.6, seed=91, wet=0.1)
    Y = np.arange(0, 870); cxx = np.interp(Y, cy, cx); tpy = np.interp(Y, cy, ts)
    xx = np.arange(0, 560, dtype=np.float32)[None, :]
    dd = cxx[:, None] - xx
    tex = noise2(len(Y), 560, 30, 92, 4); cun = cv2.resize(noise2(len(Y), 560 // 5 + 1, 8, 93, 3), (560, len(Y)))
    Dm = (0.52 * np.exp(-dd / 80) + 0.16) * (0.5 + 0.9 * tex * cun) 
    Dm *= np.clip((900 - Y[:, None]) / 160, 0, 1)
    Rm = np.where(dd > 0, tpy[:, None] + 0.3 + dd / 70.0, INF).astype(np.float32)
    gC.merge(0, 0, Rm, np.where(dd > 0, Dm, 0).astype(np.float32))
    S.cliff = (cy, cx, ts)
    ts, p, v, on = xiao_curve(112.072, 127.632)
    u = (ts - ts[0]) / (ts[-1] - ts[0])
    fx = 1180 + u * 760
    fy = 985 - (p - 69) * 11 - 70 * np.sin(np.pi * np.clip(u * 1.2, 0, 1)) ** 0.8 + noise1(len(ts), 40, 88) * 12
    brush(gC, np.c_[fx, fy], ts, 4 + 10 * v / 0.36, 0.9, dry=0.55, seed=94, wet=0.12)
    X = np.arange(1180, 1920); ry = np.interp(X, fx, fy); tpx = np.interp(X, fx, ts)
    yy = np.arange(780, 1080, dtype=np.float32)[:, None]; dd = yy - ry[None, :]
    tex = noise2(300, len(X), 30, 95, 4)
    Dm = (0.5 * np.exp(-dd / 70) + 0.2) * (0.55 + 0.8 * tex) * np.clip((X[None, :] - 1180) / 120, 0, 1)
    Rm = np.where(dd > 0, tpx[None, :] + 0.3 + dd / 60, INF).astype(np.float32)
    gC.merge(1180, 780, Rm, np.where(dd > 0, Dm, 0).astype(np.float32))
    S.fore = (fx, fy, ts)
    G.append(gC)

    # ---------- 古筝：墨滴 / 点苔
    gD = [Group("dropsB", 0, 0, W, H, 0.25), Group("dropsC", 0, 0, W, H, 0.25), Group("dropsBp", 0, 0, W, H, 0.25)]
    S.sparks = []     # (t, x, y, amp) 金色光点
    PX = 1440   # 主楼阁位置
    for j, (t, m, vel, tech) in enumerate(E["guzheng"]):
        rr = np.random.default_rng(1000 + j)
        bass = m < 56
        if t < 48:
            gi = 0; px = pen_x("main", t) - rr.uniform(30, 110); ry = ridge_y("main", px)
            y = ry + (rr.uniform(70, 150) if bass else 10 + (72 - m) * 2.5 + rr.uniform(0, 25))
        elif t < 64:
            gi = 0; px = pen_x("left", t) - rr.uniform(30, 110); ry = ridge_y("left", px)
            y = ry + (rr.uniform(70, 150) if bass else 10 + (72 - m) * 2.5 + rr.uniform(0, 25))
        elif t < 96:
            gi = 0; u = (t - 64) / 32
            px = 360 + ((u * 1.0 + (0.5 if (j % 2) else 0)) % 1.0) * 1300 + rr.uniform(-40, 40)
            ry = top_y(px) or 520
            y = ry + (rr.uniform(80, 170) if bass else 8 + (72 - m) * 2.2 + rr.uniform(0, 20))
        elif t < 128:
            gi = 1
            if t < 112:
                yy0 = 140 + (t - 96) / 16 * 700
                px = float(np.interp(yy0, S.cliff[0], S.cliff[1])) - (rr.uniform(40, 140) if bass else rr.uniform(-6, 30)); y = yy0 + rr.uniform(-20, 20)
            else:
                px = 1220 + (t - 112) / 16 * 660 + rr.uniform(-30, 30)
                y = float(np.interp(px, S.fore[0], S.fore[1])) + (rr.uniform(30, 70) if bass else rr.uniform(-4, 18))
        else:
            gi = 2
            if m >= 80 and tech != "f":
                S.sparks.append((t, PX + rr.uniform(-160, 160), ridge_y("main", PX) - rr.uniform(120, 240), vel * 2.2)); continue
            px = PX + rr.uniform(-260, 260)
            ry = ridge_y("main", px)
            y = ry + (rr.uniform(40, 120) if bass else rr.uniform(-2, 40))
            if t > 176:
                px = 1080 + rr.uniform(-60, 60); y = 700 + rr.uniform(-30, 20)
        if gi == 1:
            r = (9 + 8 * vel) if bass else (3 + 6 * vel); dens = (0.3 if bass else 0.5 + 0.6 * vel)
        else:
            r = (9 + 10 * vel) if bass else (2.5 + 7 * vel); dens = (0.22 if bass else 0.35 + 0.65 * vel)
        g = gD[gi]
        if "f" in tech:
            for q in range(4):
                stamp_drop(g, px + rr.normal(0, 14), y + rr.normal(0, 8) - 20, 2.2 + rr.random() * 2, t + q * 0.04, 0.6, 5000 + j * 10 + q)
            continue
        if "y" in tech:      # 摇指：一串小点
            for q in range(8):
                stamp_drop(g, px + q * 9, y - q * 5 + rr.normal(0, 2), r * 0.45, t + q * 0.18, dens, 6000 + j * 10 + q)
        if tech in ("r", "b"):   # 滑音：拖笔
            pts = stroke_pts([(px, y), (px + 18, y + 6 * (1 if tech == "r" else -1)), (px + 34, y + 2)], step=1)
            brush(g, pts, t + np.linspace(0, 0.5, len(pts)), r * 1.3, dens * 0.9, dry=0.6, seed=7000 + j, nb=6)
        stamp_drop(g, px, y, r, t, dens, 2000 + j)
        if "~" in tech:      # 颤音：外圈淡晕
            stamp_drop(g, px, y, r * 1.9, t + 0.25, dens * 0.3, 3000 + j, spread=0.9, rim=1.0)
    G += gD

    # ---------- 楼阁：B' 古琴旋律逐笔勾成
    yP = ridge_y("main", PX) + 6
    QX = PX - 235; yQ = ridge_y("main", QX) + 6
    lxq, lrq, _ = S.ridges["left"]; TX = float(lxq[np.argmin(lrq)]); yT = float(lrq.min()) + 8
    def pav(px, py, s):
        L = []
        L.append(([(px - 70 * s, py), (px, py + 2 * s), (px + 70 * s, py)], 5 * s, .85, None))
        L.append(([(px - 62 * s, py + 14 * s), (px + 62 * s, py + 14 * s)], 3 * s, .7, None))
        for xo in (-52, -18, 18, 52):
            L.append(([(px + xo * s, py), (px + xo * s, py - 42 * s)], 3.5 * s, .85, None))
        L.append(([(px - 60 * s, py - 14 * s), (px + 60 * s, py - 14 * s)], 2 * s, .6, None))
        eave = [(px - 94 * s, py - 52 * s), (px - 80 * s, py - 43 * s), (px - 40 * s, py - 40 * s), (px + 40 * s, py - 40 * s), (px + 80 * s, py - 43 * s), (px + 94 * s, py - 52 * s)]
        L.append((eave, 4.5 * s, .9, eave + [(px + 46 * s, py - 63 * s), (px - 46 * s, py - 63 * s)]))
        L.append(([(px - 46 * s, py - 63 * s), (px + 46 * s, py - 63 * s)], 3 * s, .85, None))
        for xo in (-30, 30):
            L.append(([(px + xo * s, py - 63 * s), (px + xo * s, py - 90 * s)], 3 * s, .85, None))
        L.append(([(px - 36 * s, py - 75 * s), (px + 36 * s, py - 75 * s)], 2 * s, .6, None))
        e2 = [(px - 68 * s, py - 102 * s), (px - 56 * s, py - 93 * s), (px - 26 * s, py - 90 * s), (px + 26 * s, py - 90 * s), (px + 56 * s, py - 93 * s), (px + 68 * s, py - 102 * s)]
        L.append((e2, 4 * s, .9, e2 + [(px + 22 * s, py - 116 * s), (px - 22 * s, py - 116 * s)]))
        L.append(([(px - 22 * s, py - 116 * s), (px, py - 118 * s), (px + 22 * s, py - 116 * s)], 3 * s, .9, None))
        L.append(([(px, py - 116 * s), (px, py - 132 * s)], 2.5 * s, .9, None))
        sil = [(px - 70 * s, py + 14 * s), (px - 70 * s, py - 40 * s), (px - 94 * s, py - 52 * s), (px - 46 * s, py - 66 * s), (px - 46 * s, py - 90 * s),
               (px - 68 * s, py - 102 * s), (px, py - 132 * s), (px + 68 * s, py - 102 * s), (px + 46 * s, py - 90 * s), (px + 46 * s, py - 66 * s),
               (px + 94 * s, py - 52 * s), (px + 70 * s, py - 40 * s), (px + 70 * s, py + 14 * s)]
        return L, sil
    Lp, silP = pav(PX, yP, 1.35)
    Lq, silQ = pav(QX, yQ, 0.85)
    Lt, silT = pav(TX, yT, 0.62)
    # 主阁 15 笔 + 廊桥 3 笔 + 小阁(精简) 9 笔 + 远塔(精简) 5 笔 + 松 2 笔 = 34
    walk = [([(QX + 60, yQ - 2), (QX + 110, yQ - 16), (PX - 95, yP - 2)], 3.5, .8, None),
            ([(QX + 60, yQ - 26), (QX + 110, yQ - 40), (PX - 95, yP - 30)], 3, .7, None),
            ([(QX + 95, yQ - 12), (QX + 95, yQ - 34)], 2.5, .7, None)]
    pine = [([(PX + 150, yP + 50), (PX + 140, yP + 5), (PX + 155, yP - 40), (PX + 140, yP - 80)], 6, .85, None),
            ([(PX + 105, yP - 60), (PX + 142, yP - 55), (PX + 190, yP - 68)], 4, .8, None)]
    strokes = Lp + walk + [Lq[i] for i in (0, 2, 5, 7, 8, 9, 12, 13, 14)] + [Lt[i] for i in (0, 2, 5, 7, 12)] + pine
    qn = [n for n in E["guqin"] if 128 <= n[0] < 176]
    gP = Group("pavilion", 0, 0, W, H, 0.35)
    gPn = Group("pavneg", 0, 0, W, H, 1.2, kind="neg")
    for k, (t0, m, vel, dur) in enumerate(qn):
        pts, wd, dn, fill = strokes[k % len(strokes)]
        d = min(dur * 0.8, 1.3)
        sp = stroke_pts(pts, step=1.2)
        brush(gP, sp, t0 + d * np.linspace(0, 1, len(sp)), wd + 0.5, dn * (0.8 + 0.3 * vel), dry=0.35, seed=8000 + k)
        if fill is not None:
            fp = stroke_pts(fill + [fill[0]], step=2) if False else np.array(fill, np.float32)
            x0, y0 = fp.min(0).astype(int) - 4; x1, y1 = fp.max(0).astype(int) + 4
            Dp = np.zeros((y1 - y0, x1 - x0), np.float32)
            cv2.fillPoly(Dp, [np.int32((fp - [x0, y0]) * 4)], 0.55, cv2.LINE_8, 2)
            Dp = cv2.GaussianBlur(Dp, (0, 0), 1.0) * (0.75 + 0.5 * noise2(y1 - y0, x1 - x0, 6, 8100 + k, 2))
            gP.merge(x0, y0, np.where(Dp > 0.01, t0 + d * 0.6, INF).astype(np.float32), Dp)
    for sil, t0 in ((silP, qn[0][0]), (silQ, qn[17][0]), (silT, qn[27][0])):
        fp = np.array(sil, np.float32); x0, y0 = fp.min(0).astype(int) - 12; x1, y1 = fp.max(0).astype(int) + 12
        Dp = np.zeros((y1 - y0, x1 - x0), np.float32)
        cv2.fillPoly(Dp, [np.int32((fp - [x0, y0]) * 4)], -0.9, cv2.LINE_8, 2)
        Dp = cv2.GaussianBlur(Dp, (0, 0), 3)
        gPn.merge(x0, y0, np.where(Dp < -0.01, t0 + 0.1, INF).astype(np.float32), Dp)
    G += [gPn, gP]   # 先清底(负墨)再落笔
    S.lanterns = [(144.063, PX - 47, yP - 32), (144.063, PX + 47, yP - 32), (144.063, PX, yP - 108),
                  (160.081, QX, yQ - 24), (160.081, TX, yT - 16), (160.081, QX + 95, yQ - 26)]
    S.PX, S.yP = PX, yP

    # ---------- 瀑布：上行刮奏 143.218 自下而上成形；下行刮奏 176.163 飞瀑倾泻
    WX = 1085; wy0 = ridge_y("main", WX) + 30; wy1 = 770
    S.fall = (WX, wy0, wy1)
    gW = Group("fall", WX - 60, wy0 - 10, WX + 60, wy1 + 20, 0.3)
    hh = int(wy1 - wy0); yy = np.arange(hh, dtype=np.float32)[:, None]; xx = np.arange(-60, 60, dtype=np.float32)[None, :]
    half = 7 + 13 * (yy / hh) ** 0.7 + noise1(hh, 30, 61)[:, None] * 2
    neg = -0.9 * sstep((half - np.abs(xx)) / 4.0)
    Rf = (143.218 + 0.7 * (1 - yy / hh)).astype(np.float32) * np.ones_like(xx)
    gW.merge(WX - 60, int(wy0), Rf.astype(np.float32), neg.astype(np.float32))
    for sgn in (-1, 1):
        Y = np.arange(int(wy0), int(wy1), 3, dtype=np.float32)
        hx = 7 + 13 * np.clip((Y - wy0) / hh, 0, 1) ** 0.7
        X = WX + sgn * (hx + 3 + noise1(len(Y), 12, 70 + sgn) * 3)
        brush(gW, np.c_[X, Y], 143.218 + 0.7 * (1 - (Y - wy0) / hh), 3.2, 0.75, dry=1.1, seed=72 + sgn, nb=5)
    G.append(gW)
    gW2 = Group("fall2", WX - 40, wy0 - 10, WX + 40, wy1 + 20, 0.25)
    for q in range(6):
        Y = np.arange(int(wy0) + 5, int(wy1) - 10, 3, dtype=np.float32)
        hx = (7 + 13 * np.clip((Y - wy0) / hh, 0, 1) ** 0.7)
        X = WX + (q / 5 - 0.5) * 1.4 * hx + noise1(len(Y), 25, 80 + q) * 2
        brush(gW2, np.c_[X, Y], 176.163 + 1.5 * (Y - wy0) / hh, 1.4, 0.32, dry=1.4, seed=82 + q, nb=2)
    G.append(gW2)
    S.flowtex = noise2(512, 120, 3, 64, 2)
    S.flowtex = cv2.resize(cv2.resize(S.flowtex, (120, 64)), (120, 512), interpolation=cv2.INTER_CUBIC)

    # ---------- 仙鹤：箫的长句 = 飞行轨迹；句末落定为画中之鹤
    gK = Group("cranes", 0, 0, W, H, 0.45)
    gKr = Group("crowns", 0, 0, W, H, 0.45, kind="red")
    S.flights = []
    yr = lambda x, off: ridge_y("main", x) - off
    specs = [((64.09, 79.576), (70, 340), (430, 110), (800, 215), 1, 30),
             ((80.072, 96.145), (140, 470), (520, 270), (905, 300), 1, 26),
             ((128.127, 143.566), (1900, 70), (1760, 80), (1600, yr(1600, 95)), -1, 26),
             ((144.063, 159.585), (30, 150), (650, 40), (1235, yr(1235, 125)), 1, 28),
             ((160.081, 176.163), (980, 40), (1150, 60), (1320, yr(1320, 95)), 1, 22)]
    for k, ((t0, t1), Sp, Cp, Ep, face, sc) in enumerate(specs):
        ts, p, v, on = xiao_curve(t0, t1)
        u = (ts - t0) / (t1 - t0); ue = 0.5 - 0.5 * np.cos(np.pi * u)
        pos = bezier(Sp, Cp, Ep, ue)
        pos[:, 1] -= (p - p.mean()) * 5 * np.sin(np.pi * u)
        brush(gK, pos, ts, 1.6 + 2.2 * v, 0.085 + 0.06 * on, dry=1.6, seed=400 + k, nb=3)
        S.flights.append((t0, t1, ts, pos, face, sc))
        # 落定之鹤
        ex, ey = pos[-1]
        pad = int(sc * 3.2)
        cnv = np.zeros((2 * pad, 2 * pad), np.float32)
        c = draw_crane(cnv, pad, pad, sc, 0.55, face)
        cnv = cv2.GaussianBlur(cnv, (0, 0), 0.6)
        R = np.where(cnv != 0, t1 + 0.05 + 0.25 * noise2(2 * pad, 2 * pad, 8, 450 + k, 2), INF).astype(np.float32)
        gK.merge(int(ex) - pad, int(ey) - pad, R, cnv)
        cr = np.zeros((2 * pad, 2 * pad), np.float32)
        cv2.circle(cr, (int(c[0] * 4), int(c[1] * 4)), int(sc * 0.09 * 4) + 2, 0.9, -1, cv2.LINE_8, 2)
        gKr.merge(int(ex) - pad, int(ey) - pad, np.where(cr > 0, t1 + 0.3, INF).astype(np.float32), cv2.GaussianBlur(cr, (0, 0), 0.7))
    G.append(gK); REDG.append(gKr)

    # ---------- 题字《云阙》+ 三方朱印（编钟）
    gT = Group("title", 1700, 200, 1920, 640, 0.35)
    font = ImageFont.truetype(FONT, 104)
    for ci, (ch, t0) in enumerate((("云", 168.009), ("阙", 172.146))):
        im = Image.new("L", (130, 130), 0); ImageDraw.Draw(im).text((13, -8), ch, font=font, fill=255)
        a = np.asarray(im, np.float32) / 255.0
        a = cv2.GaussianBlur(a, (0, 0), 0.7) * (0.8 + 0.35 * noise2(130, 130, 4, 900 + ci, 2))
        yy = np.arange(130, dtype=np.float32)[:, None] * np.ones((1, 130), np.float32)
        R = np.where(a > 0.02, t0 + 0.2 + 2.6 * yy / 130 + 0.15 * noise2(130, 130, 10, 910 + ci, 2), INF).astype(np.float32)
        gT.merge(1772, 300 + ci * 118, R, 0.9 * a)
    G.append(gT)

    def seal(name, t0, cx, cy, w, h, text, baiwen, fs, seed):
        g = Group(name, cx - w // 2 - 4, cy - h // 2 - 4, cx + w // 2 + 4, cy + h // 2 + 4, 0.12, kind="red")
        im = Image.new("L", (w, h), 0); d = ImageDraw.Draw(im)
        f = ImageFont.truetype(FONT, fs)
        if baiwen:
            d.rectangle([2, 2, w - 3, h - 3], fill=255)
        else:
            d.rectangle([3, 3, w - 4, h - 4], outline=255, width=max(3, w // 16))
        n = len(text)
        if n == 2 and h > w * 1.3:      # 竖排
            for i, ch in enumerate(text):
                d.text((w / 2, h * (0.28 + 0.44 * i)), ch, font=f, fill=0 if baiwen else 255, anchor="mm")
        else:                           # 方印 2x2 右起竖读
            pos = [(0.72, 0.30), (0.72, 0.72), (0.28, 0.30), (0.28, 0.72)]
            for i, ch in enumerate(text):
                d.text((w * pos[i][0], h * pos[i][1]), ch, font=f, fill=0 if baiwen else 255, anchor="mm")
        a = np.asarray(im, np.float32) / 255.0
        nz = noise2(h, w, 3, seed, 2)
        a = a * (nz > 0.28) * (0.8 + 0.3 * nz)
        a = cv2.GaussianBlur(a, (0, 0), 0.6)
        g.merge(cx - w // 2, cy - h // 2, np.where(a > 0.02, t0, INF).astype(np.float32), 0.95 * a)
        REDG.append(g)
    seal("seal1", 32.145, 1828, 228, 40, 78, "仙阙", False, 28, 901)
    seal("seal2", 96.145, 120, 975, 96, 96, "云深处", True, 34, 902) if False else seal("seal2", 96.145, 122, 972, 92, 92, "云深", True, 38, 902)
    seal("seal3", 176.163, 1830, 610, 76, 76, "归云", True, 30, 903)

    S.G = [g.finalize() for g in G]
    S.REDG = [g.finalize(False) for g in REDG]

    # ---------- 低分辨率：笙的铺染（赭石/花青/石青）与朱砂日
    sx = LW / W
    yy, xx = np.mgrid[0:LH, 0:LW].astype(np.float32)
    S.washes = []   # (chan, t0, t1, R(lowres), D, bbox)
    centers = {50: [(1300, 430), (700, 470), (1500, 520), (1120, 360)], 47: [(620, 560), (1400, 600), (320, 520), (1000, 580)],
               45: [(900, 880), (1500, 900), (420, 860)], 52: [(470, 420), (1250, 380), (1650, 560)]}
    chan = {50: 0, 47: 1, 45: 1, 52: 2}
    cnt = {}
    for j, (t0, t1, chord, vel) in enumerate(E["sheng"]):
        root = chord[0]
        if t0 < 32:
            c = (1050, 520) if t0 < 16 else (700, 540); rad = 700; amt = 0.12
        else:
            i = cnt.get(root, 0); cnt[root] = i + 1
            c = centers[root][i % len(centers[root])]; rad = 380; amt = 0.26 if root != 52 else 0.15
        nz = noise2(LH, LW, 40, 700 + j, 3)
        dist = np.sqrt((xx - c[0] * sx) ** 2 + ((yy - c[1] * sx) * 1.3) ** 2) / (rad * sx) * (0.7 + 0.6 * nz)
        D = (amt * vel * np.clip(1 - dist, 0, 1) ** 0.8 * (0.6 + 0.8 * nz)).astype(np.float32)
        R = (t0 + (t1 - t0) * 0.85 * np.clip(dist, 0, 1) ** 1.2).astype(np.float32)
        S.washes.append((chan[root], t0, t1 + 2, R, D))
    # 编钟 0.127 / 16.063：云间一团极淡的金色祥光（无日轮）；64/80/112/128：主峰上扩散的光环
    xq, rq, _ = S.ridges["main"]; S.sun = (float(xq[np.argmin(rq)]), float(rq.min()) - 20)

    # ---------- 云带 / 归云雾
    S.cloud_base = noise2(LH, LW, 60, 501, 5)
    S.cloud_n1 = noise2(LH, LW, 45, 502, 4); S.cloud_n2 = noise2(LH, LW, 45, 503, 4)
    S.fog_n = noise2(LH, LW, 50, 504, 5)
    S.yy_l = yy / LH

    # ---------- 光：泛音、碰铃、编钟日晕、灯火
    S.glints = []
    hi = 0
    for (t, m, vel) in E["guqin_harmonic"]:
        if t < 32:
            x = 160 + ((0.37 + hi * 0.618) % 1.0) * 1600; y = 600 - (m - 66) * 22; hi += 1
        elif t < 176:
            x = float(np.interp(200, S.cliff[0], S.cliff[1])) + 60 + rng.uniform(0, 120); y = 160 + rng.uniform(0, 80)
        else:
            x = WX + rng.uniform(-14, 14); y = wy0 + (74 - m) / 17 * (wy1 - wy0 - 40)
        S.glints.append((t, x, y, vel))
    S.peng = []
    for k, (t, _, vel) in enumerate(E["pengling"]):
        rr = np.random.default_rng(600 + k)
        c = (rr.uniform(300, 1650), rr.uniform(110, 330))
        for q in range(9):
            S.peng.append((t + q * 0.03, c[0] + rr.normal(0, 45), c[1] + rr.normal(0, 28), vel * rr.uniform(.5, 1.0)))
    S.ripples = [64.09, 80.072, 112.072, 128.127]
    S.blooms = [(0.127, 1000, 300), (16.063, 760, 360)]
    return S


# ----------------------------------------------------------------------------- 逐帧合成
GY, GX = np.mgrid[0:GH, 0:GW].astype(np.float32)


def add_blob(img, x, y, r, a):
    """在半分辨率光层上加高斯光斑（全分辨率坐标）."""
    x, y, r = x / 2, y / 2, max(r / 2, 0.6)
    R = int(r * 3) + 1
    x0, x1, y0, y1 = max(0, int(x) - R), min(GW, int(x) + R + 1), max(0, int(y) - R), min(GH, int(y) + R + 1)
    if x1 <= x0 or y1 <= y0: return
    img[y0:y1, x0:x1] += a * np.exp(-((GX[y0:y1, x0:x1] - x) ** 2 + (GY[y0:y1, x0:x1] - y) ** 2) / (2 * r * r))


def masks(S, t):
    """低分辨率乘子：云带呼吸（周期=192s）× 归云雾。返回 (inkmul_lowres, fogp, cloud_bright)."""
    ph = 2 * math.pi * t / LOOP
    n = S.cloud_base + 0.18 * (math.cos(ph) * (S.cloud_n1 - 0.5) + math.sin(ph) * (S.cloud_n2 - 0.5))
    band = np.exp(-((S.yy_l - 0.715 + 0.06 * (S.cloud_n1 - 0.5)) / 0.085) ** 2)
    cloud = sstep((band + 1.3 * (n - 0.5) - 0.38) / 0.5)
    p = sstep((t - 177.2) / 13.8)
    fog = sstep((p * 1.5 - (0.55 * S.fog_n + 0.45 * (1 - S.yy_l))) / 0.18) if p > 0 else 0.0
    mul = (1 - 0.92 * cloud) * (1 - fog)
    return mul.astype(np.float32), p, cloud, fog


def render(S, t):
    t = t % LOOP
    ink = np.zeros((H, W), np.float32)
    for g in S.G:
        v = g.value(t)
        if v is not None:
            ink[g.y0:g.y1, g.x0:g.x1] += v
            if g.kind == "neg":
                np.maximum(ink[g.y0:g.y1, g.x0:g.x1], 0, out=ink[g.y0:g.y1, g.x0:g.x1])
    WX, wy0, wy1 = S.fall
    # 瀑布水流（动态）
    if 143.3 < t:
        hh = int(wy1 - wy0); off = int(t * 140) % 512
        tex = np.roll(S.flowtex, off, axis=0)
        tex = np.tile(tex, (hh // 512 + 2, 1))[:hh, 30:90]
        yy = np.arange(hh)[:, None]; half = 7 + 13 * (yy / hh) ** 0.7
        m = np.clip((half - np.abs(np.arange(-30, 30)[None, :])) / 3, 0, 1)
        vis = sstep((t - 143.218 - 0.7 * (1 - yy / hh)) / 0.3)
        ink[int(wy0):int(wy0) + hh, WX - 30:WX + 30] += (0.22 * (tex - 0.45)).clip(0) * m * vis
    # 飞行中的鹤（笔锋）
    glow = np.zeros((GH, GW), np.float32)
    crowns = []
    for (t0, t1, ts, pos, face, sc) in S.flights:
        if t0 <= t < t1 + 0.1:
            x, y = np.interp(t, ts, pos[:, 0]), np.interp(t, ts, pos[:, 1])
            flap = 0.55 + 0.75 * math.sin(2 * math.pi * 1.1 * (t - t0))
            k = min(1, (t - t0) / 0.8) * (1 if t < t1 else max(0, 1 - (t - t1) / 0.1))
            ease = min(1.0, (t1 - t) / 1.2) if t < t1 else 0
            flap = flap * ease + 0.55 * (1 - ease)
            pad = int(sc * 3.2); cnv = np.zeros((2 * pad, 2 * pad), np.float32)
            c = draw_crane(cnv, pad, pad, sc, flap, face)
            x0, y0 = int(x) - pad, int(y) - pad
            ys, xs = slice(max(0, y0), min(H, y0 + 2 * pad)), slice(max(0, x0), min(W, x0 + 2 * pad))
            ink[ys, xs] += k * cnv[ys.start - y0:ys.stop - y0, xs.start - x0:xs.stop - x0]
            crowns.append((c[0] + x0, c[1] + y0, sc * 0.09, k))
    np.maximum(ink, 0, out=ink)
    mul, p, cloud, fog = masks(S, t)
    ink *= cv2.resize(mul, (W, H), interpolation=cv2.INTER_LINEAR)

    # 色彩（低分辨率）
    col = np.zeros((LH, LW, 3), np.float32)
    Ks = (K_OCHRE, K_INDIGO, K_CYAN, K_VERM)
    acc = [None] * 4
    for (ch, t0, t1, R, D) in S.washes:
        if t < t0: continue
        a = sstep((t - R) / 1.5)
        acc[ch] = a * D if acc[ch] is None else acc[ch] + a * D
    for ch in range(4):
        if acc[ch] is not None:
            m = mul if ch < 3 else (1 - (fog if p > 0 else 0))
            col += (acc[ch] * m)[..., None] * Ks[ch]
    A = ink[..., None] * K_INK
    A += cv2.resize(col, (W, H), interpolation=cv2.INTER_LINEAR)
    fogs = (1 - p) if p > 0 else 1.0
    for g in S.REDG:
        v = g.value(t)
        if v is not None:
            A[g.y0:g.y1, g.x0:g.x1] += (v * fogs)[..., None] * K_SEAL
    for (cx, cy, r, k) in crowns:
        add_red = np.zeros((1,), np.float32)
        x0, y0 = int(cx - r - 3), int(cy - r - 3)
        sub = A[y0:y0 + int(2 * r + 7), x0:x0 + int(2 * r + 7)]
        yy, xx = np.mgrid[0:sub.shape[0], 0:sub.shape[1]]
        dsk = np.clip(r + 1 - np.sqrt((xx + x0 - cx) ** 2 + (yy + y0 - cy) ** 2), 0, 1) * 0.9 * k
        sub += dsk[..., None] * K_SEAL
    out = PAPER * np.exp(-A)

    # 光
    def env(age, att, dec):
        return (age / att) if age < att else math.exp(-(age - att) / dec)
    for (t0, x, y, vel) in S.glints:
        age = t - t0
        if 0 <= age < 6:
            e = env(age, 0.06, 1.5) * vel
            add_blob(glow, x, y, 44, 0.35 * e); add_blob(glow, x, y, 6, 1.1 * e)
    for (t0, x, y, a) in S.peng:
        age = t - t0
        if 0 <= age < 3:
            e = env(age, 0.03, 0.55) * a * (0.75 + 0.25 * math.sin(40 * age + x))
            add_blob(glow, x, y, 3.5, 1.6 * e); add_blob(glow, x, y, 16, 0.25 * e)
    for (t0, x, y, a) in S.sparks:
        age = t - t0
        if 0 <= age < 4:
            e = env(age, 0.03, 0.8) * a
            add_blob(glow, x, y, 4, 1.2 * e); add_blob(glow, x, y, 22, 0.25 * e)
    sx, sy = S.sun
    for t0 in S.ripples:
        age = t - t0
        if 0 <= age < 5:
            rad = 60 + age * 90; e = math.exp(-age / 1.4) * min(1, age / 0.08)
            r2 = np.sqrt((GX - sx / 2) ** 2 + (GY - sy / 2) ** 2) * 2
            glow += (0.22 * e * np.exp(-((r2 - rad) / 22) ** 2)).astype(np.float32)
            add_blob(glow, sx, sy, 80, 0.3 * e)
    for (t0, x, y) in S.blooms:
        age = t - t0
        if 0 <= age < 14:
            e = min(1, age / 1.5) * math.exp(-max(0, age - 1.5) / 3.5)
            add_blob(glow, x, y, 170, 0.10 * e); add_blob(glow, x, y, 40, 0.12 * e)
    for (t0, x, y) in S.lanterns:
        age = t - t0
        if age >= 0:
            fl = 0.85 + 0.15 * math.sin(2 * math.pi * t / 1.6 + x) * math.sin(2 * math.pi * t / 2.3 + y)
            e = min(1, age / 0.08) * (1 + 1.5 * math.exp(-age / 0.6)) * fl * (1 - p)
            add_blob(glow, x, y, 3, 0.9 * e); add_blob(glow, x, y, 18, 0.14 * e)
    if 176.163 <= t < 181:   # 飞瀑倾泻：光自上而下
        age = t - 176.163; fy = wy0 + (wy1 - wy0) * min(1, age / 1.5)
        e = math.exp(-max(0, age - 1.5) / 1.2)
        for q in range(12):
            yq = wy0 + (fy - wy0) * q / 11
            add_blob(glow, WX, yq, 14, 0.25 * e * (0.5 + 0.5 * q / 11))
        add_blob(glow, WX, fy, 40, 0.5 * e)
    gl = cv2.resize(glow, (W, H), interpolation=cv2.INTER_LINEAR)
    # 云的微亮 + 归云雾的柔光
    cb = cloud * 0.03 + (fog * 0.06 * math.sin(math.pi * p) if p > 0 else 0)
    gl += cv2.resize(cb.astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
    out += gl[..., None] * GLOW_COL
    return (np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8)


# ----------------------------------------------------------------------------- 主程序
SCENE = None


def _worker(args):
    seg, f0, f1, path, crf = args
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", str(crf), "-pix_fmt", "yuv420p", "-threads", "1",
           "-x264-params", "keyint=300:min-keyint=30", path]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0 = time.time()
    for f in range(f0, f1):
        pr.stdin.write(render(SCENE, f / FPS).tobytes())
        if (f - f0) % 150 == 0:
            print(f"[seg{seg}] {f - f0}/{f1 - f0} {(time.time() - t0) / max(1, f - f0 + 1):.3f}s/f", flush=True)
    pr.stdin.close(); pr.wait()
    return path


def main():
    global SCENE
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["preview", "render"])
    ap.add_argument("times", nargs="*", type=float)
    ap.add_argument("--scale", type=float, default=0.5)
    ap.add_argument("--out", default=os.path.join(HERE, "inkwash_192s.mp4"))
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--dur", type=float, default=LOOP)
    ap.add_argument("--crf", type=int, default=20)
    ap.add_argument("--outdir", default=os.path.join(HERE, "previews"))
    a = ap.parse_args()
    t0 = time.time(); SCENE = build(); print(f"build {time.time() - t0:.1f}s", flush=True)
    if a.mode == "preview":
        os.makedirs(a.outdir, exist_ok=True)
        for t in a.times:
            t1 = time.time(); img = render(SCENE, t); dt = time.time() - t1
            im = Image.fromarray(img)
            if a.scale != 1: im = im.resize((int(W * a.scale), int(H * a.scale)), Image.LANCZOS)
            fn = os.path.join(a.outdir, f"t{t:06.2f}.png"); im.save(fn); print(fn, f"{dt:.3f}s")
        return
    f0, f1 = int(round(a.start * FPS)), int(round((a.start + a.dur) * FPS))
    n = a.workers; edges = np.linspace(f0, f1, n + 1).astype(int)
    tmp = os.path.splitext(a.out)[0] + "_parts"; os.makedirs(tmp, exist_ok=True)
    jobs = [(i, edges[i], edges[i + 1], os.path.join(tmp, f"p{i}.mp4"), a.crf) for i in range(n)]
    import multiprocessing as mp
    with mp.get_context("fork").Pool(n) as pool:
        parts = pool.map(_worker, jobs)
    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", a.out], check=True)
    print("done", a.out, f"{time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
