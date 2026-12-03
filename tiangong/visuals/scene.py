"""天宫场景: 一次性生成所有静态图层与动画元素的参数.

构图 (1920x1080, 镜头居中时的世界坐标):
  天空  —— 冷蓝到暖米的渐变, 太阳在主峰宫阙后上方 (逆光)
  远山  —— 两层淡青灰剪影, 隐约有远处的楼阁
  远云带 —— 缓慢向左漂移
  中景  —— 三组石柱峰: 左峰亭、主峰宫阙 (楼阁 + 重檐大殿 + 阙楼)、右峰塔楼, 廊桥相连; 三道瀑布
  浮空仙岛 —— 小亭 + 一线细瀑化作云烟, 轻轻上下浮动
  近云海 / 云絮 —— 大团云海, 滚动漂移
  云雾  —— 三层随时间翻卷的雾 (低分辨率域扭曲噪声)
  仙鹤、光点、前景松枝、光束与暗角
"""
from __future__ import annotations

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter, map_coordinates, minimum_filter, zoom

from . import architecture as A
from .common import (H, LOOP_SECONDS, MARGIN_X as MX, MARGIN_Y as MY, W, crop_layer, fft_noise, mix, noise1d, rgb,
                     smoothstep, to_premul)

S = 2  # 静态图层的超采样倍数
LW, LH = W + 2 * MX, H + 2 * MY  # 图层画布 (世界坐标 [-MX, W+MX) x [-MY, H+MY))

SUN = np.array([1018.0, 250.0])
SKY_TOP = rgb("#8ea6bb")
SKY_MID = rgb("#d4d6d2")
HAZE = rgb("#f6e8d0")
SUN_COL = rgb("#fff3d6")
LIGHT_WARM = np.array([1.0, 0.84, 0.6], np.float32)


class Canvas2x:
    """在 2 倍画布上用世界坐标绘图."""

    def __init__(self):
        self.img = Image.new("RGBA", (LW * S, LH * S), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img)

    @staticmethod
    def px(x, y):
        return (x + MX) * S, (y + MY) * S

    def array(self):
        small = self.img.resize((LW, LH), Image.LANCZOS)
        return np.asarray(small, dtype=np.float32) / 255.0


def _grid(scale=1):
    ys = (np.arange(LH * scale, dtype=np.float32) / scale - MY)[:, None]
    xs = (np.arange(LW * scale, dtype=np.float32) / scale - MX)[None, :]
    return xs, ys


# ---------------------------------------------------------------------------
# 天空
# ---------------------------------------------------------------------------
def build_sky():
    ys = np.arange(H, dtype=np.float32)[:, None] / H
    xs = np.arange(W, dtype=np.float32)[None, :]
    t1 = smoothstep(0.0, 0.42, ys)
    t2 = smoothstep(0.32, 0.66, ys)
    sky = mix(SKY_TOP, SKY_MID, t1[..., None]) * (1 - t2[..., None]) + HAZE * t2[..., None]
    sky = np.broadcast_to(sky, (H, W, 3)).copy()
    r = np.sqrt((xs - SUN[0]) ** 2 + (ys * H - SUN[1]) ** 2)
    glow = 0.55 * np.exp(-r / 170.0) + 0.35 * np.exp(-r / 520.0)
    sky = sky * (1 - 0.6 * glow[..., None]) + SUN_COL * (0.6 * glow[..., None]) + 0.12 * glow[..., None] * LIGHT_WARM
    # 太阳本体 (柔边)
    disc = smoothstep(46, 30, r)
    sky = sky * (1 - disc[..., None]) + np.array([1.0, 0.98, 0.92]) * disc[..., None]
    # 极淡的高空云丝
    rng = np.random.default_rng(5)
    n = fft_noise(H, W, beta=2.6, rng=rng, stretch_y=3.0, fmax=0.12)
    wisp = smoothstep(0.6, 1.8, n) * (1 - smoothstep(0.2, 0.5, ys)) * 0.22
    sky = sky * (1 - wisp[..., None]) + np.array([0.97, 0.96, 0.93]) * wisp[..., None]
    return sky.astype(np.float32), glow.astype(np.float32)


