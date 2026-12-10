#!/usr/bin/env python3
"""《灯影云阙》—— 多层纸雕灯风格的天宫画面，192 秒无缝循环。

纯程序生成：PIL 以 3 倍超采样绘制每层镂空纸片的矢量剪影 → 下采样得到抗锯齿 alpha 与材质；
每层预先算好 (乘性项 M, 加性项 P)，合成时只需 acc = acc*M + P。
用法：
    python render.py preview            # 渲染 6 帧预览 + 拼图，并报告每帧耗时
    python render.py video out.mp4      # 全量 5760 帧 1080p30
    python render.py video out.mp4 --scale 0.6667 --frames 900  # 720p / 只渲前 30 秒
"""
import math
import os
import sys
import time

import cv2
import numpy as np
from PIL import Image, ImageDraw

cv2.setNumThreads(1)

FW, FH = 1920, 1080
FPS = 30
LOOP = 192.0
NFRAMES = int(LOOP * FPS)  # 5760
SS = 3
CX, CY = FW / 2, FH / 2
MOON = (1380.0, 270.0)
MOON_R = 105.0
TAU = 2 * math.pi

BELLS = [0.1, 16.1, 32.1, 64.1, 80.1, 96.1, 112.1, 128.1, 144.1, 160.1, 176.2]


# ----------------------------------------------------------------------------
# 时间函数（全部以 192 s 为周期）
# ----------------------------------------------------------------------------
def wrapdt(t, t0):
    return (t - t0) % LOOP


def bump(t, c, w):
    d = (t - c + LOOP / 2) % LOOP - LOOP / 2
    return math.exp(-0.5 * (d / w) ** 2)


def flash(t):
    s = 0.0
    for b in BELLS:
        dt = wrapdt(t, b)
        s += (1 - math.exp(-dt / 0.07)) * math.exp(-dt / 1.8)
    return s


def camera(t):
    th = TAU * t / LOOP
    cx = 46 * math.sin(th) + 12 * math.sin(2 * th + 1.0)
    cy = 15 * math.sin(th + 0.7) + 6 * math.sin(3 * th + 0.3)
    z = 0.010 * math.sin(2 * th + 0.4)
    return cx, cy, z


def brightness(t):
    th = TAU * t / LOOP
    b = 1.0 + 0.045 * math.sin(TAU * t / 8.0 - 1.2)          # 呼吸（8 s，一圈 24 次）
    b += 0.012 * math.sin(37 * th + 1) + 0.008 * math.sin(91 * th + 2) + 0.006 * math.sin(157 * th + 0.4)
    b += 0.06 * bump(t, 152, 10) - 0.05 * bump(t, 112, 14) - 0.04 * bump(t, 8, 9)
    b += 0.035 * flash(t)
    return b


# ----------------------------------------------------------------------------
# 背光
# ----------------------------------------------------------------------------
def backlight(xf, yf, moon=True):
    g1 = np.exp(-((xf - 1000) ** 2 + (yf - 520) ** 2) / (2 * 640.0 ** 2))
    r2 = (xf - MOON[0]) ** 2 + (yf - MOON[1]) ** 2
    g2 = np.exp(-r2 / (2 * 300.0 ** 2))
    I = 0.48 + 0.70 * g1 + 0.50 * g2
    w = np.clip((I - 0.48) / 1.0, 0, 1)[..., None]
    warm = np.array([1.0, 0.74, 0.48], np.float32)
    pale = np.array([1.0, 0.93, 0.80], np.float32)
    B = I[..., None] * (warm * (1 - w) + pale * w)
    if moon:
        r = np.sqrt(r2)
        disc = np.clip((MOON_R + 2 - r) / 4, 0, 1)
        halo = np.where(r > MOON_R, np.exp(-(r - MOON_R) / 80.0), 1.0) * 0.45
        B = B + (disc * 0.75 + halo)[..., None] * np.array([1.0, 0.94, 0.82], np.float32)
    return B.astype(np.float32)


# ----------------------------------------------------------------------------
# 绘图工具
# ----------------------------------------------------------------------------
class Cv:
    def __init__(self, mx, my, w=None, h=None, ss=SS):
        self.mx, self.my, self.ss = mx, my, ss
        self.W = w if w else FW + 2 * mx
        self.H = h if h else FH + 2 * my
        self.img = Image.new('L', (self.W * ss, self.H * ss), 0)
        self.d = ImageDraw.Draw(self.img)

    def P(self, x, y):
        return ((x + self.mx) * self.ss, (y + self.my) * self.ss)

    def poly(self, pts, k):
        self.d.polygon([self.P(x, y) for x, y in pts], fill=k)

    def ell(self, cx, cy, rx, ry, k):
        a, b = self.P(cx - rx, cy - ry)
        c, d = self.P(cx + rx, cy + ry)
        self.d.ellipse([a, b, c, d], fill=k)

    def rect(self, x0, y0, x1, y1, k):
        a, b = self.P(x0, y0)
        c, d = self.P(x1, y1)
        self.d.rectangle([a, b, c, d], fill=k)

    def line(self, pts, w, k):
        self.d.line([self.P(x, y) for x, y in pts], fill=k, width=max(1, int(round(w * self.ss))), joint='curve')

    def array(self):
        return np.asarray(self.img)


def downsample_mats(idx, ss, keys):
    H, W = idx.shape[0] // ss, idx.shape[1] // ss
    out = {}
    for k in keys:
        m = (idx == k).astype(np.float32)
        out[k] = m.reshape(H, ss, W, ss).mean(axis=(1, 3))
    return out


def fiber(h, w, seed):
    rng = np.random.default_rng(seed)
    n1 = cv2.GaussianBlur(rng.standard_normal((h, w)).astype(np.float32), (0, 0), 1.0)
    n2 = cv2.GaussianBlur(rng.standard_normal((h, w)).astype(np.float32), (0, 0), 9)
    n3 = cv2.GaussianBlur(rng.standard_normal((h, w)).astype(np.float32), (0, 0), 30)
    im = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(im)
    for _ in range(int(w * h / 900)):
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        a = rng.uniform(0, math.pi)
        L = rng.uniform(6, 30)
        pts = []
        for s in np.linspace(0, 1, 5):
            a += rng.normal(0, 0.35)
            pts.append((x, y))
            x += math.cos(a) * L / 4
            y += math.sin(a) * L / 4
        d.line(pts, fill=int(rng.uniform(60, 255)), width=1)
    st = cv2.GaussianBlur(np.asarray(im, np.float32) / 255.0, (0, 0), 0.6)
    f = n1 / (n1.std() + 1e-6) * 0.35 + n2 / (n2.std() + 1e-6) * 0.22 + n3 / (n3.std() + 1e-6) * 0.15 + st * 1.4
    return (f - f.mean()).astype(np.float32)


