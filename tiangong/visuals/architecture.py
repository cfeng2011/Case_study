"""亭台楼阁的矢量画法 (PIL). 所有尺寸以绘制画布像素为单位 (通常是 2 倍超采样画布).

逆光下的配色: 屋顶深青灰, 檐角与屋脊被金色的光勾边, 柱子是收敛的朱红, 汉白玉台基在阴影中偏冷.
"""
from __future__ import annotations

import numpy as np
from PIL import ImageDraw

ROOF = (56, 72, 77, 255)
ROOF_DARK = (40, 52, 56, 255)
ROOF_HI = (226, 190, 120, 255)
FASCIA = (30, 34, 37, 255)
COLUMN = (132, 54, 44, 255)
WALL = (62, 47, 43, 255)
LATTICE = (166, 132, 84, 255)
BASE = (186, 189, 184, 255)
BASE_SHADE = (140, 145, 143, 255)
GLOW = (255, 210, 138, 255)
PINE = (34, 52, 46, 255)
PINE_HI = (70, 92, 74, 255)


def qbez(p0, p1, p2, n=20):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2 = map(np.asarray, (p0, p1, p2))
    pts = (1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t ** 2 * p2
    return [tuple(p) for p in pts]


def roof(d: ImageDraw.ImageDraw, cx, y_eave, hw, h, kind="hip", upturn=None, fascia=None, s=1.0):
    """单层屋顶. kind: hip (庑殿/歇山感, 有正脊) | pyramid (攒尖, 带宝顶)."""
    u = upturn if upturn is not None else 0.32 * h
    rw = 0.4 * hw if kind == "hip" else 0.0
    yr = y_eave - h
    TL = (cx - hw, y_eave - u)
    TR = (cx + hw, y_eave - u)
    left_slope = qbez((cx - rw, yr), (cx - rw - 0.45 * (hw - rw), y_eave - 0.2 * h), TL)[::-1]
    right_slope = qbez((cx + rw, yr), (cx + rw + 0.45 * (hw - rw), y_eave - 0.2 * h), TR)
    eave = qbez(TR, (cx + 0.9 * hw, y_eave), (cx + 0.66 * hw, y_eave), 10) + \
        qbez((cx - 0.66 * hw, y_eave), (cx - 0.9 * hw, y_eave), TL, 10)
    poly = left_slope + right_slope + eave
    d.polygon(poly, fill=ROOF)
    # 屋面阴影 (下半部分更暗)
    shade = qbez((cx - 0.7 * hw, y_eave - 0.42 * h), (cx, y_eave - 0.36 * h), (cx + 0.7 * hw, y_eave - 0.42 * h), 12)
    d.polygon(shade + [(cx + 0.66 * hw, y_eave), (cx - 0.66 * hw, y_eave)], fill=ROOF_DARK)
    # 瓦垄
    nl = max(3, int(hw / (5 * s)))
    for i in range(1, nl):
        x = cx - hw * 0.85 + 1.7 * hw * 0.85 * i / nl
        d.line([(cx + (x - cx) * 0.35, yr + 0.15 * h), (x, y_eave - 0.04 * h)], fill=ROOF_DARK, width=max(1, int(s)))
    # 檐口
    ft = fascia if fascia is not None else max(2 * s, 0.12 * h)
    lower = [(x, y + ft) for x, y in eave]
    d.polygon(eave + lower[::-1], fill=FASCIA)
    # 金色勾边: 屋脊 + 两条垂脊 + 檐线
    lw = max(1, int(1.2 * s))
    d.line(left_slope + [(cx + rw, yr)] + right_slope, fill=ROOF_HI, width=lw)
    d.line(eave, fill=(200, 168, 110, 255), width=max(1, int(0.8 * s)))
    if kind == "hip":
        for sx in (-1, 1):  # 正脊两端的鸱吻
            x = cx + sx * rw
            d.polygon([(x, yr), (x + sx * 0.06 * hw, yr - 0.22 * h), (x - sx * 0.05 * hw, yr - 0.08 * h)], fill=ROOF_HI)
    else:  # 宝顶
        r = max(1.5 * s, 0.07 * hw)
        d.ellipse([cx - r, yr - 2.2 * r, cx + r, yr - 0.2 * r], fill=ROOF_HI)
        d.line([(cx, yr - 2 * r), (cx, yr - 4.2 * r)], fill=ROOF_HI, width=max(1, int(s)))


def body(d, cx, y_base, hw, h, ncols=4, glow=0, s=1.0, rng=None):
    """柱子 + 墙 + 窗棂. glow: 亮灯窗户的数量."""
    rng = rng or np.random.default_rng(0)
    d.rectangle([cx - hw, y_base - h, cx + hw, y_base], fill=WALL)
    cw = max(1.6 * s, hw * 0.07)
    xs = np.linspace(cx - hw + cw, cx + hw - cw, ncols)
    lit = set(rng.choice(np.arange(ncols - 1), size=min(glow, ncols - 1), replace=False)) if glow else set()
    for i in range(ncols - 1):
        x0, x1 = xs[i] + cw, xs[i + 1] - cw
        y0, y1 = y_base - h * 0.82, y_base - h * 0.12
        if i in lit:
            d.rectangle([x0, y0, x1, y1], fill=GLOW)
        nl = max(2, int((x1 - x0) / (3.5 * s)))
        for k in range(1, nl):
            xx = x0 + (x1 - x0) * k / nl
            d.line([(xx, y0), (xx, y1)], fill=LATTICE if i not in lit else (200, 140, 80, 255), width=1)
        d.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], fill=LATTICE, width=1)
    for x in xs:
        d.rectangle([x - cw, y_base - h, x + cw, y_base], fill=COLUMN)
    d.rectangle([cx - hw, y_base - h, cx + hw, y_base - h + max(2 * s, 0.1 * h)], fill=(96, 44, 38, 255))  # 额枋