# ---------------------------------------------------------------------------
# 石柱峰剪影
# ---------------------------------------------------------------------------
def pillars_mask(pillars, rng, edge=0.07, crown=0.35):
    """pillars: [(cx, top, hw, q, spread)]. 返回 2 倍分辨率的 0/1 掩码与每个像素的峰顶高度."""
    xs, ys = _grid(S)
    mask = np.zeros((LH * S, LW * S), np.float32)
    nz = fft_noise(LH * S, LW * S, beta=2.2, rng=rng, fmax=0.08)
    nz2 = fft_noise(LH * S, LW * S, beta=1.8, rng=rng, fmax=0.25, stretch_y=0.4)
    for (cx, top, hw, q, spread) in pillars:
        x0 = int(max(0, (cx - hw * 2.6 + MX) * S))
        x1 = int(min(LW * S, (cx + hw * 2.6 + MX) * S))
        y0 = int(max(0, (top - 0.4 * hw + MY) * S))
        sub_x = xs[:, x0:x1]
        sub_y = ys[y0:, :]
        dy = np.maximum(sub_y - top, 0)
        wy = hw * (1 + spread * dy / 300.0)
        n = nz[y0:, x0:x1]
        d = np.abs(sub_x - cx) / wy + edge * n + 0.02 * nz2[y0:, x0:x1]
        ytop = top + crown * hw * np.clip(d, 0, 1.5) ** q + 6 * n
        inside = (d < 1.0) & (sub_y >= ytop)
        mask[y0:, x0:x1] = np.maximum(mask[y0:, x0:x1], inside)
    return mask


def downsample(mask2):
    m = mask2.reshape(LH, S, LW, S).mean(axis=(1, 3))
    return gaussian_filter(m, 0.45)


def rim_light(alpha, strength=1.0, dist=3.0, falloff=650.0):
    """逆光勾边: 朝向太阳的边缘发亮."""
    xs, ys = _grid(1)
    dx = SUN[0] - xs
    dy = SUN[1] - ys
    r = np.sqrt(dx * dx + dy * dy) + 1e-3
    yy = (ys + MY) + dist * dy / r
    xx = (xs + MX) + dist * dx / r
    shifted = map_coordinates(alpha, [np.broadcast_to(yy, alpha.shape), np.broadcast_to(xx, alpha.shape)],
                              order=1, mode="nearest")
    rim = np.clip(alpha - shifted, 0, 1)
    rim = gaussian_filter(rim, 0.8)
    return rim * strength * (0.25 + np.exp(-r / falloff))


def build_far_layer(rng, kind):
    xs, ys = _grid(1)
    if kind == 1:  # 最远: 连绵的山脊
        prof = noise1d(LW, beta=2.6, rng=rng, fmax=0.05)
        ridge = 545 + 22 * prof
        for cx, h, w in ((140, 70, 160), (520, 55, 180), (760, 40, 120), (1480, 75, 170), (1820, 60, 150), (1300, 30, 110)):
            ridge -= h * np.exp(-((np.arange(LW) - MX - cx) / w) ** 2)
        a = smoothstep(-1.0, 1.0, ys - ridge[None, :])
        base = mix(HAZE, rgb("#9fb0b8"), 0.55)
        fade = smoothstep(ridge[None, :], ridge[None, :] + 170, ys)
        col = mix(base, HAZE, 0.55 * fade[..., None])
        tex = fft_noise(LH, LW, beta=2.0, rng=rng, stretch_y=4.0, fmax=0.2)
        col = col * (1 + 0.025 * tex[..., None])
        a = a * (1 - 0.35 * fade)
        return to_premul(col.astype(np.float32), a.astype(np.float32))
    # 第二层: 较清晰的石柱群, 有远处的小楼阁
    pillars = [(60, 505, 60, 3, 0.6), (150, 470, 55, 4, 0.5), (240, 530, 50, 3, 0.6),
               (610, 495, 48, 4, 0.5), (690, 525, 42, 3, 0.6), (835, 560, 40, 3, 0.6),
               (1390, 505, 50, 4, 0.5), (1465, 470, 46, 4, 0.5), (1540, 530, 45, 3, 0.6),
               (1850, 480, 58, 4, 0.5), (1930, 520, 50, 3, 0.6)]
    m = downsample(pillars_mask(pillars, rng, edge=0.06))
    cv = Canvas2x()
    col_fill = (140, 156, 162, 255)
    for (x, y, hw) in ((150, 471, 11), (1465, 471, 10), (1850, 481, 12)):
        px, py = cv.px(x, y)
        # 远处楼阁: 只要剪影
        cv.d.rectangle([px - hw * S * 0.6, py - hw * S * 0.8, px + hw * S * 0.6, py], fill=col_fill)
        A.roof(cv.d, px, py - hw * S * 0.75, hw * S * 1.1, hw * S * 0.55, kind="pyramid", s=1)
    arch = cv.array()
    arch_a = arch[..., 3] * 0.9
    a = np.maximum(m, arch_a)
    base = mix(HAZE, rgb("#7f949c"), 0.62)
    fade = smoothstep(470, 700, ys)
    col = mix(base, HAZE, 0.5 * fade[..., None])
    tex = fft_noise(LH, LW, beta=2.0, rng=rng, stretch_y=5.0, fmax=0.25)
    col = col * (1 + 0.04 * tex[..., None])
    rim = rim_light(a, 0.35, dist=2.0)
    col = col + rim[..., None] * LIGHT_WARM * 0.6
    a = a * (1 - smoothstep(560, 660, ys))
    return to_premul(np.clip(col, 0, 1.2).astype(np.float32), a.astype(np.float32))