def build_layer(cv, mats, shadow, seed, light_att=1.0, crop=True, extra=None):
    """mats: {index: (rgb, T, amb)}。返回 patch dict（M,P 打包为 4 通道）。"""
    idx = cv.array()
    ms = downsample_mats(idx, cv.ss, list(mats.keys()))
    H, W = cv.H, cv.W
    a = np.zeros((H, W), np.float32)
    alb = np.zeros((H, W, 3), np.float32)
    T = np.zeros((H, W), np.float32)
    amb = np.zeros((H, W), np.float32)
    for k, (rgb, t, am) in mats.items():
        m = ms[k]
        a += m
        alb += m[..., None] * np.array(rgb, np.float32)
        T += m * t
        amb += m * am
    safe = np.maximum(a, 1e-6)
    alb /= safe[..., None]
    T /= safe
    amb /= safe
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    L = backlight(xx - cv.mx, yy - cv.my, moon=False) * light_att
    fb = fiber(H, W, seed)
    Teff = T * np.clip(1 + 0.16 * fb, 0.5, 1.6)
    col = alb * (amb[..., None] + Teff[..., None] * L)
    # 边缘受光（左上缘）
    sh_a = np.zeros_like(a)
    sh_a[2:, 2:] = a[:-2, :-2]
    rim = np.clip(a - sh_a, 0, 1)
    col += rim[..., None] * np.array([0.22, 0.19, 0.14], np.float32)
    if extra is not None:
        col += extra
    P = col * a[..., None]
    sig, dx, dy, strength = shadow
    sh = cv2.GaussianBlur(a, (0, 0), sig)
    shs = np.zeros_like(sh)
    shs[dy:, dx:] = sh[:H - dy, :W - dx]
    M = (1 - a) * (1 - strength * shs)
    Wt = np.concatenate([M[..., None], P], axis=2).astype(np.float32)
    ox = oy = 0
    if crop:
        mask = (M < 0.999) | (P.max(axis=2) > 1e-4)
        ys, xs = np.nonzero(mask)
        y0, y1 = max(0, ys.min() - 2), min(H, ys.max() + 3)
        x0, x1 = max(0, xs.min() - 2), min(W, xs.max() + 3)
        Wt = np.ascontiguousarray(Wt[y0:y1, x0:x1])
        ox, oy = x0, y0
    return dict(W=Wt, ox=ox, oy=oy, mx=cv.mx, my=cv.my)


# ----------------------------------------------------------------------------
# 形状
# ----------------------------------------------------------------------------
def pillars(xs, specs, base, seed=0, rough=5.0):
    y = np.full_like(xs, base, dtype=np.float64)
    for xc, top, w, p in specs:
        u = (xs - xc) / w
        m = np.abs(u) < 1
        h = np.zeros_like(xs, dtype=np.float64)
        h[m] = (base - top) * (1 - u[m] ** 2) ** p
        y = np.minimum(y, base - h)
    n = rough * (np.sin(xs / 23 + seed) + 0.5 * np.sin(xs / 7.3 + 2 * seed) + 0.3 * np.sin(xs / 3.1 + 3 * seed))
    y = np.where(y < base - 1, y + n, y)
    return y


def mountain_poly(cv, xs, ys, k, bottom=None):
    bottom = bottom if bottom is not None else FH + cv.my
    pts = list(zip(xs.tolist(), ys.tolist())) + [(xs[-1], bottom), (xs[0], bottom)]
    cv.poly(pts, k)