def platform(d, cx, y_top, hw, h, rail=True, s=1.0):
    d.rectangle([cx - hw, y_top, cx + hw, y_top + h], fill=BASE)
    d.rectangle([cx - hw, y_top + h * 0.55, cx + hw, y_top + h], fill=BASE_SHADE)
    if rail:
        rh = max(2.5 * s, h * 0.45)
        d.line([(cx - hw, y_top - rh), (cx + hw, y_top - rh)], fill=BASE, width=max(1, int(s)))
        n = max(3, int(2 * hw / (6 * s)))
        for i in range(n + 1):
            x = cx - hw + 2 * hw * i / n
            d.line([(x, y_top - rh), (x, y_top)], fill=BASE, width=max(1, int(s)))


def hall(d, cx, y_base, hw, s=1.0, rng=None, glow=1):
    """重檐大殿."""
    ph = 0.16 * hw
    platform(d, cx, y_base - ph, hw * 1.12, ph, s=s)
    bh = 0.42 * hw
    body(d, cx, y_base - ph, hw * 0.86, bh, ncols=6, glow=glow, s=s, rng=rng)
    y1 = y_base - ph - bh
    roof(d, cx, y1 + 0.02 * hw, hw * 1.25, 0.22 * hw, kind="hip", s=s)
    body(d, cx, y1 - 0.12 * hw, hw * 0.62, 0.14 * hw, ncols=5, s=s, rng=rng)
    roof(d, cx, y1 - 0.24 * hw, hw * 0.98, 0.36 * hw, kind="hip", s=s)


def pagoda(d, cx, y_base, hw, tiers=5, s=1.0, rng=None, glow=2):
    """多层楼阁 (自下而上逐层收分)."""
    ph = 0.22 * hw
    platform(d, cx, y_base - ph, hw * 1.25, ph, s=s)
    y = y_base - ph
    rng = rng or np.random.default_rng(1)
    for i in range(tiers):
        k = 1.0 - 0.12 * i
        bw = hw * 0.8 * k
        bh = hw * (0.62 if i == 0 else 0.5) * k
        body(d, cx, y, bw, bh, ncols=4, glow=1 if (glow and rng.random() < 0.5) else 0, s=s, rng=rng)
        y -= bh
        top = i == tiers - 1
        rh = hw * (0.55 if top else 0.24) * k
        roof(d, cx, y + 0.03 * hw, bw * (1.55 if not top else 1.5), rh, kind="pyramid" if top else "hip", s=s)
        y -= rh * (0.55 if not top else 1.0)
        if not top:
            platform(d, cx, y - 0.02 * hw, bw * 0.92, 0.05 * hw, rail=True, s=s)