# ---------------------------------------------------------------------------
# 中景: 石柱峰 + 宫阙
# ---------------------------------------------------------------------------
MID_PILLARS = [  # (cx, top, hw, q, spread, z)  z: 0 最近 -> 1 最远
    # 远处的石笋 (更淡)
    (600, 640, 22, 3, 0.5, 0.75), (760, 598, 26, 3, 0.45, 0.7), (815, 638, 20, 3, 0.5, 0.72),
    (1440, 588, 24, 3, 0.45, 0.7), (1492, 628, 20, 3, 0.5, 0.72), (1880, 560, 40, 3, 0.4, 0.6),
    (180, 556, 48, 3, 0.4, 0.55),
    # 左峰群
    (268, 505, 44, 3, 0.38, 0.38), (458, 488, 40, 3, 0.38, 0.36), (360, 430, 62, 5, 0.3, 0.18),
    (300, 592, 42, 3, 0.42, 0.04), (522, 602, 36, 3, 0.45, 0.06),
    # 主峰群 (宫阙)
    (1292, 442, 52, 3, 0.34, 0.32), (962, 454, 40, 3, 0.34, 0.3), (1110, 380, 136, 7, 0.26, 0.15),
    (1036, 542, 46, 3, 0.4, 0.03), (1192, 566, 52, 3, 0.4, 0.02), (898, 610, 36, 3, 0.45, 0.05),
    # 右峰群
    (1580, 535, 42, 3, 0.38, 0.36), (1772, 510, 48, 3, 0.38, 0.34), (1672, 462, 60, 5, 0.3, 0.18),
    (1720, 612, 40, 3, 0.42, 0.04), (1860, 602, 48, 3, 0.42, 0.05),
]
WATERFALLS = [  # (顶部 x, 顶部 y, 底部 y, 顶宽, 底宽, 弧度, 透明度)
    (1100, 404, 905, 15, 52, 9, 1.0),
    (410, 452, 890, 9, 32, 6, 0.92),
    (1630, 486, 890, 9, 30, -6, 0.9),
]


def _pillar_alpha(p, nz, nz2):
    """单根石柱 (2 倍采样后降到 1 倍), 返回 bbox 内的 alpha 与局部坐标."""
    cx, top, hw, q, spread, z = p
    x0 = int(max(0, cx - hw * 2.2 + MX))
    x1 = int(min(LW, cx + hw * 2.2 + MX))
    y0 = int(max(0, top - 0.5 * hw + MY))
    y1 = LH
    ys2 = (np.arange(y0 * S, y1 * S, dtype=np.float32) / S - MY)[:, None]
    xs2 = (np.arange(x0 * S, x1 * S, dtype=np.float32) / S - MX)[None, :]
    dy = np.maximum(ys2 - top, 0)
    wy = hw * (1 + spread * dy / 300.0) * (1 + 0.06 * nz2[y0 * S:y1 * S, x0 * S:x1 * S])
    n = nz[y0 * S:y1 * S, x0 * S:x1 * S]
    d = np.abs(xs2 - cx) / wy + 0.05 * n
    ytop = top + 0.38 * hw * np.clip(d, 0, 1.5) ** q + 4 * n
    inside = ((d < 1.0) & (ys2 >= ytop)).astype(np.float32)
    h, w = (y1 - y0), (x1 - x0)
    a = inside.reshape(h, S, w, S).mean(axis=(1, 3))
    ys1 = (np.arange(y0, y1, dtype=np.float32) - MY)[:, None]
    xs1 = (np.arange(x0, x1, dtype=np.float32) - MX)[None, :]
    wy1 = hw * (1 + spread * np.maximum(ys1 - top, 0) / 300.0)
    sx = np.clip((xs1 - cx) / wy1, -1, 1)
    return a, sx, ys1 - top, (y0, y1, x0, x1)


