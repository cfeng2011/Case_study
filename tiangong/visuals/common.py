"""画面公共工具: 常量、可平铺噪声、numba 合成内核."""
from __future__ import annotations

import numpy as np
from numba import njit

W, H = 1920, 1080
FPS = 30
LOOP_SECONDS = 192.0
N_FRAMES = int(round(LOOP_SECONDS * FPS))  # 5760
MARGIN_X, MARGIN_Y = 56, 20  # 视差摇移留边


def rgb(hexstr: str) -> np.ndarray:
    h = hexstr.lstrip("#")
    return np.array([int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)], dtype=np.float32)


def mix(a, b, t):
    return (1 - t) * np.asarray(a, np.float32) + t * np.asarray(b, np.float32)


def smoothstep(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0.0, 1.0)
    return t * t * (3 - 2 * t)


# ---------------------------------------------------------------------------
# 频域合成噪声: 天然可平铺 (周期边界), 用于云、雾、水、岩石纹理
# ---------------------------------------------------------------------------
def fft_noise(h, w, beta=2.8, rng=None, stretch_y=1.0, stretch_x=1.0, fmin=0.0, fmax=0.5):
    """返回均值 0、方差 1 的可平铺 2D 噪声. beta 越大越平滑. stretch_y>1 -> 竖向拉长的条纹."""
    rng = rng or np.random.default_rng()
    fy = np.fft.fftfreq(h)[:, None] * stretch_y
    fx = np.fft.rfftfreq(w)[None, :] * stretch_x
    f = np.sqrt(fx * fx + fy * fy)
    f[0, 0] = 1.0
    amp = f ** (-beta / 2.0)
    amp *= np.exp(-(f / fmax) ** 2)
    if fmin > 0:
        amp *= 1.0 - np.exp(-(f / fmin) ** 2)
    amp[0, 0] = 0.0
    spec = (rng.standard_normal(amp.shape) + 1j * rng.standard_normal(amp.shape)) * amp
    x = np.fft.irfft2(spec, s=(h, w))
    x = (x - x.mean()) / (x.std() + 1e-12)
    return x.astype(np.float32)


def noise1d(n, beta=2.0, rng=None, fmax=0.5):
    rng = rng or np.random.default_rng()
    f = np.fft.rfftfreq(n)
    f[0] = 1.0
    amp = f ** (-beta / 2.0) * np.exp(-(f / fmax) ** 2)
    amp[0] = 0.0
    spec = (rng.standard_normal(amp.shape) + 1j * rng.standard_normal(amp.shape)) * amp
    x = np.fft.irfft(spec, n=n)
    return ((x - x.mean()) / (x.std() + 1e-12)).astype(np.float32)


# ---------------------------------------------------------------------------
# numba 合成内核 (单线程; 多进程并行渲染不同帧)
# ---------------------------------------------------------------------------
@njit(cache=True, fastmath=True)
def comp_premul(dst, src, ox, oy, opacity):
    """把预乘 RGBA 图层 src (Hs,Ws,4) 以亚像素偏移 (ox,oy) 叠到 dst (H,W,3) 上 (双线性)."""
    Hd, Wd = dst.shape[0], dst.shape[1]
    Hs, Ws = src.shape[0], src.shape[1]
    x_lo = max(0, int(np.floor(ox)))
    x_hi = min(Wd, int(np.floor(ox + Ws)) + 1)
    y_lo = max(0, int(np.floor(oy)))
    y_hi = min(Hd, int(np.floor(oy + Hs)) + 1)
    for y in range(y_lo, y_hi):
        v = y - oy
        j0 = int(np.floor(v))
        fy = v - j0
        for x in range(x_lo, x_hi):
            u = x - ox
            i0 = int(np.floor(u))
            fx = u - i0
            r = 0.0
            g = 0.0
            b = 0.0
            a = 0.0
            for dj in range(2):
                jj = j0 + dj
                if jj < 0 or jj >= Hs:
                    continue
                wy = fy if dj == 1 else 1.0 - fy
                for di in range(2):
                    ii = i0 + di
                    if ii < 0 or ii >= Ws:
                        continue
                    wgt = wy * (fx if di == 1 else 1.0 - fx)
                    r += wgt * src[jj, ii, 0]
                    g += wgt * src[jj, ii, 1]
                    b += wgt * src[jj, ii, 2]
                    a += wgt * src[jj, ii, 3]
            if a <= 1e-5:
                continue
            a *= opacity
            ia = 1.0 - a
            dst[y, x, 0] = dst[y, x, 0] * ia + r * opacity
            dst[y, x, 1] = dst[y, x, 1] * ia + g * opacity
            dst[y, x, 2] = dst[y, x, 2] * ia + b * opacity