def strata(cv, xs, ys, base, rng, k=0, n=3, gap=34, w=2.2, minh=60):
    """沿山脊下方切出细条镂空（纸雕的“皴”线）。"""
    for j in range(1, n + 1):
        yk = ys + j * gap + 6 * np.sin(xs / 37 + j)
        ok = (base - ys) > (minh + j * gap)
        seg = []
        for x, y, o in zip(xs, yk, ok):
            if o and rng.random() > 0.004:
                seg.append((x, y))
            else:
                if len(seg) > 6:
                    s0 = rng.integers(0, len(seg) // 3 + 1)
                    s1 = len(seg) - rng.integers(0, len(seg) // 3 + 1)
                    if s1 - s0 > 4:
                        cv.line(seg[s0:s1], w, k)
                seg = []
        if len(seg) > 6:
            cv.line(seg[: int(len(seg) * 0.8)], w, k)


def pine_tree(cv, x, y, s, k):
    cv.line([(x, y), (x + 2 * s, y - 14 * s), (x - 1 * s, y - 26 * s)], 1.6 * s, k)
    for i, (dx, dy, rw) in enumerate([(0, -10, 10), (-3, -18, 8), (1, -25, 6)]):
        cv.ell(x + dx * s, y + dy * s, rw * s, 2.6 * s, k)


def ruyi_cloud(cv, cx, cy, s, k, cut=0, flip=False, lobes=None):
    f = -1 if flip else 1
    lobes = lobes or [(0, 0, 30), (34, 6, 22), (-30, 8, 20), (12, -22, 20), (60, 14, 14), (-56, 16, 12)]
    for dx, dy, r in lobes:
        cv.ell(cx + f * dx * s, cy + dy * s, r * s, r * s, k)
    # 底部拖尾
    tail = [(cx + f * (-80 + i * 8) * s, cy + (24 + 3 * math.sin(i * 0.7)) * s) for i in range(22)]
    cv.line(tail, 7 * s, k)
    # 卷纹镂空
    for dx, dy, r in lobes[:4]:
        pts = []
        n = 40
        for i in range(n):
            th = i / n * TAU * 1.5
            rr = r * 0.7 * (1 - i / n * 0.85)
            pts.append((cx + f * dx * s + f * rr * s * math.cos(th + 2.2), cy + dy * s + rr * s * math.sin(th + 2.2)))
        cv.line(pts, max(1.6, 2.4 * s), cut)


def roof(cv, cx, ye, w, h, lift, kroof, kgold, kcut=0, slits=True):
    """飞檐屋顶：ye 檐口高度，w 檐宽，h 屋顶高。"""
    n = 30
    bot = []
    for i in range(n + 1):
        u = i / n
        x = cx - w / 2 + w * u
        y = ye - lift * abs(2 * u - 1) ** 3
        bot.append((x, y))
    rw = w * 0.30
    yr = ye - h
    right = []
    for i in range(1, n):
        u = i / n
        x = cx + w / 2 - (w / 2 - rw) * u
        y = (ye - lift) + (yr - (ye - lift)) * (u ** 0.55)
        right.append((x, y))
    left = [(2 * cx - x, y) for x, y in reversed(right)]
    pts = bot + right + [(cx + rw, yr), (cx - rw, yr)] + left
    cv.poly(pts, kroof)
    if slits:
        m = max(3, int(w / 11))
        for i in range(1, m):
            u = i / m
            x = cx - w / 2 + w * u
            yb = ye - lift * abs(2 * u - 1) ** 3 - 3
            xt = cx + (x - cx) * 0.55
            cv.line([(x, yb), (xt, yr + h * 0.35)], 1.4, kcut)
    cv.line(bot, 2.4, kgold)
    cv.line([(cx - rw - 2, yr), (cx + rw + 2, yr)], 3, kgold)
    for sgn in (-1, 1):  # 鸱吻
        cv.line([(cx + sgn * rw, yr), (cx + sgn * (rw + 4), yr - 9), (cx + sgn * (rw - 2), yr - 13)], 2.4, kgold)
        tx, ty = bot[0] if sgn < 0 else bot[-1]
        cv.line([(tx, ty), (tx + sgn * 6, ty - 8)], 2.2, kgold)


def hall_body(cv, cx, yb, w, h, kred, kwin, kgold, cols=6):
    cv.rect(cx - w / 2, yb - h, cx + w / 2, yb, kred)
    cw = w / cols
    for i in range(cols):
        x0 = cx - w / 2 + i * cw
        cv.rect(x0 + cw * 0.22, yb - h * 0.82, x0 + cw * 0.78, yb - h * 0.12, kwin)
        # 窗棂
        xm = x0 + cw * 0.5
        cv.line([(xm, yb - h * 0.82), (xm, yb - h * 0.12)], 1.3, kred)
        for j in range(1, 4):
            yy = yb - h * 0.82 + j * h * 0.175
            cv.line([(x0 + cw * 0.22, yy), (x0 + cw * 0.78, yy)], 1.1, kred)
    cv.line([(cx - w / 2, yb - h), (cx + w / 2, yb - h)], 2, kgold)


def lantern(cv, x, y, s, kred, kgold):
    cv.line([(x, y - 10 * s), (x, y - 4 * s)], 1.0, kgold)
    cv.ell(x, y + 2 * s, 5 * s, 6.5 * s, kred)
    cv.rect(x - 2.5 * s, y - 5.5 * s, x + 2.5 * s, y - 3.5 * s, kgold)
    cv.line([(x, y + 8 * s), (x, y + 14 * s)], 1.0, kgold)


# ----------------------------------------------------------------------------
# 各层
# ----------------------------------------------------------------------------
CREAM = (1.0, 0.95, 0.85)
GOLD = (1.0, 0.80, 0.42)


def layer_sky():
    mx, my = 120, 70
    cv = Cv(mx, my)
    cv.rect(-mx, -my, FW + mx, FH + my, 1)
    cv.ell(MOON[0], MOON[1], MOON_R, MOON_R, 0)
    # 月外细环
    pts = [(MOON[0] + 128 * math.cos(a), MOON[1] + 128 * math.sin(a)) for a in np.linspace(0, TAU, 200)]
    cv.line(pts, 2.2, 0)
    # 天空纸上切出的云纹细线
    rng = np.random.default_rng(3)
    for (x, y, s) in [(260, 150, 1.4), (620, 90, 1.0), (1700, 120, 1.1), (980, 200, 0.8), (1820, 380, 0.9), (120, 420, 0.9)]:
        for j in range(3):
            r0 = 30 * s * (1 - 0.28 * j)
            pts = [(x + j * 40 * s + r0 * math.cos(a), y + r0 * 0.6 * math.sin(a)) for a in np.linspace(math.pi, TAU * 1.05, 40)]
            cv.line(pts, 1.6, 0)
        cv.line([(x - 60 * s, y + 18 * s), (x + 150 * s, y + 18 * s)], 1.6, 0)
    for _ in range(40):  # 星点
        x, y = rng.uniform(0, FW), rng.uniform(0, 420)
        if (x - MOON[0]) ** 2 + (y - MOON[1]) ** 2 > 160 ** 2:
            r = rng.uniform(0.8, 1.8)
            cv.ell(x, y, r, r, 0)
    idx = cv.array()
    a = downsample_mats(idx, SS, [1])[1]
    H, W = cv.H, cv.W
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    B = backlight(xx - mx, yy - my, moon=True)
    Bs = backlight(xx - mx, yy - my, moon=False)
    fb = fiber(H, W, 11)
    T = 0.80 * np.clip(1 + 0.13 * fb, 0.5, 1.6)
    paper = np.array(CREAM, np.float32) * (0.05 + T[..., None] * Bs)
    img = B * (1 - a[..., None]) + paper * a[..., None]
    return dict(img=img.astype(np.float32), mx=mx, my=my)


def layer_far_mtn():
    cv = Cv(120, 70)
    rng = np.random.default_rng(21)
    xs = np.linspace(-120, FW + 120, 900)
    specs = [(-40, 560, 110, 0.4), (90, 600, 80, 0.35), (230, 520, 90, 0.4), (380, 590, 70, 0.3), (520, 540, 100, 0.45),
             (700, 610, 120, 0.5), (1180, 600, 110, 0.45), (1330, 540, 80, 0.35), (1480, 600, 90, 0.4),
             (1620, 500, 85, 0.35), (1760, 570, 90, 0.4), (1900, 520, 100, 0.4), (2000, 600, 90, 0.4)]
    ys = pillars(xs, specs, 760, seed=1, rough=3)
    mountain_poly(cv, xs, ys, 1)
    strata(cv, xs, ys, 760, rng, n=2, gap=28, w=1.8)
    for (x, y) in [(232, 523), (1622, 503), (1332, 543)]:
        pine_tree(cv, x, y, 0.7, 1)
    mats = {1: ((0.82, 0.92, 0.88), 0.74, 0.06)}
    return build_layer(cv, mats, (4, 3, 5, 0.22), 31, light_att=0.95)


def layer_cloud_band():
    mx = 260
    cv = Cv(mx, 70)
    rng = np.random.default_rng(5)
    x = -mx + 40
    while x < FW + mx:
        s = rng.uniform(0.7, 1.15)
        ruyi_cloud(cv, x, 640 + rng.uniform(-30, 30), s, 1, cut=0, flip=rng.random() < 0.5)
        x += rng.uniform(170, 260)
    # 飘带
    for y0 in (690, 712):
        pts = [(xx, y0 + 6 * math.sin(xx / 90)) for xx in np.linspace(-mx, FW + mx, 300)]
        cv.line(pts, 4, 1)
    mats = {1: ((0.98, 0.95, 0.88), 0.62, 0.07)}
    return build_layer(cv, mats, (5, 4, 6, 0.28), 41, light_att=0.9)


def waterfall_spec(x0, y0, y1, n, spread, seed):
    rng = np.random.default_rng(seed)
    strips = []
    for j in range(n):
        xj = x0 + (j - (n - 1) / 2) * spread + rng.uniform(-1.5, 1.5)
        w = rng.uniform(2.5, 6.0)
        yt = y0 + rng.uniform(0, 25)
        strips.append((xj, w, yt, rng.uniform(0, 1)))
    return dict(strips=strips, y0=y0, y1=y1, fan=0.06)


def draw_waterfall(cv, spec, k_of_j):
    for j, (xj, w, yt, _) in enumerate(spec['strips']):
        ys = np.linspace(yt, spec['y1'], 60)
        xc = spec['strips'][len(spec['strips']) // 2][0]
        left, right = [], []
        for y in ys:
            dx = (xj - xc) * spec['fan'] * ((y - yt) / 100.0) + 2.0 * math.sin(y / 40 + j)
            ww = w * (1 + 0.3 * (y - yt) / 300)
            left.append((xj + dx - ww / 2, y))
            right.append((xj + dx + ww / 2, y))
        cv.poly(left + right[::-1], k_of_j(j))


def build_waterfall_patch(spec, mx, my, seed):
    """瀑布单独作为一个小 patch，逐帧算亮度流动。"""
    xs = [s[0] for s in spec['strips']]
    pad = 40
    bx0 = int(min(xs) - pad - 20)
    bx1 = int(max(xs) + pad + 20)
    by0 = int(spec['y0'] - pad)
    by1 = int(spec['y1'] + pad)
    w, h = bx1 - bx0, by1 - by0
    cv = Cv(-bx0, -by0, w=w, h=h)
    n = len(spec['strips'])
    draw_waterfall(cv, spec, lambda j: j + 1)
    ms = downsample_mats(cv.array(), SS, list(range(1, n + 1)))
    a = np.zeros((h, w), np.float32)
    ph = np.zeros((h, w), np.float32)
    for j in range(n):
        a += ms[j + 1]
        ph += ms[j + 1] * spec['strips'][j][3]
    ph = ph / np.maximum(a, 1e-6)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    L = backlight(xx + bx0, yy + by0, moon=False)
    fb = fiber(h, w, seed)
    sh = cv2.GaussianBlur(a, (0, 0), 6)
    shs = np.zeros_like(sh)
    shs[8:, 5:] = sh[:-8, :-5]
    M = (1 - a) * (1 - 0.3 * shs)
    return dict(a=a, ph=ph, L=L, fb=fb, M=M, yy=yy + by0, ox=bx0 + mx, oy=by0 + my, mx=mx, my=my, w=w, h=h)


WF_PERIOD_PX = 240.0
WF_CYCLE_FRAMES = 45  # 1.5 s 一周期，一圈 128 次


def waterfall_frame(wp, frame):
    ph = (frame % WF_CYCLE_FRAMES) / WF_CYCLE_FRAMES
    y = (wp['yy'] - ph * WF_PERIOD_PX) / WF_PERIOD_PX
    p = wp['ph']
    pat = 0.5 + 0.5 * np.sin(TAU * (3 * y + p)) * (0.65 + 0.35 * np.sin(TAU * (y + 2 * p)))
    pat = 0.40 + 0.75 * pat
    T = 0.78 * (1 + 0.12 * wp['fb']) * pat
    col = np.array([0.86, 0.96, 0.98], np.float32) * (0.10 + T[..., None] * wp['L'])
    P = col * wp['a'][..., None]
    W = np.concatenate([wp['M'][..., None], P], axis=2).astype(np.float32)
    return dict(W=W, ox=wp['ox'], oy=wp['oy'], mx=wp['mx'], my=wp['my'])


def layer_mid_mtn():
    cv = Cv(120, 70)
    rng = np.random.default_rng(7)
    xs = np.linspace(-120, FW + 120, 1000)
    specs = [(-60, 330, 120, 0.3), (120, 430, 95, 0.3), (300, 360, 80, 0.28), (440, 450, 70, 0.3), (560, 560, 80, 0.35),
             (1380, 560, 80, 0.35), (1500, 450, 75, 0.3), (1660, 380, 85, 0.28), (1820, 470, 90, 0.3), (1990, 360, 110, 0.3)]
    ys = pillars(xs, specs, 1150, seed=2, rough=4)
    mountain_poly(cv, xs, ys, 1)
    strata(cv, xs, ys, 1150, rng, n=4, gap=40, w=2.4, minh=90)
    for (x, y, s) in [(300, 362, 1.0), (1660, 382, 1.0), (125, 432, 0.8), (1500, 452, 0.9), (1990, 362, 1.1)]:
        pine_tree(cv, x - 10, y, s, 1)
        pine_tree(cv, x + 16, y + 2, s * 0.7, 1)
    # 瀑布处的山体缺口
    cv.rect(435, 470, 452, 1150, 0)
    mats = {1: ((0.66, 0.84, 0.80), 0.58, 0.06)}
    return build_layer(cv, mats, (7, 5, 8, 0.34), 51, light_att=0.95)


def layer_palace():
    cv = Cv(120, 70)
    rng = np.random.default_rng(9)
    ROCK, ROOF, RED, GLD, WIN, STONE = 1, 2, 3, 4, 9, 5
    xs = np.linspace(560, 1360, 700)
    specs = [(960, 500, 185, 0.14), (765, 545, 58, 0.22), (1205, 575, 60, 0.22), (960, 820, 330, 0.5)]
    ys = pillars(xs, specs, 1150, seed=4, rough=3)
    mountain_poly(cv, xs, ys, ROCK)
    strata(cv, xs, ys, 1150, rng, n=5, gap=44, w=2.6, minh=150)
    cv.poly([(796, 474), (1124, 474), (1090, 520), (1050, 560), (870, 560), (830, 520)], ROCK)  # 台基
    # 台阶
    for i in range(10):
        y = 478 + i * 9
        cv.line([(955 - 14, y), (965 + 14, y)], 2, 0)
    # 主殿
    cv.rect(810, 455, 1110, 475, STONE)
    for i in range(8):
        cv.line([(818 + i * 40, 459), (818 + i * 40, 471)], 1.4, 0)  # 栏杆镂空
    hall_body(cv, 960, 455, 230, 62, RED, WIN, GLD, cols=6)
    roof(cv, 960, 395, 330, 42, 18, ROOF, GLD)
    hall_body(cv, 960, 360, 150, 46, RED, WIN, GLD, cols=4)
    roof(cv, 960, 316, 230, 50, 16, ROOF, GLD)
    cv.ell(960, 262, 6, 6, GLD)
    for x in (830, 880, 1040, 1090):
        lantern(cv, x, 408, 1.0, RED, GLD)
    # 宝塔（左）
    yb = 548
    w = 64
    for i in range(5):
        h = 34 - i * 3
        cv.rect(760 - w / 2 * 0.62, yb - h, 760 + w / 2 * 0.62, yb, RED)
        cv.rect(760 - 5, yb - h * 0.8, 760 + 5, yb - h * 0.15, WIN)
        roof(cv, 760, yb - h + 2, w, 16, 8, ROOF, GLD, slits=False)
        yb -= h + 12
        w *= 0.86
    cv.line([(760, yb + 10), (760, yb - 34)], 3, GLD)
    for j in range(4):
        cv.ell(760, yb + 2 - j * 8, 6 - j, 2, GLD)
    # 六角亭（右）
    yb = 578
    cv.rect(1160, yb - 8, 1250, yb, STONE)
    for x in (1170, 1190, 1220, 1240):
        cv.rect(x - 2.5, yb - 52, x + 2.5, yb - 8, RED)
    cv.line([(1166, yb - 30), (1244, yb - 30)], 2, RED)
    pts_bot = [(1205 + (u - 0.5) * 120, yb - 52 - 12 * abs(2 * u - 1) ** 3) for u in np.linspace(0, 1, 25)]
    cv.poly(pts_bot + [(1205, yb - 112)], ROOF)
    cv.line(pts_bot, 2.2, GLD)
    cv.line([(1205, yb - 112), (1205, yb - 130)], 2.5, GLD)
    cv.ell(1205, yb - 132, 4, 4, GLD)
    for i in range(1, 6):
        u = i / 6
        x = 1205 + (u - 0.5) * 112
        cv.line([(x, yb - 55 - 10 * abs(2 * u - 1) ** 3), (1205 + (x - 1205) * 0.25, yb - 100)], 1.3, 0)
    lantern(cv, 1150, yb - 52, 0.9, RED, GLD)
    lantern(cv, 1260, yb - 52, 0.9, RED, GLD)
    mats = {ROCK: ((0.74, 0.84, 0.78), 0.44, 0.07), ROOF: ((0.30, 0.60, 0.60), 0.30, 0.10),
            RED: ((0.92, 0.30, 0.18), 0.40, 0.10), GLD: (GOLD, 0.12, 0.70), STONE: ((0.88, 0.86, 0.78), 0.30, 0.10)}
    # 窗与灯笼的发光图
    idx = cv.array()
    win = downsample_mats(idx, SS, [WIN, RED])
    lay = build_layer(cv, mats, (8, 6, 9, 0.40), 61, light_att=1.0, crop=False)
    wm = win[WIN]
    glow = cv2.GaussianBlur(wm, (0, 0), 6) * 0.9 + cv2.GaussianBlur(wm, (0, 0), 22) * 0.6 + wm * 0.8
    E = glow[..., None] * np.array([1.0, 0.72, 0.36], np.float32)
    ys_, xs_ = np.nonzero(glow > 0.003)
    y0, y1, x0, x1 = ys_.min(), ys_.max() + 1, xs_.min(), xs_.max() + 1
    emis = dict(W=np.ascontiguousarray(E[y0:y1, x0:x1]), ox=x0, oy=y0, mx=cv.mx, my=cv.my)
    # 窗洞本身透出暖光（基础亮度，不随钟声）
    Wt = lay['W']
    Wt[..., 1:] += (wm[..., None] * np.array([1.0, 0.78, 0.45], np.float32) * 0.55) * 1.0
    Wt[..., 0] *= (1 - wm * 0.6)
    M = Wt[..., 0]
    mask = (M < 0.999) | (Wt[..., 1:].max(axis=2) > 1e-4)
    ys_, xs_ = np.nonzero(mask)
    y0, y1, x0, x1 = ys_.min(), ys_.max() + 1, xs_.min(), xs_.max() + 1
    lay = dict(W=np.ascontiguousarray(Wt[y0:y1, x0:x1]), ox=x0, oy=y0, mx=cv.mx, my=cv.my)
    return lay, emis


def layer_bridge():
    cv = Cv(120, 70)
    rng = np.random.default_rng(13)
    ROCK, ROOF, RED, GLD, STONE = 1, 2, 3, 4, 5
    xs = np.linspace(1440, 1780, 400)
    ys = pillars(xs, [(1610, 590, 110, 0.22), (1700, 650, 80, 0.3)], 1150, seed=6, rough=3)
    mountain_poly(cv, xs, ys, ROCK)
    strata(cv, xs, ys, 1150, rng, n=5, gap=42, w=2.4, minh=120)
    # 小亭
    cv.rect(1570, 582, 1650, 592, STONE)
    for x in (1580, 1605, 1630):
        cv.rect(x - 2, 548, x + 2, 584, RED)
    roof(cv, 1605, 550, 110, 34, 10, ROOF, GLD, slits=False)
    # 廊桥：主峰右缘 (1250, 640) → 右峰 (1570, 600)
    def deck(u):
        x = 1235 + (1575 - 1235) * u
        y = 640 + (602 - 640) * u - 46 * math.sin(math.pi * u)
        return x, y
    us = np.linspace(0, 1, 80)
    top = [deck(u) for u in us]
    cv.line(top, 7, STONE)
    under = [(x, y + 4 + 26 * math.sin(math.pi * u) ** 0.4) for (x, y), u in zip(top, us)]
    cv.poly([(x, y) for x, y in top] + under[::-1], STONE)
    for i in range(0, 80, 8):  # 拱下镂空
        x, y = top[i]
        cv.ell(x, y + 14, 3, 5, 0)
    # 柱与顶
    roofb = [(x, y - 36) for x, y in top]
    for i in range(0, 80, 5):
        x, y = top[i]
        cv.line([(x, y - 3), (x, y - 36)], 2.6, RED)
    cv.line([(x, y - 12) for x, y in top], 1.6, RED)  # 栏杆
    cv.poly([(x - 4 if i == 0 else x, y) for i, (x, y) in enumerate(roofb)] +
            [(x, y - 13) for x, y in roofb[::-1]], ROOF)
    cv.line(roofb, 2.0, GLD)
    for i in range(3, 78, 4):
        x, y = roofb[i]
        cv.line([(x, y - 2), (x, y - 11)], 1.2, 0)
    for i in (16, 40, 64):
        x, y = roofb[i]
        lantern(cv, x, y + 9, 0.8, RED, GLD)
    mats = {ROCK: ((0.70, 0.80, 0.74), 0.38, 0.07), ROOF: ((0.28, 0.56, 0.56), 0.26, 0.10),
            RED: ((0.92, 0.30, 0.18), 0.34, 0.10), GLD: (GOLD, 0.10, 0.70), STONE: ((0.90, 0.88, 0.80), 0.28, 0.10)}
    return build_layer(cv, mats, (8, 6, 10, 0.40), 71, light_att=1.0)


def layer_near_cloud():
    mx = 280
    cv = Cv(mx, 70)
    rng = np.random.default_rng(17)
    x = -mx + 60
    i = 0
    while x < FW + mx:
        s = rng.uniform(1.3, 2.0)
        y = 900 + rng.uniform(-50, 40) + (30 if i % 2 else 0)
        ruyi_cloud(cv, x, y, s, 1, cut=0, flip=rng.random() < 0.5)
        x += rng.uniform(150, 230)
        i += 1
    xs = np.linspace(-mx, FW + mx, 500)
    ys = 975 + 18 * np.sin(xs / 110) + 10 * np.sin(xs / 41 + 1)
    mountain_poly(cv, xs, ys, 1)
    for j in range(2):  # 云海里的波纹镂空
        pts = [(xx, 1015 + j * 26 + 8 * math.sin(xx / 60 + j)) for xx in np.linspace(-mx, FW + mx, 400)]
        cv.line(pts, 2.2, 0)
    mats = {1: ((1.0, 0.98, 0.95), 0.74, 0.12)}
    return build_layer(cv, mats, (10, 7, 11, 0.42), 81, light_att=0.95)


def layer_foreground():
    mx, my = 120, 70
    cv = Cv(mx, my)
    FR, PINE, TRUNK, GLD, ROCK = 1, 2, 3, 4, 5
    # —— 灯框 ——
    inset_x, inset_y, rad = 46, 40, 70
    per = []
    W0, H0 = FW - 2 * inset_x, FH - 2 * inset_y
    # 圆角矩形周线
    n = 1400
    L_total = 2 * (W0 + H0)
    pts = []
    for i in range(n):
        s = i / n * L_total
        if s < W0:
            x, y, nx, ny = inset_x + s, inset_y, 0, 1
        elif s < W0 + H0:
            x, y, nx, ny = FW - inset_x, inset_y + (s - W0), -1, 0
        elif s < 2 * W0 + H0:
            x, y, nx, ny = FW - inset_x - (s - W0 - H0), FH - inset_y, 0, -1
        else:
            x, y, nx, ny = inset_x, FH - inset_y - (s - 2 * W0 - H0), 1, 0
        bump_ = 9 * abs(math.sin(math.pi * s / 48.0))
        pts.append((x + nx * bump_, y + ny * bump_))
    cv.rect(-mx, -my, FW + mx, FH + my, FR)
    cv.poly(pts, 0)
    # —— 松枝（左上） ——
    def bez(p0, p1, p2, p3, n=60):
        out = []
        for t in np.linspace(0, 1, n):
            a = (1 - t) ** 3; b = 3 * (1 - t) ** 2 * t; c = 3 * (1 - t) * t * t; d = t ** 3
            out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
        return out
    main = bez((-130, 330), (60, 250), (180, 120), (470, 150))
    for i, (x, y) in enumerate(main):
        r = 22 * (1 - i / len(main)) + 4
        cv.ell(x, y, r, r * 0.8, TRUNK)
    br2 = bez((120, 210), (190, 260), (260, 300), (350, 300), 40)
    for i, (x, y) in enumerate(br2):
        cv.ell(x, y, 7 * (1 - i / 40) + 2, 6 * (1 - i / 40) + 2, TRUNK)
    tufts = [(470, 140, 70, 0.0), (380, 105, 60, -0.3), (300, 160, 55, 0.2), (350, 300, 58, 0.1), (250, 95, 50, -0.2),
             (200, 230, 50, 0.3), (540, 175, 45, 0.15), (430, 210, 40, 0.0)]
    for (x, y, r, rot) in tufts:
        pts = [(x + r * math.cos(a + rot), y - r * 0.42 * math.sin(a) + r * 0.05) for a in np.linspace(0, math.pi, 30)]
        cv.poly(pts + [(x + r * 0.3, y + 8), (x - r * 0.3, y + 8)], PINE)
        for a in np.linspace(0.12, math.pi - 0.12, 15):  # 松针镂空
            cv.line([(x + r * 0.15 * math.cos(a + rot), y - r * 0.06 * math.sin(a)),
                     (x + r * 0.9 * math.cos(a + rot), y - r * 0.38 * math.sin(a))], 1.5, 0)
    # —— 右下山石（太湖石） ——
    pts = [(1675, 1150), (1690, 1038), (1720, 996), (1765, 978), (1780, 947), (1825, 926), (1870, 940), (1892, 905),
           (1938, 898), (1975, 919), (2035, 926), (2035, 1150)]
    cv.poly(pts, ROCK)
    for (x, y, rx, ry) in [(1780, 1017, 22, 30), (1855, 975, 18, 14), (1922, 954, 14, 22), (1825, 1052, 30, 18), (1952, 1017, 26, 34)]:
        cv.ell(x, y, rx, ry, 0)
    for i in range(5):  # 兰草
        x0 = 1720 + i * 12
        cv.line([(x0, 1040), (x0 - 40 - i * 12, 975 - i * 8), (x0 - 90 - i * 18, 965 - i * 14)], 2.0, PINE)
    # 四角圆角补（用如意角花）
    for (x, y, fx, fy) in [(inset_x, inset_y, 1, 1), (FW - inset_x, inset_y, -1, 1), (inset_x, FH - inset_y, 1, -1),
                           (FW - inset_x, FH - inset_y, -1, -1)]:
        cv.poly([(x, y), (x + fx * rad, y), (x, y + fy * rad)], FR)
        c = [(x + fx * (rad * 0.62 + 18 * math.cos(a)), y + fy * (rad * 0.62 + 18 * math.sin(a))) for a in np.linspace(0, TAU, 40)]
        cv.line(c, 2.0, GLD)
        cv.ell(x + fx * rad * 0.62 + fx * 10, y + fy * rad * 0.62 + fy * 10, 5, 5, GLD)
    # 金线：沿内缘外侧 14px 的规整圆角框
    g = [(inset_x - 16, inset_y - 14), (FW - inset_x + 16, inset_y - 14), (FW - inset_x + 16, FH - inset_y + 14),
         (inset_x - 16, FH - inset_y + 14), (inset_x - 16, inset_y - 14)]
    cv.line(g, 2.2, GLD)
    mats = {FR: ((0.62, 0.18, 0.11), 0.10, 0.13), PINE: ((0.22, 0.32, 0.26), 0.10, 0.09), TRUNK: ((0.36, 0.22, 0.15), 0.07, 0.10),
            GLD: (GOLD, 0.05, 0.75), ROCK: ((0.55, 0.46, 0.38), 0.16, 0.16)}
    return build_layer(cv, mats, (14, 10, 16, 0.55), 91, light_att=1.0)


# ----------------------------------------------------------------------------
# 仙鹤（皮影式关节）
# ----------------------------------------------------------------------------
CR_W, CR_H = 330, 260
CR_MATS = {1: ((1.0, 0.98, 0.93), 0.45, 0.10), 2: ((0.16, 0.13, 0.12), 0.07, 0.08), 3: ((0.95, 0.18, 0.12), 0.50, 0.10),
           4: (GOLD, 0.10, 0.75), 5: ((0.85, 0.85, 0.82), 0.30, 0.08)}


def _rot(pts, ox, oy, ang):
    c, s = math.cos(ang), math.sin(ang)
    return [(ox + x * c - y * s, oy + x * s + y * c) for x, y in pts]


def draw_crane(phi, s):
    w, h = int(CR_W * s) + 2, int(CR_H * s) + 2
    ss = SS
    im = Image.new('L', (w * ss, h * ss), 0)
    d = ImageDraw.Draw(im)
    k = ss * s

    def P(pts):
        return [(x * k, y * k) for x, y in pts]

    def poly(pts, c):
        d.polygon(P(pts), fill=c)

    def line(pts, wd, c):
        d.line(P(pts), fill=c, width=max(1, int(wd * k)), joint='curve')

    def ell(cx, cy, rx, ry, c, ang=0.0):
        pts = [(cx + rx * math.cos(a) * math.cos(ang) - ry * math.sin(a) * math.sin(ang),
                cy + rx * math.cos(a) * math.sin(ang) + ry * math.sin(a) * math.cos(ang)) for a in np.linspace(0, TAU, 28)]
        poly(pts, c)

    bob = 5 * math.sin(phi + 1.2)
    sx, sy = 160, 140 + bob
    th1 = -math.radians(18 + 60 * (1 - math.cos(phi)))   # 上 ↔ 下
    th2 = math.radians(30 * math.sin(phi - 0.9))

    def wing(col, dx, dy, scale):
        ox, oy = sx + dx, sy - 8 + dy
        inner = [(-13, 0), (15, 0), (12, -58), (-16, -55)]

        # 局部坐标：-y 为翼展方向；角度 0 = 竖直向上，负值向后下方摆
        def tr(pts, bx, by, an):
            return [(bx + (x * math.cos(an) - y * math.sin(an)) * scale, by + (x * math.sin(an) + y * math.cos(an)) * scale) for x, y in pts]
        a_in = th1
        pts_in = tr(inner, ox, oy, a_in)
        poly(pts_in, col)
        ex, ey = tr([(-2, -56)], ox, oy, a_in)[0]
        a_out = a_in + th2
        outer_w = [(-13, 0), (13, 0), (8, -40), (-17, -38)]
        outer_b = [(-17, -38), (8, -40), (2, -78), (-8, -86), (-20, -66)]
        poly(tr(outer_w, ex, ey, a_out), col)
        poly(tr(outer_b, ex, ey, a_out), 2)
        for f in range(4):  # 羽缝镂空
            fx = -12 + f * 6
            line(tr([(fx, -42), (fx + 4, -70)], ex, ey, a_out), 1.1, 0)
        for f in range(3):
            fx = -8 + f * 7
            line(tr([(fx, -8), (fx + 2, -48)], ox, oy, a_in), 1.0, 0)
        ell(ox, oy, 3.2 * scale, 3.2 * scale, 4)
        ell(ex, ey, 2.6 * scale, 2.6 * scale, 4)

    # 远侧翅（略灰，偏后）
    wing(5, -14, 4, 0.92)
    # 腿
    line([(118, sy + 10), (30, sy + 22)], 3.2, 2)
    line([(118, sy + 6), (34, sy + 14)], 3.0, 2)
    # 尾羽
    poly([(112, sy - 2), (84, sy - 6), (78, sy + 6), (88, sy + 14), (114, sy + 12)], 2)
    # 身体
    ell(152, sy + 2, 44, 17, 1, ang=-0.1)
    # 颈、头
    neck = [(186, sy - 4), (215, sy - 14), (244, sy - 22)]
    line(neck, 8, 1)
    line([(226, sy - 17), (244, sy - 22)], 8.5, 2)  # 黑颈
    ell(250, sy - 24, 8, 7, 1)
    poly([(256, sy - 27), (290, sy - 22), (256, sy - 20)], 2)
    ell(249, sy - 29, 4, 3, 3)
    ell(252, sy - 25, 1.3, 1.3, 0)
    ell(186, sy - 2, 3, 3, 4)  # 颈关节铆钉
    ell(122, sy + 8, 2.5, 2.5, 4)
    # 近侧翅
    wing(1, 0, 0, 1.0)
    idx = np.asarray(im)
    ms = downsample_mats(idx, ss, list(CR_MATS.keys()))
    return ms, w, h


def crane_patch(phi, s, flip, x, y, d, Lfun):
    ms, w, h = draw_crane(phi, s)
    a = np.zeros((h, w), np.float32)
    alb = np.zeros((h, w, 3), np.float32)
    T = np.zeros((h, w), np.float32)
    am = np.zeros((h, w), np.float32)
    for kk, (rgb, t, ambv) in CR_MATS.items():
        m = ms[kk]
        a += m
        alb += m[..., None] * np.array(rgb, np.float32)
        T += m * t
        am += m * ambv
    sf = np.maximum(a, 1e-6)
    alb /= sf[..., None]; T /= sf; am /= sf
    if flip:
        a = a[:, ::-1]; alb = alb[:, ::-1]; T = T[:, ::-1]; am = am[:, ::-1]
    L = Lfun(x + w / 2, y + h / 2)
    P = alb * (am[..., None] + T[..., None] * L) * a[..., None]
    pad = 24
    H2, W2 = h + 2 * pad, w + 2 * pad
    A = np.zeros((H2, W2), np.float32)
    A[pad:pad + h, pad:pad + w] = a
    sh = cv2.GaussianBlur(A, (0, 0), 5)
    shs = np.zeros_like(sh)
    shs[14:, 9:] = sh[:-14, :-9]
    M = (1 - A) * (1 - 0.33 * shs)
    PP = np.zeros((H2, W2, 3), np.float32)
    PP[pad:pad + h, pad:pad + w] = P
    W = np.concatenate([M[..., None], PP], axis=2).astype(np.float32)
    return dict(W=W, ox=x - pad, oy=y - pad, mx=0, my=0, d=d)


# 飞行计划：(起始时间, 时长, 方向(1=向右), y, 尺度, 深度, 振翅周期, 相位)
FLIGHTS = [
    (38.0, 46.0, 1, 300, 0.85, 0.90, 1.55, 0.0),
    (40.5, 46.0, 1, 350, 0.75, 0.90, 1.48, 1.7),
    (43.5, 47.0, 1, 270, 0.68, 0.90, 1.62, 3.1),
    (101.0, 26.0, -1, 205, 0.50, 0.45, 1.70, 0.4),
    (131.0, 40.0, -1, 470, 1.25, 0.95, 1.45, 0.9),
    (134.0, 41.0, -1, 400, 1.05, 0.95, 1.52, 2.6),
]


def crane_states(t):
    out = []
    for (t0, dur, dirn, y0, s, d, pf, ph) in FLIGHTS:
        age = (t - t0) % LOOP
        if age > dur:
            continue
        u = age / dur
        w = CR_W * s
        if dirn > 0:
            x = -w - 120 + (FW + w + 240) * u
        else:
            x = FW + 120 - (FW + w + 240) * u
        y = y0 - 40 * u + 18 * math.sin(TAU * u * 1.3 + ph)
        if (t0, y0) == (101.0, 205):  # 掠过月亮
            y = y0 + 25 * math.sin(math.pi * u)
        phi = TAU * age / pf + ph
        out.append((phi, s, dirn < 0, x, y, d))
    return out


# ----------------------------------------------------------------------------
# 金色光点
# ----------------------------------------------------------------------------
def make_particles():
    rng = np.random.default_rng(99)
    P = []
    for _ in range(70):
        P.append(dict(t0=rng.uniform(0, LOOP), life=rng.uniform(10, 18), x=rng.uniform(80, FW - 80), y=rng.uniform(-20, 420),
                      vy=rng.uniform(16, 36), A=rng.uniform(8, 26), w=rng.uniform(0.3, 0.8), s=rng.uniform(1.0, 2.2),
                      b=rng.uniform(0.25, 0.65), ph=rng.uniform(0, TAU)))
    for tb, up in ((31.2, True), (143.2, True), (176.2, False)):
        for _ in range(45):
            if up:
                x, y, vy = rng.normal(960, 330), rng.uniform(860, 1000), -rng.uniform(40, 95)
            else:
                x, y, vy = rng.normal(960, 380), rng.uniform(300, 560), rng.uniform(50, 120)
            P.append(dict(t0=tb + rng.uniform(0, 1.4), life=rng.uniform(4.5, 8.5), x=x, y=y, vy=vy, A=rng.uniform(5, 18),
                          w=rng.uniform(0.6, 1.4), s=rng.uniform(1.0, 2.0), b=rng.uniform(0.4, 0.9), ph=rng.uniform(0, TAU)))
    return P


PARTS = make_particles()
GOLD_ADD = np.array([1.0, 0.78, 0.40], np.float32)


def draw_particles(acc, t, offx, offy):
    for p in PARTS:
        age = (t - p['t0']) % LOOP
        if age > p['life']:
            continue
        x = p['x'] + p['A'] * math.sin(p['w'] * age + p['ph']) + offx
        y = p['y'] + p['vy'] * age + offy
        fade = math.sin(math.pi * age / p['life']) ** 1.5
        tw = 0.65 + 0.35 * math.sin(age * 6.0 + p['ph'])
        b = p['b'] * fade * tw
        s = p['s']
        R = int(s * 7) + 2
        xi, yi = int(x), int(y)
        x0, x1, y0, y1 = max(0, xi - R), min(FW, xi + R + 1), max(0, yi - R), min(FH, yi + R + 1)
        if x0 >= x1 or y0 >= y1:
            continue
        gx = np.arange(x0, x1, dtype=np.float32) - x
        gy = np.arange(y0, y1, dtype=np.float32) - y
        r2 = gy[:, None] ** 2 + gx[None, :] ** 2
        g = (np.exp(-r2 / (2 * s * s)) * 1.2 + 0.25 * np.exp(-r2 / (2 * (2.6 * s) ** 2))) * b
        acc[y0:y1, x0:x1] += g[..., None] * GOLD_ADD


# ----------------------------------------------------------------------------
# 合成
# ----------------------------------------------------------------------------
def make_tone_lut():
    x = np.arange(4096, dtype=np.float32) / 1024.0
    k = 0.78
    y = np.where(x < k, x, k + (1 - k) * (1 - np.exp(-(x - k) / (1 - k))))
    return np.clip(np.round(y * 255), 0, 255).astype(np.uint8)


class Scene:
    def __init__(self):
        t0 = time.time()
        self.sky = layer_sky()
        far = layer_far_mtn()
        band = layer_cloud_band()
        mid = layer_mid_mtn()
        pal, self.emis = layer_palace()
        bri = layer_bridge()
        near = layer_near_cloud()
        fg = layer_foreground()
        self.wfA = build_waterfall_patch(waterfall_spec(444, 470, 960, 5, 4.2, 1), 120, 70, 201)
        self.wfB = build_waterfall_patch(waterfall_spec(1520, 650, 1000, 9, 5.0, 2), 120, 70, 202)
        th = lambda t: TAU * t / LOOP
        far['d'] = 0.20
        band['d'] = 0.32; band['drift'] = lambda t: (80 * math.sin(th(t) + 1.2), 0)
        mid['d'] = 0.45
        pal['d'] = 0.60
        self.emis['d'] = 0.60
        bri['d'] = 0.72
        near['d'] = 0.85; near['drift'] = lambda t: (-105 * math.sin(th(t) + 0.3) + 18 * math.sin(3 * th(t)), 0)
        fg['d'] = 1.0
        self.stack = [('far', far), ('band', band), ('mid', mid), ('wfA', None), ('pal', pal), ('bri', bri), ('wfB', None),
                      ('cranes_far', None), ('near', near), ('cranes', None), ('fg', fg)]
        self.lut = make_tone_lut()
        yy, xx = np.mgrid[0:FH, 0:FW].astype(np.float32)
        r = ((xx - CX) / CX) ** 2 + ((yy - CY) / CY) ** 2
        self.vig = (1 - 0.22 * np.clip(r, 0, 2) ** 1.3).clip(0.3, 1)[..., None].astype(np.float32)
        print(f'precompute {time.time() - t0:.1f}s', file=sys.stderr)

    @staticmethod
    def affine(t, d, drift=None):
        cx, cy, z = camera(t)
        s = 1 + z * d
        ox, oy = cx * d, cy * d
        if drift:
            dx, dy = drift(t)
            ox += dx; oy += dy
        return s, ox, oy

    def place(self, acc, patch, t, d, drift=None, additive=False, gain=1.0):
        s, offx, offy = self.affine(t, d, drift)
        W = patch['W']
        h, w = W.shape[:2]
        tx = s * (patch['ox'] - patch['mx'] - CX) + CX + offx
        ty = s * (patch['oy'] - patch['my'] - CY) + CY + offy
        bx0, by0 = max(0, int(math.floor(tx))), max(0, int(math.floor(ty)))
        bx1, by1 = min(FW, int(math.ceil(tx + s * w))), min(FH, int(math.ceil(ty + s * h)))
        if bx1 <= bx0 or by1 <= by0:
            return
        Mx = np.array([[s, 0, tx - bx0], [0, s, ty - by0]], np.float32)
        if additive:
            R = cv2.warpAffine(W, Mx, (bx1 - bx0, by1 - by0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
            acc[by0:by1, bx0:bx1] += R * gain
            return
        R = cv2.warpAffine(W, Mx, (bx1 - bx0, by1 - by0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(1, 0, 0, 0))
        sub = acc[by0:by1, bx0:bx1]
        sub *= R[..., :1]
        sub += R[..., 1:]

    def lfun_frame(self, x, y):
        return backlight(np.float32(x), np.float32(y), moon=False)

    def render(self, frame, scale=1.0):
        t = frame / FPS
        # 背景（背光 + 天幕纸）
        s, offx, offy = self.affine(t, 0.10)
        sky = self.sky
        tx = s * (-sky['mx'] - CX) + CX + offx
        ty = s * (-sky['my'] - CY) + CY + offy
        Mx = np.array([[s, 0, tx], [0, s, ty]], np.float32)
        acc = cv2.warpAffine(sky['img'], Mx, (FW, FH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        fl = flash(t)
        cranes = crane_states(t)
        for name, L in self.stack:
            if name == 'wfA':
                self.place(acc, waterfall_frame(self.wfA, frame), t, 0.45)
            elif name == 'wfB':
                self.place(acc, waterfall_frame(self.wfB, frame), t, 0.72)
            elif name in ('cranes', 'cranes_far'):
                for (phi, sc, flip, x, y, d) in cranes:
                    if (d < 0.6) != (name == 'cranes_far'):
                        continue
                    cp = crane_patch(phi, sc, flip, x, y, d, self.lfun_frame)
                    self.place(acc, cp, t, d)
            else:
                self.place(acc, L, t, L['d'], L.get('drift'))
                if name == 'pal':
                    self.place(acc, self.emis, t, 0.60, additive=True, gain=0.30 + 0.85 * fl + 0.05 * math.sin(TAU * t / 8))
        cx, cy, _ = camera(t)
        draw_particles(acc, t, cx * 0.8, cy * 0.8)
        acc *= self.vig
        acc *= brightness(t)
        idx = np.clip(acc * 1024, 0, 4095).astype(np.uint16)
        out = self.lut[idx]
        if scale != 1.0:
            out = cv2.resize(out, (int(round(FW * scale / 2)) * 2, int(round(FH * scale / 2)) * 2), interpolation=cv2.INTER_AREA)
        return out


# ----------------------------------------------------------------------------
SCENE = None
SCALE = 1.0


def _init():
    cv2.setNumThreads(1)


def _work(i):
    return SCENE.render(i, SCALE).tobytes()


def main():
    global SCENE, SCALE
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=['preview', 'video', 'frame'])
    ap.add_argument('out', nargs='?', default='out.mp4')
    ap.add_argument('--scale', type=float, default=1.0)
    ap.add_argument('--frames', type=int, default=NFRAMES)
    ap.add_argument('--start', type=int, default=0)
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--crf', type=int, default=20)
    ap.add_argument('--times', type=str, default='0,45,70,112,152,184')
    args = ap.parse_args()
    SCALE = args.scale
    SCENE = Scene()
    here = os.path.dirname(os.path.abspath(__file__))
    if args.mode in ('preview', 'frame'):
        ts = [float(x) for x in args.times.split(',')]
        imgs = []
        for tt in ts:
            f = int(round(tt * FPS)) % NFRAMES
            t1 = time.time()
            im = SCENE.render(f, SCALE)
            print(f't={tt:6.1f}s frame {f}: {time.time() - t1:.3f}s', file=sys.stderr)
            imgs.append(im)
            if args.mode == 'frame':
                Image.fromarray(im).save(os.path.join(args.out, f'frame_{f:05d}.png'))
        if args.mode == 'preview':
            th = [cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA) for im in imgs]
            while len(th) % 2:
                th.append(np.zeros_like(th[0]))
            gap = 8
            rows = []
            for r in range(0, len(th), 2):
                rows.append(np.concatenate([th[r], np.full((360, gap, 3), 30, np.uint8), th[r + 1]], axis=1))
            sep = np.full((gap, rows[0].shape[1], 3), 30, np.uint8)
            grid = rows[0]
            for rr in rows[1:]:
                grid = np.concatenate([grid, sep, rr], axis=0)
            Image.fromarray(grid).save(args.out if args.out.endswith('.png') else os.path.join(here, 'preview_grid.png'))
        return
    import subprocess
    from multiprocessing import get_context
    W = int(round(FW * SCALE / 2)) * 2 if SCALE != 1.0 else FW
    H = int(round(FH * SCALE / 2)) * 2 if SCALE != 1.0 else FH
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', 'medium', '-crf', str(args.crf), '-pix_fmt', 'yuv420p', '-movflags', '+faststart', args.out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0 = time.time()
    frames = range(args.start, args.start + args.frames)
    with get_context('fork').Pool(args.workers, initializer=_init) as pool:
        for n, buf in enumerate(pool.imap(_work, frames, chunksize=4)):
            ff.stdin.write(buf)
            if n % 300 == 0:
                el = time.time() - t0
                print(f'{n}/{len(frames)}  {el:.0f}s  ({el / max(n, 1):.3f}s/frame)', file=sys.stderr, flush=True)
    ff.stdin.close()
    ff.wait()
    print(f'done {len(frames)} frames in {time.time() - t0:.0f}s', file=sys.stderr)


if __name__ == '__main__':
    main()