def build_mid_layer(rng):
    nz = fft_noise(LH * S, LW * S, beta=2.6, rng=rng, fmax=0.05)
    nz2 = fft_noise(LH * S, LW * S, beta=2.0, rng=rng, fmax=0.05, stretch_x=0.3)
    col = np.zeros((LH, LW, 3), np.float32)
    alpha = np.zeros((LH, LW), np.float32)
    fiss = fft_noise(LH, LW, beta=1.6, rng=rng, stretch_y=9.0, fmax=0.45)   # 竖向裂隙
    strata = fft_noise(LH, LW, beta=2.0, rng=rng, stretch_x=7.0, fmax=0.25)  # 横向岩层
    blot = fft_noise(LH, LW, beta=2.6, rng=rng, fmax=0.06)                   # 大块明暗
    vegn = fft_noise(LH, LW, beta=1.8, rng=rng, fmax=0.35)
    rock_top = rgb("#33464a")
    rock_low = mix(HAZE, rgb("#7d9090"), 0.5)
    veg_col = rgb("#2b4636")
    veg_hi = rgb("#55755a")
    for p in sorted(MID_PILLARS, key=lambda q: -q[5]):
        cx, top, hw, q, spread, z = p
        a, sx, depth, (y0, y1, x0, x1) = _pillar_alpha(p, nz, nz2)
        if a.max() <= 0:
            continue
        yy = (np.arange(y0, y1, dtype=np.float32) - MY)[:, None]
        t = smoothstep(top, top + 520, yy) ** 0.8
        c = mix(rock_top, rock_low, t[..., None])
        # 圆柱体侧光: 朝向太阳的一侧亮, 背面暗
        toward = np.sign(SUN[0] - cx) if abs(SUN[0] - cx) > 30 else 0.0
        facet = 0.9 + 0.14 * np.tanh(2.2 * sx * toward) - 0.1 * sx ** 4
        sl = (slice(y0, y1), slice(x0, x1))
        tex = 1 + 0.07 * fiss[sl] - 0.06 * np.clip(strata[sl], 0, None) + 0.06 * blot[sl]
        tex -= 0.18 * smoothstep(1.2, 2.2, fiss[sl]) * smoothstep(0.6, 1.0, np.abs(sx))  # 侧壁深缝
        c = c * (facet * tex)[..., None]
        # 植被: 峰顶一圈 + 几道岩檐
        veg = smoothstep(-0.3, 0.8, vegn[sl]) * np.exp(-np.maximum(depth, 0) / 16.0)
        rs = np.random.default_rng(int(cx * 7 + top))
        for _ in range(int(rs.integers(1, 4))):
            ly = rs.uniform(40, 260)
            veg += 0.8 * np.exp(-((depth - ly) / 4.0) ** 2) * smoothstep(0.1, 1.0, vegn[sl] + rs.uniform(-0.3, 0.3)) \
                * (np.abs(sx) < rs.uniform(0.5, 0.95))
        veg = np.clip(veg, 0, 1) * (1 - smoothstep(top + 200, top + 420, yy))
        vc = mix(veg_col, veg_hi, np.clip(0.5 + 0.5 * sx * toward, 0, 1)[..., None] * 0.6)
        c = mix(c, vc, (veg * 0.85)[..., None])
        # 深度: 越远越融入雾色
        c = mix(c, HAZE, 0.08 + 0.55 * z ** 1.2)
        # 遮挡描边: 前面的石柱压在后面的石柱上时, 轮廓处加一道暗边
        er = minimum_filter(a, size=3)
        edge = gaussian_filter(np.clip(a - er, 0, 1), 0.7) * smoothstep(0.3, 0.8, alpha[sl])
        c = c * (1 - 0.22 * edge[..., None])
        col[sl] = col[sl] * (1 - a[..., None]) + c * a[..., None]
        alpha[sl] = alpha[sl] + a * (1 - alpha[sl])
    m_alpha = alpha
    xs, ys = _grid(1)

    # 宫阙与亭台
    cv = Canvas2x()
    d = cv.d
    r2 = np.random.default_rng(42)

    def P(x, y):
        return cv.px(x, y)

    x, y = P(962, 458)
    A.gate_tower(d, x, y, 22 * S, s=S, rng=r2)
    x, y = P(1036, 388)
    A.pagoda(d, x, y, 33 * S, tiers=5, s=S, rng=r2)
    x, y = P(1160, 390)
    A.hall(d, x, y, 60 * S, s=S, rng=r2, glow=2)
    x, y = P(1238, 396)
    A.pavilion(d, x, y, 15 * S, s=S)
    x0_, y0_ = P(990, 391)
    x1_, _ = P(1250, 391)
    d.line([(x0_, y0_), (x1_, y0_)], fill=A.BASE, width=S)
    x, y = P(360, 437)
    A.pavilion(d, x, y, 24 * S, s=S)
    x, y = P(1672, 469)
    A.pagoda(d, x, y, 25 * S, tiers=3, s=S, rng=r2, glow=1)
    A.bridge(d, P(1305, 452), P(1612, 478), arch=0.085, s=S)
    for (px_, py_, sz, lean) in ((312, 446, 18, -0.6), (412, 444, 15, 0.7), (928, 466, 13, -0.5), (1318, 450, 14, 0.6),
                                 (1622, 482, 14, -0.6), (1722, 480, 16, 0.7), (466, 500, 12, 0.5), (1210, 578, 12, 0.6),
                                 (1012, 552, 12, -0.6), (240, 512, 13, -0.5), (1790, 516, 13, 0.6), (1066, 556, 10, 0.4),
                                 (282, 600, 12, -0.5), (1736, 618, 12, 0.5), (548, 608, 11, 0.6)):
        x, y = P(px_, py_)
        A.pine(d, x, y, sz * S, r2, lean=lean)
    arch = cv.array()
    aa = arch[..., 3]
    arch_rgb = np.where(aa[..., None] > 1e-4, arch[..., :3] / np.maximum(aa[..., None], 1e-4), 0)
    arch_rgb = mix(arch_rgb, HAZE, 0.1)
    col = col * (1 - aa[..., None]) + arch_rgb * aa[..., None]
    alpha = np.maximum(m_alpha, aa)

    rim = rim_light(alpha, 1.0, dist=3.0, falloff=600.0)
    col = col + rim[..., None] * LIGHT_WARM * 0.85
    fog = smoothstep(600, 920, ys)
    col = mix(col, HAZE, 0.4 * fog[..., None])
    alpha = alpha * (1 - 0.25 * smoothstep(800, 1000, ys))
    return to_premul(np.clip(col, 0, 1.3).astype(np.float32), alpha.astype(np.float32)), alpha