@njit(cache=True, fastmath=True)
def comp_premul_wrapx(dst, src, ox, oy, opacity):
    """同上, 但 src 在 x 方向周期平铺 (滚动的云带)."""
    Hd, Wd = dst.shape[0], dst.shape[1]
    Hs, Ws = src.shape[0], src.shape[1]
    y_lo = max(0, int(np.floor(oy)))
    y_hi = min(Hd, int(np.floor(oy + Hs)) + 1)
    for y in range(y_lo, y_hi):
        v = y - oy
        j0 = int(np.floor(v))
        fy = v - j0
        for x in range(Wd):
            u = x - ox
            i0 = int(np.floor(u))
            fx = u - i0
            r = 0.0
            g = 0.0
            b = 0.0
            a = 0.0
            for dj in range(2):
                jj = j0 + dj
                if jj < 0 or jj >= Hs:
                    continue
                wy = fy if dj == 1 else 1.0 - fy
                for di in range(2):
                    ii = (i0 + di) % Ws
                    wgt = wy * (fx if di == 1 else 1.0 - fx)
                    r += wgt * src[jj, ii, 0]
                    g += wgt * src[jj, ii, 1]
                    b += wgt * src[jj, ii, 2]
                    a += wgt * src[jj, ii, 3]
            if a <= 1e-5:
                continue
            a *= opacity
            ia = 1.0 - a
            dst[y, x, 0] = dst[y, x, 0] * ia + r * opacity
            dst[y, x, 1] = dst[y, x, 1] * ia + g * opacity
            dst[y, x, 2] = dst[y, x, 2] * ia + b * opacity


@njit(cache=True, fastmath=True)
def comp_alpha_rows(dst, alpha, row_color, y0):
    """dst[y0:y0+h] = mix(dst, row_color[y], alpha). alpha: (h, W) 全分辨率."""
    h, w = alpha.shape
    for j in range(h):
        y = y0 + j
        if y < 0 or y >= dst.shape[0]:
            continue
        cr = row_color[j, 0]
        cg = row_color[j, 1]
        cb = row_color[j, 2]
        for x in range(w):
            a = alpha[j, x]
            if a <= 1e-4:
                continue
            ia = 1.0 - a
            dst[y, x, 0] = dst[y, x, 0] * ia + cr * a
            dst[y, x, 1] = dst[y, x, 1] * ia + cg * a
            dst[y, x, 2] = dst[y, x, 2] * ia + cb * a


@njit(cache=True, fastmath=True)
def add_light(dst, amount, color, y0):
    h, w = amount.shape
    for j in range(h):
        y = y0 + j
        if y < 0 or y >= dst.shape[0]:
            continue
        for x in range(w):
            a = amount[j, x]
            if a <= 1e-5:
                continue
            dst[y, x, 0] += color[0] * a
            dst[y, x, 1] += color[1] * a
            dst[y, x, 2] += color[2] * a


@njit(cache=True, fastmath=True)
def add_sprite(dst, sprite, cx, cy, gain, color):
    """加法叠加一个灰度光点精灵 (中心对齐, 整数定位足够)."""
    h, w = sprite.shape
    x0 = int(cx) - w // 2
    y0 = int(cy) - h // 2
    for j in range(h):
        y = y0 + j
        if y < 0 or y >= dst.shape[0]:
            continue
        for i in range(w):
            x = x0 + i
            if x < 0 or x >= dst.shape[1]:
                continue
            a = sprite[j, i] * gain
            dst[y, x, 0] += color[0] * a
            dst[y, x, 1] += color[1] * a
            dst[y, x, 2] += color[2] * a


@njit(cache=True, fastmath=True)
def finalize(src, vignette, grain, out):
    """色调 + 暗角 + 抖动噪声 -> uint8. src: (H,W,3) 线性-ish 0..1+."""
    Hd, Wd = src.shape[0], src.shape[1]
    for y in range(Hd):
        for x in range(Wd):
            v = vignette[y, x]
            gn = grain[y, x]
            for c in range(3):
                s = src[y, x, c] * v
                # 柔和肩部, 防止高光死白
                if s > 0.82:
                    s = 0.82 + (s - 0.82) / (1.0 + (s - 0.82) * 2.6)
                s = s * 255.0 + gn
                if s < 0.0:
                    s = 0.0
                elif s > 255.0:
                    s = 255.0
                out[y, x, c] = np.uint8(s + 0.5) if s < 254.5 else np.uint8(255)
    return out


def to_premul(rgb_arr, alpha):
    """(h,w,3) 颜色 + (h,w) alpha -> 预乘 RGBA float32."""
    out = np.empty(alpha.shape + (4,), np.float32)
    out[..., :3] = rgb_arr * alpha[..., None]
    out[..., 3] = alpha
    return out


def crop_layer(premul, pad=2):
    """裁掉全透明区域, 返回 (layer, x_off, y_off)."""
    a = premul[..., 3]
    ys, xs = np.nonzero(a > 1e-4)
    if ys.size == 0:
        return premul[:1, :1], 0, 0
    y0, y1 = max(0, ys.min() - pad), min(a.shape[0], ys.max() + pad + 1)
    x0, x1 = max(0, xs.min() - pad), min(a.shape[1], xs.max() + pad + 1)
    return np.ascontiguousarray(premul[y0:y1, x0:x1]), x0, y0