def pavilion(d, cx, y_base, hw, s=1.0):
    """六角亭 (正面看到四根柱子), 攒尖顶."""
    ph = 0.14 * hw
    platform(d, cx, y_base - ph, hw * 1.05, ph, rail=False, s=s)
    ch = 0.95 * hw
    cw = max(1.4 * s, 0.06 * hw)
    yb = y_base - ph
    d.line([(cx - hw * 0.8, yb - ch * 0.3), (cx + hw * 0.8, yb - ch * 0.3)], fill=COLUMN, width=max(1, int(1.2 * s)))
    for x in np.linspace(cx - hw * 0.8, cx + hw * 0.8, 4):
        d.rectangle([x - cw, yb - ch, x + cw, yb], fill=COLUMN)
    d.rectangle([cx - hw * 0.85, yb - ch, cx + hw * 0.85, yb - ch + 0.1 * hw], fill=(96, 44, 38, 255))
    roof(d, cx, yb - ch + 0.04 * hw, hw * 1.45, 0.95 * hw, kind="pyramid", upturn=0.3 * hw, s=s)


def gate_tower(d, cx, y_base, hw, s=1.0, rng=None):
    """阙楼: 高台 + 单檐楼."""
    th = 0.7 * hw
    d.polygon([(cx - hw * 1.05, y_base), (cx + hw * 1.05, y_base), (cx + hw * 0.9, y_base - th), (cx - hw * 0.9, y_base - th)], fill=BASE_SHADE)
    d.rectangle([cx - hw * 0.25, y_base - th * 0.55, cx + hw * 0.25, y_base], fill=(70, 60, 58, 255))
    body(d, cx, y_base - th, hw * 0.7, 0.42 * hw, ncols=4, glow=1, s=s, rng=rng)
    roof(d, cx, y_base - th - 0.42 * hw + 0.02 * hw, hw * 1.1, 0.42 * hw, kind="hip", s=s)


def bridge(d, p0, p1, arch=0.12, s=1.0):
    """廊桥: 上拱的桥面 + 柱 + 一条长屋檐."""
    (x0, y0), (x1, y1) = p0, p1
    L = np.hypot(x1 - x0, y1 - y0)
    t = np.linspace(0, 1, 40)
    xs = x0 + (x1 - x0) * t
    ys = y0 + (y1 - y0) * t - arch * L * 4 * t * (1 - t)
    deck = list(zip(xs, ys))
    th = max(3 * s, 0.018 * L)
    d.polygon(deck + [(x, y + th) for x, y in deck][::-1], fill=BASE_SHADE)
    gh = max(9 * s, 0.07 * L)
    for k in range(0, 40, 3):
        d.line([(xs[k], ys[k]), (xs[k], ys[k] - gh)], fill=COLUMN, width=max(1, int(1.2 * s)))
    d.line([(x, y - gh * 0.35) for x, y in deck], fill=BASE, width=max(1, int(s)))
    rt = max(3 * s, 0.03 * L)
    top = [(x, y - gh) for x, y in deck]
    d.polygon([(x - 0.5 * rt, y - rt) for x, y in top] + [(x + 0.5 * rt, y + 0.5 * rt) for x, y in top][::-1], fill=ROOF)
    d.line([(x, y - rt) for x, y in top], fill=ROOF_HI, width=max(1, int(s)))
    # 桥下拱券
    for frac in (0.25, 0.5, 0.75):
        k = int(frac * 39)
        d.arc([xs[k] - 0.09 * L, ys[k] + th - 0.02 * L, xs[k] + 0.09 * L, ys[k] + th + 0.16 * L], 180, 360,
              fill=(120, 124, 122, 255), width=max(1, int(s)))


def pine(d, x, y, size, rng, lean=0.0):
    """崖边松树: 斜伸的树干 + 几簇扁平的松针."""
    n = 3 + int(rng.integers(0, 3))
    tx, ty = x, y
    pts = [(tx, ty)]
    for i in range(n):
        tx += (lean + rng.uniform(-0.3, 0.3)) * size * 0.35
        ty -= size * rng.uniform(0.25, 0.4)
        pts.append((tx, ty))
    d.line(pts, fill=(48, 40, 36, 255), width=max(1, int(size * 0.07)))
    for (px, py) in pts[1:]:
        for _ in range(2):
            w = size * rng.uniform(0.35, 0.6)
            h = w * rng.uniform(0.28, 0.4)
            ox = rng.uniform(-0.2, 0.2) * size
            d.ellipse([px + ox - w, py - h, px + ox + w, py + h * 0.6], fill=PINE)
            d.ellipse([px + ox - w * 0.7, py - h * 1.05, px + ox + w * 0.6, py - h * 0.2], fill=PINE_HI)