def build_island(rng):
    """浮空仙岛: 平顶 + 倒锥形岩底 + 小亭 + 松."""
    cv = Canvas2x()
    d = cv.d
    cx, top = 655, 286
    pts_top = []
    for k in range(25):
        x = cx - 105 + 210 * k / 24
        pts_top.append(cv.px(x, top + 4 * np.sin(k * 1.3) + 3 * rng.standard_normal()))
    pts_bot = []
    prof = noise1d(64, beta=1.6, rng=rng)
    for k in range(25):
        u = k / 24
        x = cx + 105 - 210 * u
        depth = 95 * (1 - abs(2 * u - 1) ** 1.6) + 10 + 9 * prof[k]
        pts_bot.append(cv.px(x + 4 * np.sin(k * 2.1), top + depth))
    d.polygon(pts_top + pts_bot, fill=(66, 80, 80, 255))
    # 悬垂的根与石尖
    for k in range(4):
        u = 0.3 + 0.4 * rng.random()
        x = cx - 105 + 210 * u
        dep = 95 * (1 - abs(2 * u - 1) ** 1.6) + 8
        x0, y0 = cv.px(x, top + dep)
        x1, y1 = cv.px(x + rng.uniform(-6, 6), top + dep + rng.uniform(14, 40))
        d.line([(x0, y0), (x1, y1)], fill=(52, 62, 60, 255), width=S)
    # 顶部草地
    d.polygon(pts_top + [cv.px(cx + 100, top + 8), cv.px(cx - 100, top + 8)], fill=(92, 116, 96, 255))
    x, y = cv.px(cx + 8, top + 3)
    A.pavilion(d, x, y, 14 * S, s=S)
    r2 = np.random.default_rng(9)
    for (px_, sz, lean) in ((cx - 70, 16, -0.6), (cx - 40, 12, 0.3), (cx + 62, 14, 0.7)):
        x, y = cv.px(px_, top + 4)
        A.pine(d, x, y, sz * S, r2, lean=lean)
    arr = cv.array()
    a = arr[..., 3]
    col = np.where(a[..., None] > 1e-4, arr[..., :3] / np.maximum(a[..., None], 1e-4), 0)
    xs, ys = _grid(1)
    tex = fft_noise(LH, LW, beta=2.0, rng=rng, stretch_y=4.0, fmax=0.3)
    col = col * (1 + 0.08 * tex[..., None])
    col = mix(col, HAZE, 0.12)
    rim = rim_light(a, 1.0, dist=2.5, falloff=600)
    col = col + rim[..., None] * LIGHT_WARM * 0.8
    return to_premul(np.clip(col, 0, 1.3).astype(np.float32), a.astype(np.float32))


