#!/usr/bin/env python3
"""千里云阙 —— 程序生成的青绿山水无限长卷。

镜头沿一幅永远画不完的手卷向右平移。长卷按"块"(chunk)由种子确定性生成，
每一层(远山/中山/近山)各自独立分块、各自缓存，帧边渲染边流式写入 ffmpeg，
内存恒定，可渲染任意时长。

用法见 README.md：
  python3 scroll.py --seconds 192 --out demo.mp4
  python3 scroll.py --minutes 60 --audio yunque.mp3 --out yunque_1h.mp4
  python3 scroll.py --preview 5,40,100,150 --out-dir previews
"""
import argparse
import math
import os
import subprocess
import sys
import time
import multiprocessing as mp

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 30
SPEED = 48.0          # 近景层平移速度 px/s（1080p）
CW = 1024             # chunk 宽度
SEED = 20261203
START_X = 6000.0      # 起始世界坐标
FONT = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'

# ---------------------------------------------------------------- 颜色
SILK = np.array([224, 209, 171], np.float32)
AZURITE = np.array([38, 92, 128], np.float32)      # 石青
AZURITE_L = np.array([84, 140, 160], np.float32)
MALACHITE = np.array([52, 128, 98], np.float32)    # 石绿
MALACHITE_L = np.array([118, 168, 128], np.float32)
OCHRE = np.array([170, 112, 62], np.float32)       # 赭石
INK = np.array([38, 42, 38], np.float32)
MIST = np.array([241, 236, 220], np.float32)


def rng_for(*keys):
    return np.random.default_rng([SEED & 0xffffffff] + [int(k) + 1_000_000 for k in keys])


def smoothstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0.0, 1.0)
    return t * t * (3 - 2 * t)


# ---------------------------------------------------------------- 纹理（fork 前生成，各进程共享）
def fft_noise(h, w, a, ax=1.0, ay=1.0, seed=0):
    r = np.random.default_rng(seed).standard_normal((h, w))
    F = np.fft.fft2(r)
    ky = np.fft.fftfreq(h)[:, None] * ay
    kx = np.fft.fftfreq(w)[None, :] * ax
    k = np.sqrt(kx * kx + ky * ky)
    k[0, 0] = 1.0
    filt = k ** (-a)
    filt[0, 0] = 0.0
    n = np.real(np.fft.ifft2(F * filt))
    n = (n - n.mean()) / n.std()
    return n.astype(np.float32)