# ---------------------------------------------------------------------------
# 云 (x 方向可平铺, 滚动)
# ---------------------------------------------------------------------------
def build_cloud_band(rng, h, w, top_frac, fmax, dens_bias, light_col, shadow_col, softness=0.5, alpha_max=1.0,
                     contrast=1.0, fade_bottom=False):
    big = fft_noise(h, w, beta=3.6, rng=rng, fmax=fmax)
    det = fft_noise(h, w, beta=3.0, rng=rng, fmax=fmax * 2.2)
    n = 0.85 * big + 0.2 * det
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    ridge = noise1d(w, beta=3.0, rng=rng, fmax=0.004)[None, :]  # 云顶起伏
    prof = (yy - top_frac - 0.07 * ridge) * 3.2 + dens_bias
    dens = smoothstep(-softness, softness, n * 0.9 + prof)
    dens *= smoothstep(0.0, 0.08, yy)
    if fade_bottom:
        dens *= 1 - smoothstep(0.62, 0.98, yy)
    # 把 n 当作高度场, 光从上方来: 朝上的"坡面"亮, 朝下的暗
    k = max(2, int(h * 0.03))
    hgt = gaussian_filter(n, 4.0, mode=("nearest", "wrap"))
    slope = hgt - np.roll(hgt, k, axis=0)
    lit = np.clip(0.55 + 0.9 * contrast * slope, 0, 1)
    edge_up = dens - np.roll(dens, k, axis=0)
    edge_up[:k] = 0
    lit = np.clip(lit + 1.2 * np.clip(edge_up, 0, 1), 0, 1)
    depth = gaussian_filter(dens, (h * 0.03, h * 0.03), mode=("nearest", "wrap"))
    shade = np.clip(0.7 * lit + 0.25 * (1 - depth) + 0.12 * (1 - yy), 0, 1)
    col = mix(shadow_col, light_col, shade[..., None] ** 1.1)
    a = (dens ** 0.85) * alpha_max
    return to_premul(col.astype(np.float32), a.astype(np.float32))


# ---------------------------------------------------------------------------
# 瀑布 (遮罩 + 可平铺的竖向流水纹理)
# ---------------------------------------------------------------------------
class Waterfall:
    def __init__(self, x, y0, y1, w0, w1, bend, opacity, rng, fade_bottom=False):
        self.x0 = int(x - w1 - abs(bend) - 8)
        self.y0 = int(y0 - 2)
        bw = int(2 * (w1 + abs(bend)) + 16)
        bh = int(y1 - y0 + 4)
        ys = np.arange(bh, dtype=np.float32)[:, None] + self.y0
        xs = np.arange(bw, dtype=np.float32)[None, :] + self.x0
        f = np.clip((ys - y0) / (y1 - y0), 0, 1)
        center = x + bend * np.sqrt(f)
        half = w0 / 2 + (w1 - w0) / 2 * f ** 0.8
        edge = 1 - smoothstep(half * 0.55, half, np.abs(xs - center))
        top = smoothstep(0, 0.03, f)
        bottom = 1 - smoothstep(0.7, 1.0, f) if fade_bottom else 1 - smoothstep(0.9, 1.0, f)
        self.mask = (edge * top * bottom * opacity).astype(np.float32)
        self.u = ((xs - center) / np.maximum(half, 1)).astype(np.float32)  # -1..1 横向坐标
        self.f = np.broadcast_to(f, self.mask.shape).astype(np.float32)
        self.tex_cols = (((xs - self.x0) * 1.0) % 128).astype(np.int64)
        self.shape = self.mask.shape


def water_texture(rng):
    t = 0.7 * fft_noise(512, 128, beta=2.0, rng=rng, stretch_y=7.0, fmax=0.35) + \
        0.3 * fft_noise(512, 128, beta=1.5, rng=rng, stretch_y=4.0, fmax=0.5)
    return ((t - t.min()) / (t.max() - t.min())).astype(np.float32)


# ---------------------------------------------------------------------------
# 前景松枝 (失焦)
# ---------------------------------------------------------------------------
def build_branch(rng):
    cv = Canvas2x()
    d = cv.d
    dark = (22, 30, 27, 255)
    pts = [(-70, 30), (40, 52), (140, 70), (230, 80), (300, 84), (350, 80)]
    pp = [cv.px(x, y) for x, y in pts]
    for i in range(len(pp) - 1):
        d.line([pp[i], pp[i + 1]], fill=(26, 26, 24, 255), width=max(2, int((22 - 4 * i) * S / 1.2)))
    for (a, b) in (((100, 63), (125, 22)), ((190, 76), (215, 120)), ((265, 83), (310, 50))):
        d.line([cv.px(*a), cv.px(*b)], fill=(26, 26, 24, 255), width=4 * S)

    def tuft(x, y, r):
        """松针簇: 从中心向外的一圈细线, 上下压扁."""
        for _ in range(70):
            ang = rng.uniform(0, 2 * np.pi)
            rr = r * rng.uniform(0.55, 1.0)
            ex, ey = x + np.cos(ang) * rr, y + np.sin(ang) * rr * 0.38
            d.line([cv.px(x, y), cv.px(ex, ey)], fill=dark, width=S)
        d.ellipse([*cv.px(x - r * 0.45, y - r * 0.14), *cv.px(x + r * 0.45, y + r * 0.14)], fill=dark)

    for (x, y, r) in ((125, 20, 46), (215, 122, 40), (310, 48, 44), (350, 80, 38), (40, 46, 50), (175, 72, 36), (-10, 26, 52)):
        tuft(x, y, r)
        tuft(x + rng.uniform(-20, 20), y + rng.uniform(-8, 8), r * 0.75)
    img = cv.img.filter(ImageFilter.GaussianBlur(2.6 * S))
    small = img.resize((LW, LH), Image.LANCZOS)
    arr = np.asarray(small, dtype=np.float32) / 255.0
    a = arr[..., 3] * 0.92
    col = np.where(arr[..., 3:4] > 1e-4, arr[..., :3] / np.maximum(arr[..., 3:4], 1e-4), 0)
    return to_premul(col.astype(np.float32), a.astype(np.float32))