TN = 1024
T_SMOOTH = fft_noise(TN, TN, 1.6, seed=1)                # 大尺度色块
T_MED = fft_noise(TN, TN, 1.1, seed=2)                   # 中尺度
T_STREAK = fft_noise(TN, TN, 1.0, ax=1.0, ay=7.0, seed=3)  # 竖向皴纹
T_FOLD = fft_noise(TN, TN, 1.4, ax=1.0, ay=5.0, seed=4)    # 山体褶皱
T_GRAIN = np.random.default_rng(5).random((TN, TN)).astype(np.float32)
T_WF = fft_noise(512, 64, 1.0, ax=1.0, ay=10.0, seed=6)  # 瀑布水纹
MIST_LR = 8
MIST_W = 2048
T_MIST1 = fft_noise(H // MIST_LR + 1, MIST_W, 1.5, ax=2.5, ay=1.0, seed=7)
T_MIST2 = fft_noise(H // MIST_LR + 1, MIST_W, 1.3, ax=3.5, ay=1.0, seed=8)


def make_silk():
    s = 512
    y, x = np.mgrid[0:s, 0:s].astype(np.float32)
    weave = 1 + 0.012 * np.sin(x * 2 * np.pi / 4.0) * np.sin(y * 2 * np.pi / 4.0)
    fib = (0.018 * fft_noise(s, s, 0.6, ax=1, ay=12, seed=11)
           + 0.018 * fft_noise(s, s, 0.6, ax=12, ay=1, seed=12))
    blot = 0.035 * fft_noise(s, s, 1.8, seed=13)
    return (weave + fib + blot).astype(np.float32)


T_SILK = make_silk()


def make_background():
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    x = np.linspace(-1, 1, W, dtype=np.float32)[None, :]
    top = SILK * 1.03
    bot = SILK * 0.98
    bg = top[None, None, :] * (1 - y[..., None]) + bot[None, None, :] * y[..., None]
    bg = np.broadcast_to(bg, (H, W, 3)).copy()
    vig = 1 - 0.10 * (x ** 2)[..., None] - 0.08 * ((y - 0.45) ** 2 * 3)[..., None]
    return bg, np.broadcast_to(vig, (H, W, 1)).astype(np.float32).copy()


BG, VIGNETTE = make_background()


def section(x):
    """长卷的"段落"节奏：缓慢变化，决定群峰疏密（无周期）。"""
    return np.clip(0.5 + 0.28 * np.sin(x / 2900.0 + 1.3) + 0.22 * np.sin(x / 1370.0 + 4.1)
                   + 0.12 * np.sin(x / 611.0), 0, 1)


# ---------------------------------------------------------------- 精灵：建筑、松、桥、鹤
SS = 3  # 超采样


def _bez(p0, p1, p2, n=12):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2 = map(np.array, (p0, p1, p2))
    pts = (1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t * t * p2
    return [tuple(p) for p in pts]


def _roof(d, cx, ye, half, rh, color, ink, lw, pyramid=False):
    L, R = cx - half, cx + half
    lift = half * 0.16
    rid = half * (0.02 if pyramid else 0.42)
    pts = _bez((L, ye - lift), (cx - half * 0.7, ye - rh * 0.25), (cx - rid, ye - rh))
    pts += _bez((cx + rid, ye - rh), (cx + half * 0.7, ye - rh * 0.25), (R, ye - lift))
    bottom = _bez((R, ye - lift), (R - half * 0.25, ye + half * 0.05), (cx, ye + half * 0.06))
    bottom += _bez((cx, ye + half * 0.06), (L + half * 0.25, ye + half * 0.05), (L, ye - lift))
    poly = pts + bottom
    d.polygon(poly, fill=color, outline=ink)
    d.line(pts, fill=ink, width=lw)
    # 瓦垄
    for i in range(1, 9):
        fx = L + (R - L) * i / 9
        d.line([(fx, ye - rh * 0.15), (fx * 0.8 + cx * 0.2, ye - rh * 0.8)],
               fill=tuple(int(c * 1.25) for c in color), width=max(1, lw // 2))
    if pyramid:
        d.line([(cx, ye - rh), (cx, ye - rh * 1.35)], fill=(150, 120, 50), width=lw)
        r = lw * 1.2
        d.ellipse([cx - r, ye - rh * 1.35 - r, cx + r, ye - rh * 1.35 + r], fill=(196, 160, 70))
    else:
        d.line([(cx - rid, ye - rh), (cx + rid, ye - rh)], fill=ink, width=lw * 2)
        for sx in (-1, 1):
            e = cx + sx * rid
            d.polygon([(e, ye - rh - lw), (e + sx * lw * 2.5, ye - rh - lw * 3.5),
                       (e, ye - rh + lw)], fill=ink)


def draw_building(kind, S, rng):
    """S: 建筑基座宽度(px)。返回 (RGBA Image, anchor_x, anchor_y)。"""
    s = S * SS
    Wd, Hd = int(s * 1.7) + 8, int(s * 2.6) + 8
    img = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    ink = (52, 48, 44, 255)
    lw = max(1, int(s * 0.012))
    cx, y = Wd / 2, Hd - 4
    stone = (226, 220, 202, 255)
    roofc = (54, 68, 76, 255)
    red = (176, 54, 40, 255)
    wall = (236, 226, 198, 255)
    teal = (64, 128, 118, 255)
    if kind == 'pavilion':
        tiers, cw, shrink = 1, s * 0.62, 1
    elif kind == 'tower':
        tiers, cw, shrink = int(rng.integers(3, 5)), s * 0.6, 0.82
    else:
        tiers, cw, shrink = int(rng.integers(1, 3)), s * 0.9, 0.72
    # 台基
    ph = s * (0.08 if kind == 'pavilion' else 0.13)
    d.rectangle([cx - cw * 0.62, y - ph, cx + cw * 0.62, y], fill=stone, outline=ink, width=lw)
    d.line([(cx - cw * 0.62, y - ph * 0.55), (cx + cw * 0.62, y - ph * 0.55)], fill=ink, width=max(1, lw // 2))
    # 栏杆
    for i in range(13):
        fx = cx - cw * 0.6 + cw * 1.2 * i / 12
        d.line([(fx, y - ph), (fx, y - ph - s * 0.035)], fill=ink, width=max(1, lw // 2))
    d.line([(cx - cw * 0.6, y - ph - s * 0.035), (cx + cw * 0.6, y - ph - s * 0.035)], fill=ink, width=lw)
    y -= ph
    for ti in range(tiers):
        bw = cw * 0.78
        bh = s * (0.20 if kind != 'tower' else 0.16) * (0.85 if ti else 1)
        if kind == 'pavilion':
            for sx in (-1, 1):
                d.rectangle([cx + sx * bw * 0.45 - lw * 1.5, y - bh, cx + sx * bw * 0.45 + lw * 1.5, y], fill=red)
            d.line([(cx - bw * 0.45, y - bh * 0.25), (cx + bw * 0.45, y - bh * 0.25)], fill=red, width=lw)
        else:
            d.rectangle([cx - bw / 2, y - bh, cx + bw / 2, y], fill=wall, outline=ink, width=max(1, lw // 2))
            n = 5 if bw > s * 0.4 else 3
            for i in range(n + 1):
                fx = cx - bw / 2 + bw * i / n
                d.rectangle([fx - lw * 1.4, y - bh, fx + lw * 1.4, y], fill=red)
                if i < n:  # 格扇
                    for j in range(1, 4):
                        gx = fx + bw / n * j / 4
                        d.line([(gx, y - bh * 0.85), (gx, y - bh * 0.1)], fill=(150, 110, 70, 255), width=1)
        # 斗拱彩带
        d.rectangle([cx - bw / 2 - lw, y - bh - s * 0.03, cx + bw / 2 + lw, y - bh], fill=teal, outline=ink)
        ye = y - bh - s * 0.02
        rh = s * (0.20 if kind != 'tower' else 0.15) * (shrink ** ti)
        _roof(d, cx, ye, cw * 0.66, rh, roofc, ink, lw, pyramid=(kind == 'pavilion' or
                                                              (kind == 'tower' and ti == tiers - 1)))
        y = ye - rh * 0.55
        cw *= shrink
        if ti < tiers - 1:  # 平座栏杆
            d.line([(cx - cw * 0.5, y - s * 0.02), (cx + cw * 0.5, y - s * 0.02)], fill=red, width=lw)
    img = img.resize((max(1, Wd // SS), max(1, Hd // SS)), Image.LANCZOS)
    bb = img.getbbox()
    img = img.crop((0, bb[1] - 1 if bb[1] > 0 else 0, img.width, img.height))
    return img, img.width / 2, img.height - 2


def draw_pine(S, rng):
    s = S * SS
    Wd, Hd = int(s * 1.4), int(s * 1.15)
    img = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    lean = rng.uniform(-0.35, 0.35)
    pts = []
    for i in range(8):
        t = i / 7
        pts.append((Wd / 2 + lean * s * t + s * 0.06 * math.sin(t * 5 + rng.uniform(0, 6)), Hd - t * s * 0.95))
    d.line(pts, fill=(82, 60, 42, 255), width=max(2, int(s * 0.07)))
    nclu = int(rng.integers(3, 6))
    for k in range(nclu):
        t = 0.45 + 0.55 * k / max(1, nclu - 1)
        px, py = pts[int(t * 7)]
        px += rng.uniform(-0.3, 0.3) * s
        rw, rh = s * rng.uniform(0.22, 0.34), s * rng.uniform(0.08, 0.12)
        d.line([pts[int(t * 7)], (px, py)], fill=(82, 60, 42, 255), width=max(1, int(s * 0.03)))
        d.ellipse([px - rw, py - rh, px + rw, py + rh], fill=(30, 66, 52, 255), outline=(20, 36, 30, 255),
                  width=max(1, int(s * 0.012)))
        d.ellipse([px - rw * 0.8, py - rh, px + rw * 0.7, py + rh * 0.1], fill=(58, 104, 78, 255))
        for j in range(9):
            fx = px - rw * 0.8 + rw * 1.6 * j / 8
            d.line([(fx, py - rh * 0.6), (fx + rw * 0.05, py + rh * 0.6)], fill=(22, 44, 36, 255), width=1)
    img = img.resize((max(1, Wd // SS), max(1, Hd // SS)), Image.LANCZOS)
    return img, img.width / 2, img.height - 1


def draw_bridge(length, S):
    s = S * SS
    L = int(length * SS)
    Hd = int(s * 0.9)
    img = Image.new('RGBA', (L + 4, Hd), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    ink = (52, 48, 44, 255)
    lw = max(1, int(s * 0.015))
    deck = Hd * 0.55
    # 拱
    arc = []
    for i in range(41):
        t = i / 40
        arc.append((2 + t * L, deck + Hd * 0.35 * math.sin(math.pi * t) ** 0.5 * 0 + Hd * 0.06))
    d.rectangle([2, deck, L + 2, deck + Hd * 0.08], fill=(205, 196, 176, 255), outline=ink, width=lw)
    below = [(2, deck + Hd * 0.08)] + [(2 + t * L, deck + Hd * 0.08 + Hd * 0.3 * math.sin(math.pi * t))
                                        for t in np.linspace(0, 1, 30)] + [(L + 2, deck + Hd * 0.08)]
    d.line(below, fill=ink, width=lw)
    # 廊柱、屋顶
    roof_y = deck - Hd * 0.38
    n = max(3, int(L / (s * 0.18)))
    for i in range(n + 1):
        fx = 2 + L * i / n
        d.line([(fx, deck), (fx, roof_y)], fill=(176, 54, 40, 255), width=lw * 2)
    d.line([(2, deck - Hd * 0.1), (L + 2, deck - Hd * 0.1)], fill=(176, 54, 40, 255), width=lw)
    d.polygon([(0, roof_y + Hd * 0.04), (L + 4, roof_y + Hd * 0.04), (L - s * 0.02, roof_y - Hd * 0.1),
               (s * 0.02 + 4, roof_y - Hd * 0.1)], fill=(54, 68, 76, 255), outline=ink)
    img = img.resize((max(1, (L + 4) // SS), max(1, Hd // SS)), Image.LANCZOS)
    return img, int(deck / SS)


def draw_stairs(width, height):
    s = SS
    Wd, Hd = int(width * s) + 6, int(height * s) + 6
    img = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    n = max(2, int(height / 18))
    pts = []
    for i in range(n + 1):
        pts.append((3 + (Wd - 6) * (i % 2), 3 + (Hd - 6) * i / n))
    w = max(2, int(3 * s))
    d.line(pts, fill=(60, 54, 46, 160), width=w + s, joint='curve')
    d.line(pts, fill=(206, 196, 170, 210), width=w, joint='curve')
    for (x1, y1), (x2, y2) in zip(pts[:-1], pts[1:]):
        for t in np.linspace(0.08, 0.92, 7):
            px, py = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
            d.line([(px - w * 0.45, py), (px + w * 0.45, py)], fill=(120, 108, 90, 255), width=1)
    img = img.resize((max(1, Wd // s), max(1, Hd // s)), Image.LANCZOS)
    return img


CRANE_SIZES = [26, 40, 60, 92]
CRANE_FRAMES = 16


def draw_crane_master(phase):
    Wd, Hd = 480, 320
    img = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    th = math.sin(2 * math.pi * phase)          # +1 翼上举, -1 下压
    bob = -th * 8
    cy = 170 + bob
    black = (30, 30, 32, 255)
    white = (248, 246, 240, 255)
    grey = (205, 205, 200, 255)

    def wing(shoulder, span, chord, col, tipcol, amp):
        sx, sy = shoulder
        ty = sy - span * th * amp
        tx = sx - span * 0.28
        lead = [(sx + 8, sy - 4), (sx - span * 0.1, (sy + ty) / 2 - 10 * th), (tx, ty)]
        trail = [(tx - 6, ty + chord * 0.25), (sx - span * 0.32, (sy + ty) / 2 + chord * 0.55),
                 (sx - chord * 0.9, sy + 8)]
        d.polygon(lead + trail, fill=col)
        # 黑色飞羽
        mid = 0.55
        p1 = (sx + (tx - sx) * mid, sy + (ty - sy) * mid - 6 * th)
        d.polygon([p1, (tx, ty), (tx - 6, ty + chord * 0.25), trail[1]], fill=tipcol)
        d.line([trail[1], trail[2]], fill=tipcol, width=12)

    wing((250, cy - 6), 190, 70, grey, (60, 60, 62, 255), 0.75)           # 远翼
    # 身体
    d.ellipse([175, cy - 20, 290, cy + 18], fill=white)
    d.polygon([(178, cy - 4), (150, cy + 2), (178, cy + 12)], fill=black)  # 尾羽
    d.line([(178, cy + 6), (70, cy + 16)], fill=(70, 70, 70, 255), width=5)  # 腿
    d.line([(285, cy - 6), (330, cy - 18), (385, cy - 22)], fill=black, width=9, joint='curve')  # 颈
    d.ellipse([378, cy - 32, 404, cy - 14], fill=white)
    d.ellipse([384, cy - 34, 396, cy - 25], fill=(200, 30, 30, 255))     # 丹顶
    d.polygon([(402, cy - 27), (438, cy - 20), (402, cy - 18)], fill=(150, 140, 110, 255))
    wing((262, cy - 4), 210, 80, white, black, 1.0)                        # 近翼
    return img


def build_crane_sprites():
    out = {}
    masters = [draw_crane_master(i / CRANE_FRAMES) for i in range(CRANE_FRAMES)]
    for si, sz in enumerate(CRANE_SIZES):
        for fi, m in enumerate(masters):
            im = m.resize((int(480 * sz / 260), int(320 * sz / 260)), Image.LANCZOS)
            a = np.asarray(im).astype(np.float32) / 255.0
            out[(si, fi, 1)] = a
            out[(si, fi, -1)] = a[:, ::-1].copy()
    return out


# ---------------------------------------------------------------- 分层分块的长卷
LAYERS = {
    'far': dict(id=1, p=0.32, cell=210, base=(690, 790), h=(220, 470), w=(95, 220), present=0.95, haze=0.55,
                outline=0.35, bld=0.12, bscale=0.32, wf=0.0, pine=0.0, comp=0.45, bridge=0.0, wfv=0),
    'mid': dict(id=2, p=0.62, cell=290, base=(860, 960), h=(300, 600), w=(85, 190), present=0.8, haze=0.25,
                outline=0.7, bld=0.4, bscale=0.6, wf=0.3, pine=0.5, comp=0.45, bridge=0.15, wfv=70),
    'near': dict(id=3, p=1.0, cell=430, base=(1090, 1170), h=(560, 900), w=(110, 230), present=0.62, haze=0.0,
                 outline=1.0, bld=0.6, bscale=1.0, wf=0.45, pine=1.0, comp=0.5, bridge=0.35, wfv=120),
}
HAZE_COL = np.array([206, 214, 198], np.float32)


def gen_group(L, k):
    """第 k 个单元格的山峰组（主峰 + 伴峰 + 建筑/瀑布/桥/松）。完全由 (层, k) 决定。"""
    r = rng_for(L['id'], k)
    cell = L['cell']
    cx = (k + r.uniform(0.15, 0.85)) * cell
    dens = float(section(cx * (1.0 / L['p'])))
    if r.random() > L['present'] * (0.35 + 0.9 * dens):
        return None
    base = r.uniform(*L['base'])
    h = L['h'][0] + (L['h'][1] - L['h'][0]) * (r.random() ** 0.8) * (0.65 + 0.35 * dens)
    w = r.uniform(*L['w'])
    g = dict(z=r.random() + 0.0, peaks=[], extras=[], seed=int(r.integers(1 << 30)))
    has_bld = r.random() < L['bld']
    plat = r.uniform(0.12, 0.22) if has_bld else 0.0
    main = dict(cx=cx, w=w, h=h, base=base, pexp=r.uniform(0.55, 1.3), skew=r.uniform(-0.25, 0.25),
                plat=plat, pid=int(r.integers(1 << 20)), tint=r.uniform(0, 1))
    comp = None
    if r.random() < L['comp']:
        side = 1 if r.random() < 0.5 else -1
        w2 = w * r.uniform(0.45, 0.75)
        bridge = has_bld and r.random() < L['bridge']
        h2 = h * (r.uniform(0.5, 0.85) if not bridge else 1.0)
        b2 = base + r.uniform(-20, 40)
        if bridge:
            h2 = b2 - (base - h)
        comp = dict(cx=cx + side * (w * 0.75 + w2 * 0.7), w=w2, h=h2, base=b2, pexp=r.uniform(0.6, 1.2),
                    skew=r.uniform(-0.2, 0.2), plat=0.25 if bridge else 0.0, pid=int(r.integers(1 << 20)),
                    tint=r.uniform(0, 1))
        g['peaks'].append(comp)
        if bridge:
            g['bridge'] = (min(cx, comp['cx']), max(cx, comp['cx']), base - h)
    g['peaks'].append(main)
    g['main'] = main
    if has_bld:
        kind = r.choice(['hall', 'hall', 'pavilion', 'tower'])
        S = L['bscale'] * r.uniform(60, 105) * (0.75 if kind == 'tower' else 1.0)
        S = min(S, w * plat * 2.6 + 18)
        g['bld'] = (kind, S)
        g['stairs'] = L['id'] >= 2 and r.random() < 0.6
        if 'bridge' in g:
            g['bld2'] = ('pavilion', S * 0.7)
    if r.random() < L['wf'] * (0.6 + 0.6 * dens):
        side = 1 if r.random() < 0.5 else -1
        g['wf'] = dict(x=cx + side * w * r.uniform(0.12, 0.38), y0f=r.uniform(0.12, 0.35),
                       ww=r.uniform(4, 9) * (L['p'] ** 0.7), pid=int(r.integers(1000)))
    g['pines'] = []
    if L['pine'] > 0:
        for _ in range(int(r.integers(0, 6) * L['pine'])):
            g['pines'].append((r.uniform(-0.75, 0.75), r.uniform(0, 30), r.uniform(18, 40) * L['p'],
                               int(r.integers(1 << 20))))
    g['span'] = (min(p['cx'] - p['w'] * 1.1 for p in g['peaks']), max(p['cx'] + p['w'] * 1.1 for p in g['peaks']))
    return g


def _s1(T, row, x):
    """沿纹理某一行做线性插值采样（1D 平滑噪声）。"""
    i = np.floor(x).astype(np.int64)
    f = (x - i).astype(np.float32)
    r = T[int(row) % TN]
    return r[i % TN] * (1 - f) + r[(i + 1) % TN] * f


def peak_top(pk, xs):
    u = (xs - pk['cx']) / pk['w']
    u = np.where(u < 0, u * (1 + pk['skew']), u * (1 - pk['skew']))
    au = np.abs(u)
    if pk['plat'] > 0:
        au2 = np.maximum(au - pk['plat'], 0) / (1 - pk['plat'])
    else:
        au2 = au
    prof = np.cos(np.clip(au2, 0, 1) * np.pi / 2) ** pk['pexp']
    wig = (_s1(T_MED, pk['pid'] * 7, xs / 5.0) * 0.022 + _s1(T_SMOOTH, pk['pid'] * 13, xs / 2.0) * 0.05
           + _s1(T_MED, pk['pid'] * 3, xs / 1.5) * 0.006) * pk['h']
    if pk['plat'] > 0:
        wig = wig * np.clip((au - pk['plat']) / 0.12, 0, 1)
    top = pk['base'] - pk['h'] * prof + wig
    top = np.where(au2 >= 1, 1e9, top)
    return top


def paste_sprite(canvas, wfm, img, x, y):
    """把 PIL RGBA 精灵贴到 float 画布 (H,CW,4)，x,y 为左上角（chunk 局部坐标）。"""
    a = np.asarray(img).astype(np.float32) / 255.0
    h, w = a.shape[:2]
    x, y = int(round(x)), int(round(y))
    x0, y0, x1, y1 = max(0, x), max(0, y), min(canvas.shape[1], x + w), min(canvas.shape[0], y + h)
    if x0 >= x1 or y0 >= y1:
        return
    s = a[y0 - y:y1 - y, x0 - x:x1 - x]
    al = s[..., 3:4]
    c = canvas[y0:y1, x0:x1]
    c[..., :3] = c[..., :3] * (1 - al) + s[..., :3] * 255.0 * al
    c[..., 3:4] = al + c[..., 3:4] * (1 - al)
    if wfm is not None:
        wfm[y0:y1, x0:x1] *= (1 - al[..., 0])


def draw_peak(canvas, wfm, x0, pk, L):
    xa = max(int(pk['cx'] - pk['w'] * 1.3), x0)
    xb = min(int(pk['cx'] + pk['w'] * 1.3) + 1, x0 + CW)
    if xa >= xb:
        return None
    xs = np.arange(xa, xb, dtype=np.float64)
    top = peak_top(pk, xs)
    valid = top < 1e8
    if not valid.any():
        return None
    ya = max(0, int(top[valid].min()) - 1)
    fade = 140.0
    yb = min(H, int(pk['base'] + 10))
    if ya >= yb:
        return None
    Y = np.arange(ya, yb, dtype=np.float32)[:, None]
    topf = np.where(valid, top, 1e6).astype(np.float32)[None, :]
    alpha = np.clip(Y - topf + 0.5, 0, 1)
    alpha *= smoothstep(pk['base'] + 5, pk['base'] - fade, Y)
    slope = np.gradient(np.where(valid, top, top[valid].max() if valid.any() else 0)).astype(np.float32)
    dperp = (Y - topf) / np.sqrt(1 + slope[None, :] ** 2)
    v = np.clip((Y - (pk['base'] - pk['h'])) / pk['h'], 0, 1)
    u = ((xs - pk['cx']) / pk['w']).astype(np.float32)[None, :]
    Xi = xs.astype(np.int64)[None, :] % TN
    Yi = Y.astype(np.int64) % TN
    oy = (pk['pid'] * 31) % TN
    sm = T_SMOOTH[(Yi + oy) % TN, Xi]
    md = T_MED[(Yi + oy) % TN, Xi]
    # 青绿配色：峰顶石青，山腰石绿，山脚赭石
    m = np.clip(0.5 + 0.35 * sm + (pk['tint'] - 0.5) * 0.6, 0, 1)[..., None]
    hi = AZURITE * (1 - m) + MALACHITE * m
    lo = AZURITE_L * (1 - m) + MALACHITE_L * m
    t1 = smoothstep(0.0, 0.5, v + 0.08 * md)[..., None]
    col = hi * (1 - t1) + lo * t1
    oc = smoothstep(0.42, 0.85, v + 0.12 * sm)[..., None]
    col = col * (1 - oc) + OCHRE * oc
    # 受光：左亮右暗
    shade = 1.0 + 0.16 * np.clip(-u, -1, 1) - 0.05 * np.clip(dperp / 40.0, 0, 1)
    col = col * shade[..., None]
    # 皴法与褶皱
    st = T_STREAK[(Yi * 1 + oy) % TN, (Xi * 2) % TN]
    cun = np.clip((st - 0.9) * 0.9, 0, 1) * (1 - 0.6 * v)
    fo = T_FOLD[(Yi // 2 + oy) % TN, (Xi + 333) % TN]
    fold = np.clip(1 - np.abs(fo) / 0.06, 0, 1) * (0.5 + 0.5 * (1 - v))
    dark = np.clip(0.35 * cun + 0.45 * fold, 0, 0.7) * L['outline']
    col = col * (1 - dark[..., None]) + INK * (dark[..., None] * 0.6)
    # 勾勒轮廓
    ol = np.exp(-np.maximum(dperp, 0) / 1.2) * L['outline']
    col = col * (1 - ol[..., None]) + INK * ol[..., None]
    # 矿物颗粒
    gr = T_GRAIN[Yi, Xi]
    col = col * (0.94 + 0.12 * gr[..., None])
    spark = (gr > 0.985).astype(np.float32)[..., None] * 0.25
    col = col * (1 - spark) + 235 * spark
    # 空气透视
    hz = np.clip(L['haze'] + 0.35 * smoothstep(0.55, 1.0, v), 0, 0.9)[..., None]
    col = col * (1 - hz) + HAZE_COL * hz
    c = canvas[ya:yb, xa - x0:xb - x0]
    al = alpha[..., None]
    c[..., :3] = c[..., :3] * (1 - al) + col * al
    c[..., 3:4] = al + c[..., 3:4] * (1 - al)
    if wfm is not None:
        wfm[ya:yb, xa - x0:xb - x0] *= (1 - alpha)
    return top


def draw_waterfall(canvas, wfm, x0, g, L):
    wf = g['wf']
    pk = g['main']
    xw = wf['x']
    top_at = peak_top(pk, np.array([xw]))[0]
    if top_at > 1e8:
        return
    y0 = top_at + pk['h'] * wf['y0f'] * 0.6 + 6
    y1 = pk['base'] - 30
    ww = wf['ww']
    xa = max(int(xw - ww * 3 - 8), x0)
    xb = min(int(xw + ww * 3 + 8), x0 + CW)
    if xa >= xb or y0 >= y1:
        return
    ya, yb = max(0, int(y0)), min(H, int(y1))
    if ya >= yb:
        return
    Y = np.arange(ya, yb, dtype=np.float32)[:, None]
    X = np.arange(xa, xb, dtype=np.float32)[None, :]
    tt = (Y - y0) / (y1 - y0)
    xc = xw + 2.0 * np.sin(Y / 47.0 + wf['pid']) + ww * 0.8 * tt
    width = ww * (1 + 1.2 * tt)
    dd = np.abs(X - xc) / width
    a = np.clip(1 - dd, 0, 1) ** 0.6
    a *= smoothstep(y0, y0 + 14, Y) * smoothstep(y1, y1 - 120, Y)
    gorge = np.clip(1 - np.abs(dd - 1.4) / 0.6, 0, 1) * smoothstep(y0, y0 + 14, Y) * 0.35
    c = canvas[ya:yb, xa - x0:xb - x0]
    inside = c[..., 3]
    c[..., :3] *= (1 - gorge * inside)[..., None]
    c[..., :3] = c[..., :3] * (1 - a[..., None] * 0.7) + np.array([222, 234, 230], np.float32) * a[..., None] * 0.7
    c[..., 3] = np.maximum(c[..., 3], a * 0.7)
    wfm[ya:yb, xa - x0:xb - x0] = np.maximum(wfm[ya:yb, xa - x0:xb - x0], a)


_SPRITE_CACHE = {}


def sprite(key, fn):
    if key not in _SPRITE_CACHE:
        if len(_SPRITE_CACHE) > 400:
            _SPRITE_CACHE.clear()
        _SPRITE_CACHE[key] = fn()
    return _SPRITE_CACHE[key]


def gen_chunk(lname, ci):
    L = LAYERS[lname]
    x0 = ci * CW
    canvas = np.zeros((H, CW, 4), np.float32)
    wfm = np.zeros((H, CW), np.float32)
    cell = L['cell']
    k0, k1 = int((x0 - 900) // cell) - 1, int((x0 + CW + 900) // cell) + 1
    groups = []
    for k in range(k0, k1 + 1):
        g = gen_group(L, k)
        if g and g['span'][1] >= x0 - 300 and g['span'][0] <= x0 + CW + 300:
            groups.append((g['z'], k, g))
    groups.sort(key=lambda t: t[0])
    for _, k, g in groups:
        r = np.random.default_rng(g['seed'])
        for pk in g['peaks']:
            draw_peak(canvas, wfm, x0, pk, L)
        main = g['main']
        if 'wf' in g:
            draw_waterfall(canvas, wfm, x0, g, L)
        # 松
        for (uu, dy, sz, ps) in g['pines']:
            px = main['cx'] + uu * main['w']
            t = peak_top(main, np.array([px]))[0]
            if t > 1e8 or main['plat'] and abs(uu) < main['plat'] + 0.15:
                continue
            if px < x0 - 80 or px > x0 + CW + 80:
                continue
            im, ax, ay = sprite(('pine', ps, round(sz)), lambda: draw_pine(sz, np.random.default_rng(ps)))
            paste_sprite(canvas, wfm, im, px - x0 - ax, t + dy + 4 - ay)
        if 'bld' in g:
            sy = main['base'] - main['h']
            if 'stairs' in g and g['stairs']:
                sw = min(main['w'] * 0.16, 22 * L['p'])
                sh = main['h'] * 0.2
                st = sprite(('st', g['seed']), lambda: draw_stairs(sw, sh))
                paste_sprite(canvas, wfm, st, main['cx'] - x0 - st.width / 2 + 4, sy + 6)
            if 'bridge' in g:
                bx0, bx1, by = g['bridge']
                bim, deck = sprite(('br', g['seed']), lambda: draw_bridge(bx1 - bx0, L['bscale'] * 70))
                paste_sprite(canvas, wfm, bim, bx0 - x0 - 2, by + 3 - deck)
            kind, S = g['bld']
            im, ax, ay = sprite(('b', g['seed']), lambda: draw_building(kind, S, r))
            paste_sprite(canvas, wfm, im, main['cx'] - x0 - ax, sy + 3 - ay)
            if 'bld2' in g:
                cp = g['peaks'][0]
                im2, ax2, ay2 = sprite(('b2', g['seed']), lambda: draw_building('pavilion', g['bld2'][1], r))
                paste_sprite(canvas, wfm, im2, cp['cx'] - x0 - ax2, cp['base'] - cp['h'] + 3 - ay2)
    rows = np.nonzero(canvas[..., 3].max(axis=1) > 0.002)[0]
    ymin = int(rows[0]) if len(rows) else H
    rgba = np.clip(canvas, 0, 255)
    rgba[..., 3] *= 255
    return np.clip(rgba, 0, 255).astype(np.uint8), (wfm * 255).astype(np.uint8), ymin


class LayerCache:
    def __init__(self, lname, maxn=4):
        self.lname, self.maxn, self.d = lname, maxn, {}

    def get(self, ci):
        if ci not in self.d:
            if len(self.d) >= self.maxn:
                del self.d[min(self.d)]
            self.d[ci] = gen_chunk(self.lname, ci)
        return self.d[ci]

    def strip(self, off):
        i0 = int(math.floor(off))
        f = off - i0
        c0, c1 = i0 // CW, (i0 + W) // CW
        parts, wparts, ymin = [], [], H
        for ci in range(c0, c1 + 1):
            rgba, wf, ym = self.get(ci)
            a = max(i0 - ci * CW, 0)
            b = min(i0 + W + 1 - ci * CW, CW)
            parts.append(rgba[:, a:b])
            wparts.append(wf[:, a:b])
            ymin = min(ymin, ym)
        return np.concatenate(parts, 1), np.concatenate(wparts, 1), f, ymin, i0


# ---------------------------------------------------------------- 动态元素
def gen_crane_events(total):
    r = rng_for(99)
    ev = []
    t = 3.0
    while t < total:
        ev.append(t)
        t += r.uniform(9, 22)
    # 配合音乐：每 192 秒一圈，主题进入与高潮处安排鹤群
    cyc = 0
    while cyc * 192 < total:
        for tt in (29.0, 141.0, 172.0):
            if cyc * 192 + tt < total:
                ev.append(cyc * 192 + tt)
        cyc += 1
    events = []
    for i, t0 in enumerate(sorted(ev)):
        rr = rng_for(100, i)
        special = abs(((t0 % 192) - 141)) < 0.5
        depth = int(rr.choice([0, 1, 1, 2], p=[0.25, 0.4, 0.2, 0.15]))
        if special:
            depth = 1
        n = int(rr.integers(1, 4)) if rr.random() < 0.4 else int(rr.integers(3, 8))
        if special:
            n = 9
        size_i = {0: 0, 1: int(rr.integers(1, 3)), 2: 3}[depth]
        d = 1 if rr.random() < 0.55 else -1
        vs = rr.uniform(55, 95) * (0.6 + 0.25 * size_i)
        span = W + 600
        y0 = rr.uniform(120, 520) if depth < 2 else rr.uniform(140, 380)
        birds = []
        form = rr.choice(['v', 'line', 'loose'])
        for b in range(n):
            if form == 'v':
                j = (b + 1) // 2 * (1 if b % 2 else -1)
                dx, dy = -abs(j) * 70, j * 32
            elif form == 'line':
                dx, dy = -b * 75, b * 18
            else:
                dx, dy = rr.uniform(-260, 0), rr.uniform(-90, 90)
            sc = CRANE_SIZES[size_i] / 60.0
            birds.append((dx * sc, dy * sc, rr.uniform(0, 1), rr.uniform(0.55, 0.75)))
        dur = (span + 400) / vs
        events.append(dict(t0=t0, t1=t0 + dur, depth=depth, size=size_i, d=d, vs=vs, y0=y0, birds=birds,
                           amp=rr.uniform(10, 35), per=rr.uniform(6, 12), climb=rr.uniform(-25, 15)))
    return events


def blit(out, a, x, y, gain=1.0):
    h, w = a.shape[:2]
    x, y = int(round(x)), int(round(y))
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x0 >= x1 or y0 >= y1:
        return
    s = a[y0 - y:y1 - y, x0 - x:x1 - x]
    al = s[..., 3:4] * gain
    o = out[y0:y1, x0:x1]
    o += (s[..., :3] * 255.0 - o) * al


def gen_island(k):
    r = rng_for(500, k)
    if r.random() > 0.4:
        return None
    S = r.uniform(190, 290)
    s = SS
    Wd, Hd = int(S * 1.3 * s), int(S * 1.5 * s)
    img = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx, ty = Wd / 2, Hd * 0.42
    half = S * 0.5 * s
    top = [(cx - half + i * 2 * half / 20, ty + r.uniform(-4, 4) * s - 14 * s * math.sin(math.pi * i / 20)) for i in range(21)]
    bottom = []
    depth = S * r.uniform(0.55, 0.8) * s
    for i in range(21):
        t = i / 20
        x = cx + half - 2 * half * t
        yy = ty + depth * (math.sin(math.pi * t) ** 0.7) + r.uniform(-10, 10) * s
        bottom.append((x, yy))
    d.polygon(top + bottom, fill=(170, 112, 62, 255), outline=(38, 42, 38, 255))
    d.polygon(top + [(cx + half * 0.9, ty + 22 * s)] + [(cx - half * 0.9, ty + 22 * s)], fill=(52, 128, 98, 255))
    for i in range(14):
        x = cx + r.uniform(-0.7, 0.7) * half
        d.line([(x, ty + 20 * s), (x + r.uniform(-12, 12) * s, ty + depth * r.uniform(0.3, 0.8))],
               fill=(70, 58, 44, 255), width=s)
    img = img.resize((Wd // s, Hd // s), Image.LANCZOS)
    a = np.asarray(img).astype(np.float32)
    al = a[..., 3:4] / 255
    # 颗粒和色彩变化
    h, w = a.shape[:2]
    a[..., :3] *= (0.92 + 0.16 * T_GRAIN[:h, :w, None])
    a[..., :3] *= (1 + 0.1 * T_SMOOTH[:h, :w, None])
    yy = np.arange(h, dtype=np.float32)[:, None, None]
    a[..., :3] *= 1 - 0.45 * smoothstep(ty / s + 25, ty / s + depth / s, yy)
    st = T_STREAK[:h, :w, None]
    a[..., :3] *= 1 - 0.3 * np.clip(st - 0.8, 0, 1) * (yy > ty / s + 20)
    canvas = np.zeros((h, w, 4), np.float32)
    canvas[..., :3] = a[..., :3] * al
    canvas[..., 3:4] = al
    pil_tmp = Image.fromarray(np.clip(np.concatenate([a[..., :3], al * 255], -1), 0, 255).astype(np.uint8))
    bk, S2 = r.choice(['pavilion', 'hall']), S * 0.32
    bim, ax, ay = draw_building(bk, S2, r)
    pil_tmp.alpha_composite(bim, (int(w / 2 - ax), int(ty / s - 10 - ay + 4)))
    for j in range(3):
        pim, pax, pay = draw_pine(r.uniform(22, 34), r)
        px = int(w / 2 + r.choice([-1, 1]) * r.uniform(0.25, 0.42) * S - pax)
        pil_tmp.alpha_composite(pim, (max(0, px), int(ty / s - 6 - pay)))
    # 底部云
    cl = Image.new('RGBA', pil_tmp.size, (0, 0, 0, 0))
    cd = ImageDraw.Draw(cl)
    for j in range(7):
        ex = w / 2 + r.uniform(-0.5, 0.5) * S
        ey = ty / s + depth / s * r.uniform(0.4, 0.95)
        rw, rh = r.uniform(30, 70), r.uniform(10, 22)
        cd.ellipse([ex - rw, ey - rh, ex + rw, ey + rh], fill=(244, 240, 228, 200))
    cl = cl.filter(ImageFilter.GaussianBlur(6))
    pil_tmp.alpha_composite(cl)
    arr = np.asarray(pil_tmp).astype(np.float32) / 255.0
    return dict(x=(k + r.uniform(0.2, 0.8)) * 3400, y=r.uniform(170, 380), arr=arr, ph=r.uniform(0, 6.28),
                per=r.uniform(8, 13))


# ---------------------------------------------------------------- 题签与印章
def make_title():
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    x0, y0, w, h = 1620, 120, 132, 470
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(236, 226, 198, 235), outline=(120, 100, 70, 255), width=2)
    d.rectangle([x0 + 7, y0 + 7, x0 + w - 7, y0 + h - 7], outline=(150, 128, 90, 255), width=1)
    f = ImageFont.truetype(FONT, 104, index=2)
    for i, ch in enumerate('云阙'):
        bb = d.textbbox((0, 0), ch, font=f)
        d.text((x0 + w / 2 - (bb[0] + bb[2]) / 2, y0 + 40 + i * 175 - bb[1]), ch, font=f, fill=(34, 30, 28, 255))
    # 白文印 "原创"
    sx, sy, ss = x0 - 22, y0 + h + 24, 92
    seal = Image.new('RGBA', (ss, ss), (0, 0, 0, 0))
    sd = ImageDraw.Draw(seal)
    sd.rounded_rectangle([0, 0, ss - 1, ss - 1], radius=6, fill=(178, 34, 30, 240))
    fs = ImageFont.truetype(FONT, 38, index=2)
    for i, ch in enumerate('原创'):
        bb = sd.textbbox((0, 0), ch, font=fs)
        sd.text((ss / 2 - (bb[0] + bb[2]) / 2, 6 + i * 42 - bb[1]), ch, font=fs, fill=(250, 238, 225, 255))
    sa = np.asarray(seal).astype(np.float32)
    rough = np.random.default_rng(3).random(sa.shape[:2])
    sa[..., 3] *= np.where(rough > 0.93, 0.35, 1.0)
    seal = Image.fromarray(sa.astype(np.uint8))
    img.alpha_composite(seal, (sx + 50, sy))
    return np.asarray(img).astype(np.float32) / 255.0


# ---------------------------------------------------------------- 渲染器
class Renderer:
    def __init__(self, total_seconds):
        self.total = total_seconds
        self.layers = {n: LayerCache(n) for n in LAYERS}
        self.cranes = build_crane_sprites()
        self.events = gen_crane_events(total_seconds + 60)
        self.islands = {}
        self.title = make_title()
        ys = np.arange(H // MIST_LR + 1, dtype=np.float32)[:, None] * MIST_LR
        self.mist_prof = {
            'A': np.exp(-((ys - 700) / 85.0) ** 2) * 0.85,
            'B': np.exp(-((ys - 880) / 90.0) ** 2) * 0.9 + np.exp(-((ys - 430) / 60.0) ** 2) * 0.25,
            'C': smoothstep(780, 1040, ys) * 1.1 + np.exp(-((ys - 560) / 70.0) ** 2) * 0.18,
        }

    def blend_layer(self, out, lname, off, t):
        L = LAYERS[lname]
        rgba, wf, f, ymin, i0 = self.layers[lname].strip(off)
        y0 = max(0, ymin - 1)
        s = rgba[y0:].astype(np.float32)
        if f > 1e-3:
            s = s[:, :W] * (1 - f) + s[:, 1:W + 1] * f
        else:
            s = s[:, :W]
        a = s[..., 3:4] * (1 / 255.0)
        o = out[y0:]
        o += (s[..., :3] - o) * a
        if L['wfv'] > 0:
            wfa = wf[y0:, :W]
            cols = np.nonzero(wfa.max(axis=0) > 3)[0]
            if len(cols):
                ca, cb = cols[0], cols[-1] + 1
                rows = np.nonzero(wfa[:, ca:cb].max(axis=1) > 3)[0]
                ra, rb = rows[0], rows[-1] + 1
                ww = wfa[ra:rb, ca:cb].astype(np.float32) / 255.0
                yy = (np.arange(ra, rb) + y0)[:, None]
                xx = (np.arange(ca, cb) + i0)[None, :]
                tex = T_WF[(yy - int(t * L['wfv'])) % 512, xx % 64]
                k = np.clip(0.25 + 0.45 * tex, 0, 1) * ww
                ob = o[ra:rb, ca:cb]
                ob += (np.array([250, 252, 250], np.float32) - ob) * k[..., None]

    def mist(self, out, which, off, t):
        p = {'A': 0.42, 'B': 0.78, 'C': 1.12}[which]
        x1 = (off * p + 9.0 * t) / MIST_LR
        x2 = (off * p - 6.0 * t + 700) / MIST_LR
        n = W // MIST_LR + 2
        idx = np.arange(n)

        def samp(T, x, yoff):
            i = int(math.floor(x))
            f = x - i
            a = T[:, (idx + i) % MIST_W]
            b = T[:, (idx + i + 1) % MIST_W]
            v = a * (1 - f) + b * f
            return np.roll(v, yoff, axis=0)

        ys = int(3 * math.sin(t / 23.0 + p * 5))
        nz = 0.6 * samp(T_MIST1, x1, ys) + 0.5 * samp(T_MIST2, x2, -ys)
        a = np.clip(self.mist_prof[which] * (0.55 + 0.45 * nz) - 0.05, 0, 0.95).astype(np.float32)
        img = Image.fromarray(a, mode='F').resize((n * MIST_LR, H + MIST_LR), Image.BILINEAR)
        A = np.asarray(img)[:H, :W]
        rows = np.nonzero(A.max(axis=1) > 0.004)[0]
        if not len(rows):
            return
        r0 = rows[0]
        o = out[r0:]
        o += (MIST - o) * A[r0:, :, None]

    def draw_cranes(self, out, t, depth):
        for e in self.events:
            if e['depth'] != depth or not (e['t0'] <= t <= e['t1']):
                continue
            dt = t - e['t0']
            for (dx, dy, ph, fr) in e['birds']:
                if e['d'] > 0:
                    x = -300 + e['vs'] * dt + dx
                else:
                    x = W + 300 - e['vs'] * dt - dx
                y = e['y0'] + dy + e['amp'] * math.sin(2 * math.pi * dt / e['per'] + ph * 3) + e['climb'] * dt / 10
                fi = int(((dt * fr + ph) % 1.0) * CRANE_FRAMES)
                a = self.cranes[(e['size'], fi, e['d'])]
                gain = [0.75, 0.92, 1.0, 1.0][e['size']]
                blit(out, a, x - a.shape[1] / 2, y - a.shape[0] / 2, gain)

    def draw_islands(self, out, off, t):
        k0, k1 = int(off // 3400) - 1, int((off + W) // 3400) + 1
        for k in range(k0, k1 + 1):
            if k not in self.islands:
                if len(self.islands) > 6:
                    self.islands.pop(min(self.islands))
                self.islands[k] = gen_island(k)
            isl = self.islands[k]
            if isl is None:
                continue
            x = isl['x'] - off - isl['arr'].shape[1] / 2
            y = isl['y'] + 9 * math.sin(2 * math.pi * t / isl['per'] + isl['ph'])
            blit(out, isl['arr'], x, y, 0.93)

    def water(self, out, off, t):
        y0 = H - 90
        Y = np.arange(y0, H, dtype=np.float32)[:, None]
        X = np.arange(W, dtype=np.float32)[None, :] + off * 1.25
        yy = (Y - y0) / 90.0
        ph = X / 9.0 + 2.2 * np.sin(Y * 0.55 + X / 61.0 + t * 1.3) + 0.6 * np.sin(X / 23.0 - t * 0.8)
        line = np.clip(1 - np.abs(np.sin(ph * 0.5)) / 0.16, 0, 1) * (0.25 + 0.5 * yy)
        base = smoothstep(0.0, 0.5, yy) * 0.55
        o = out[y0:]
        o += (np.array([150, 186, 176], np.float32) - o) * base[..., None]
        o += (np.array([62, 104, 104], np.float32) - o) * (line * smoothstep(0.0, 0.4, yy))[..., None]
        gi = ((X.astype(np.int64) // 5) * 73856093 ^ (Y.astype(np.int64) // 3) * 19349663 ^ int(t * 3) * 83492791) % 1000
        gl = (gi > 993).astype(np.float32) * smoothstep(0.15, 0.6, yy) * 0.7
        o += (255 - o) * gl[..., None]

    def frame(self, t):
        S0 = START_X + t * SPEED
        out = BG.copy()
        self.blend_layer(out, 'far', S0 * LAYERS['far']['p'], t)
        self.mist(out, 'A', S0, t)
        self.draw_cranes(out, t, 0)
        self.draw_islands(out, S0 * 0.48, t)
        self.blend_layer(out, 'mid', S0 * LAYERS['mid']['p'], t)
        self.mist(out, 'B', S0, t)
        self.draw_cranes(out, t, 1)
        self.blend_layer(out, 'near', S0, t)
        self.mist(out, 'C', S0, t)
        self.water(out, S0, t)
        self.draw_cranes(out, t, 2)
        # 绢本质感
        sx = int(S0) % 512
        tex = np.tile(T_SILK, (3, 5))[:H, sx:sx + W]
        out *= (tex[..., None] * VIGNETTE)
        # 题签（前 8 秒）
        if t < 8.5:
            ta = smoothstep(0.6, 1.8, t) * (1 - smoothstep(6.3, 8.0, t))
            if ta > 0:
                a = self.title[..., 3:4] * ta
                out += (self.title[..., :3] * 255 - out) * a
        # 开头、结尾淡入淡出
        fade = min(1.0, t / 1.5, max(0.0, (self.total - t) / 2.5))
        if fade < 1:
            out *= fade
        return np.clip(out, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- 输出
def worker(args):
    wi, f0, f1, total, path, crf, preset = args
    R = Renderer(total)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
           '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', preset, '-crf', str(crf),
           '-pix_fmt', 'yuv420p', '-threads', '2', path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0 = time.time()
    for fi in range(f0, f1):
        p.stdin.write(R.frame(fi / FPS).tobytes())
        if (fi - f0) % 300 == 0:
            el = time.time() - t0
            print(f'[w{wi}] {fi - f0}/{f1 - f0} frames, {el:.0f}s', flush=True)
    p.stdin.close()
    p.wait()
    return path


def render_video(seconds, out, audio=None, workers=4, crf=20, preset='medium'):
    N = int(round(seconds * FPS))
    tmpdir = out + '.parts'
    os.makedirs(tmpdir, exist_ok=True)
    nseg = workers if N < 20000 else max(workers, N // 9000)
    bounds = [int(N * i / nseg) for i in range(nseg + 1)]
    jobs = [(i, bounds[i], bounds[i + 1], seconds, os.path.join(tmpdir, f'seg{i:04d}.mp4'), crf, preset)
            for i in range(nseg)]
    t0 = time.time()
    with mp.get_context('fork').Pool(workers) as pool:
        paths = list(pool.imap(worker, jobs))
    lst = os.path.join(tmpdir, 'list.txt')
    with open(lst, 'w') as f:
        for p in paths:
            f.write(f"file '{os.path.abspath(p)}'\n")
    if audio:
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst,
               '-stream_loop', '-1', '-i', audio, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
               '-c:a', 'aac', '-b:a', '192k', '-af', f'afade=t=out:st={max(0, seconds - 3)}:d=3',
               '-t', str(seconds), '-movflags', '+faststart', out]
    else:
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst,
               '-c', 'copy', '-movflags', '+faststart', out]
    subprocess.run(cmd, check=True)
    for p in paths:
        os.remove(p)
    os.remove(lst)
    os.rmdir(tmpdir)
    print(f'done: {out}  ({time.time() - t0:.0f}s)')


def main():
    ap = argparse.ArgumentParser(description='千里云阙：青绿山水无限长卷')
    ap.add_argument('--minutes', type=float)
    ap.add_argument('--seconds', type=float, default=192)
    ap.add_argument('--audio')
    ap.add_argument('--out', default='qianli_yunque.mp4')
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--crf', type=int, default=20)
    ap.add_argument('--preset', default='medium')
    ap.add_argument('--seed', type=int)
    ap.add_argument('--preview', help='逗号分隔的时间点（秒），输出 PNG 与拼图')
    ap.add_argument('--out-dir', default='.')
    a = ap.parse_args()
    global SEED
    if a.seed is not None:
        SEED = a.seed
    seconds = a.minutes * 60 if a.minutes else a.seconds
    if a.preview:
        ts = [float(x) for x in a.preview.split(',')]
        R = Renderer(seconds)
        ims = []
        for t in ts:
            t0 = time.time()
            fr = R.frame(t)
            print(f't={t}s  {time.time() - t0:.2f}s/frame', flush=True)
            im = Image.fromarray(fr)
            im.save(os.path.join(a.out_dir, f'frame_{t:07.1f}.png'))
            ims.append(im)
        cols = 2
        rows = (len(ims) + 1) // 2
        sheet = Image.new('RGB', (cols * 960 + 30, rows * 540 + (rows + 1) * 10), (30, 30, 30))
        for i, im in enumerate(ims):
            sheet.paste(im.resize((960, 540), Image.LANCZOS), (10 + (i % 2) * 970, 10 + (i // 2) * 550))
        sheet.save(os.path.join(a.out_dir, 'preview_sheet.png'))
        return
    render_video(seconds, a.out, a.audio, a.workers, a.crf, a.preset)


if __name__ == '__main__':
    main()