# ---------------------------------------------------------------------------
# 场景
# ---------------------------------------------------------------------------
class Scene:
    def __init__(self, seed=11, verbose=True):
        rng = np.random.default_rng(seed)
        log = print if verbose else (lambda *a, **k: None)
        self.sky, self.sun_glow = build_sky()
        log("天空")
        self.layers = {}
        for name, kind in (("far1", 1), ("far2", 2)):
            lay, x0, y0 = crop_layer(build_far_layer(rng, kind))
            self.layers[name] = (lay, x0 - MX, y0 - MY)
        log("远山")
        mid, mid_alpha = build_mid_layer(rng)
        lay, x0, y0 = crop_layer(mid)
        self.layers["mid"] = (lay, x0 - MX, y0 - MY)
        self.mid_alpha_small = zoom(mid_alpha[MY:MY + H, MX:MX + W], 0.25, order=1).astype(np.float32)
        log("中景宫阙")
        lay, x0, y0 = crop_layer(build_island(rng))
        self.layers["island"] = (lay, x0 - MX, y0 - MY)
        log("浮空仙岛")
        lay, x0, y0 = crop_layer(build_branch(rng))
        self.layers["branch"] = (lay, x0 - MX, y0 - MY)
        log("前景松枝")

        cl_light = rgb("#fffaf0")
        cl_shadow = mix(rgb("#aeb9c4"), HAZE, 0.25)
        self.cloud_far = build_cloud_band(rng, 300, 3840, 0.42, 0.06, 0.0, cl_light, mix(cl_shadow, HAZE, 0.35), fade_bottom=True)
        self.cloud_far_y = 548.0
        self.cloud_wisp = build_cloud_band(rng, 300, 3840, 0.45, 0.09, -0.25, cl_light, cl_shadow, softness=0.7, alpha_max=0.75,
                                           fade_bottom=True)
        self.cloud_wisp_y = 690.0
        self.cloud_near = build_cloud_band(rng, 460, 5760, 0.22, 0.05, 0.38, rgb("#fffdf7"), rgb("#97a8ba"), contrast=1.9)
        self.cloud_near_y = 735.0
        log("云海")

        self.water_tex = water_texture(rng)
        self.waterfalls = [Waterfall(*wf, rng=rng) for wf in WATERFALLS]
        self.island_falls = [Waterfall(706, 300, 470, 4, 13, 3, 0.75, rng, fade_bottom=True)]
        log("瀑布")

        # 雾: 低分辨率噪声瓦片 (周期边界)
        self.mist_tiles = [fft_noise(256, 512, beta=2.9, rng=rng, fmax=0.14, stretch_x=3.0) for _ in range(3)]
        self.warp_tiles = [fft_noise(256, 256, beta=3.2, rng=rng, fmax=0.08) for _ in range(2)]
        # 光束
        self.ray_profile = noise1d(1440, beta=1.6, rng=rng, fmax=0.1)
        ys, xs = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32) * 4
        self.ray_theta = np.arctan2(ys - SUN[1], xs - SUN[0])
        self.ray_r = np.sqrt((xs - SUN[0]) ** 2 + (ys - SUN[1]) ** 2)
        # 光点
        n_p = 150
        self.particles = dict(
            x0=rng.uniform(0, W, n_p), y0=rng.uniform(80, H - 60, n_p),
            vx=rng.choice([-1, 1, 1, 2, -2], n_p) * W / LOOP_SECONDS,  # 每圈平移整数个画面宽 -> 无缝
            bob_amp=rng.uniform(4, 22, n_p), bob_k=rng.integers(3, 9, n_p), bob_ph=rng.uniform(0, 2 * np.pi, n_p),
            tw_k=rng.integers(10, 40, n_p), tw_ph=rng.uniform(0, 2 * np.pi, n_p),
            size=rng.choice([0, 1, 2], n_p, p=[0.55, 0.32, 0.13]), gain=rng.uniform(0.25, 0.8, n_p),
        )
        g = np.arange(-6, 7, dtype=np.float32)
        self.sprites = [np.exp(-(g[:, None] ** 2 + g[None, :] ** 2) / (2 * s * s)).astype(np.float32) for s in (0.9, 1.5, 2.3)]
        # 暗角 & 颗粒
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.47) / (H * 0.62)) ** 2)
        self.vignette = (1.0 - 0.2 * smoothstep(0.55, 1.25, r) - 0.05 * smoothstep(0.7, 1.0, yy / H)).astype(np.float32)
        self.grain = [(rng.standard_normal((H, W)) * 1.1).astype(np.float32) for _ in range(6)]
        # 仙鹤航线: (起始秒, 持续秒, 起点, 终点, 身长px, 竖向摆动幅度, 视差, 翼型种子, 亮度)
        self.cranes = [
            (5.0, 44.0, (-160, 395), (2080, 300), 46, 26, 0.6, 0.0, 1.0),
            (60.0, 52.0, (2080, 232), (-160, 268), 26, 14, 0.4, 0.37, 0.95),
            (61.5, 52.0, (2120, 262), (-120, 298), 24, 14, 0.4, 0.71, 0.95),
            (118.0, 24.0, (-260, 660), (2200, 140), 92, 30, 0.95, 0.15, 1.0),
            (150.0, 48.0, (-140, 205), (2080, 176), 20, 10, 0.35, 0.5, 0.92),
            (151.2, 48.0, (-180, 226), (2040, 196), 18, 10, 0.35, 0.83, 0.92),
            (152.0, 48.0, (-120, 240), (2100, 214), 19, 10, 0.35, 0.21, 0.92),
        ]
        log("动画参数")
