"""混响 / 均衡 / 压缩 / 限幅 / 响度 —— 以及保证无缝循环的"循环折叠"工具."""
from __future__ import annotations

import numpy as np
import pyloudnorm as pyln
from numba import njit
from scipy import signal
from scipy.ndimage import minimum_filter1d, uniform_filter1d

from .instruments import SR


# ---------------------------------------------------------------------------
# 循环工具: 把超出循环长度的尾音折回开头, 使音频首尾无缝
# ---------------------------------------------------------------------------
def fold_loop(x: np.ndarray, L: int) -> np.ndarray:
    """x: (..., N) with N >= L. 把 [L:] 的部分叠加回 [0:] (可多圈)."""
    out = x[..., :L].copy()
    pos = L
    while pos < x.shape[-1]:
        seg = x[..., pos:pos + L]
        out[..., :seg.shape[-1]] += seg
        pos += L
    return out


def add_wrapped(buf: np.ndarray, start: int, sig: np.ndarray):
    """把信号加到循环缓冲 buf (2, L) 中, 起点可以为负或超出, 自动环绕."""
    L = buf.shape[-1]
    start %= L
    n = sig.shape[-1]
    pos = 0
    while pos < n:
        s = (start + pos) % L
        k = min(L - s, n - pos)
        buf[..., s:s + k] += sig[..., pos:pos + k]
        pos += k


def pan_gains(pan: float):
    th = (np.clip(pan, -1, 1) + 1.0) * np.pi / 4.0
    return np.cos(th), np.sin(th)


def to_stereo(x: np.ndarray, pan: float, width_delay_ms: float = 0.0) -> np.ndarray:
    gl, gr = pan_gains(pan)
    if width_delay_ms <= 0:
        return np.stack([x * gl, x * gr])
    d = int(width_delay_ms * 1e-3 * SR)
    r = np.concatenate([np.zeros(d), x[:-d]]) if d > 0 else x
    return np.stack([x * gl, r * gr])


# ---------------------------------------------------------------------------
# 均衡 (RBJ biquads)
# ---------------------------------------------------------------------------
def _peak(f0, gain_db, q):
    A = 10 ** (gain_db / 40)
    w = 2 * np.pi * f0 / SR
    al = np.sin(w) / (2 * q)
    b = np.array([1 + al * A, -2 * np.cos(w), 1 - al * A])
    a = np.array([1 + al / A, -2 * np.cos(w), 1 - al / A])
    return np.concatenate([b / a[0], a / a[0]])


def _shelf(f0, gain_db, high=True, s=0.8):
    A = 10 ** (gain_db / 40)
    w = 2 * np.pi * f0 / SR
    al = np.sin(w) / 2 * np.sqrt((A + 1 / A) * (1 / s - 1) + 2)
    c = np.cos(w)
    sq = 2 * np.sqrt(A) * al
    if high:
        b = [A * ((A + 1) + (A - 1) * c + sq), -2 * A * ((A - 1) + (A + 1) * c), A * ((A + 1) + (A - 1) * c - sq)]
        a = [(A + 1) - (A - 1) * c + sq, 2 * ((A - 1) - (A + 1) * c), (A + 1) - (A - 1) * c - sq]
    else:
        b = [A * ((A + 1) - (A - 1) * c + sq), 2 * A * ((A - 1) - (A + 1) * c), A * ((A + 1) - (A - 1) * c - sq)]
        a = [(A + 1) + (A - 1) * c + sq, -2 * ((A - 1) + (A + 1) * c), (A + 1) + (A - 1) * c - sq]
    b = np.array(b)
    a = np.array(a)
    return np.concatenate([b / a[0], a / a[0]])


def eq(x: np.ndarray, bands) -> np.ndarray:
    """bands: [("peak", f, dB, Q) | ("hs", f, dB) | ("ls", f, dB) | ("hp", f) | ("lp", f)]"""
    sos = []
    for b in bands:
        if b[0] == "peak":
            sos.append(_peak(b[1], b[2], b[3]))
        elif b[0] == "hs":
            sos.append(_shelf(b[1], b[2], True))
        elif b[0] == "ls":
            sos.append(_shelf(b[1], b[2], False))
        elif b[0] == "hp":
            sos.extend(signal.butter(2, b[1], btype="high", fs=SR, output="sos"))
        elif b[0] == "lp":
            sos.extend(signal.butter(2, b[1], btype="low", fs=SR, output="sos"))
    return signal.sosfilt(np.array(sos), x, axis=-1)


def eq_circular(x: np.ndarray, bands) -> np.ndarray:
    """对循环信号做 IIR 滤波: 先拼接一圈让滤波器进入稳态, 再取后一圈."""
    L = x.shape[-1]
    y = eq(np.concatenate([x, x], axis=-1), bands)
    return y[..., L:]


# ---------------------------------------------------------------------------
# 合成混响脉冲 (像云雾中的大空间: 低频长, 高频短)
# ---------------------------------------------------------------------------
def make_ir(seconds=6.5, predelay=0.022, seed=7,
            rt=((63, 4.6), (125, 4.6), (250, 4.4), (500, 4.0), (1000, 3.6), (2000, 3.0), (4000, 2.3), (8000, 1.6), (16000, 1.0))):
    rng = np.random.default_rng(seed)
    n = int(seconds * SR)
    t = np.arange(n) / SR
    ir = np.zeros((2, n))
    edges = [20] + [np.sqrt(rt[i][0] * rt[i + 1][0]) for i in range(len(rt) - 1)] + [23000]
    for ch in range(2):
        noise = rng.standard_normal(n)
        acc = np.zeros(n)
        for i, (fc, t60) in enumerate(rt):
            lo, hi = edges[i], min(edges[i + 1], 0.49 * SR)
            sos = signal.butter(2, [lo, hi], btype="band", fs=SR, output="sos")
            acc += signal.sosfilt(sos, noise) * np.exp(-6.91 * t / t60)
        # 早期反射
        for _ in range(14):
            d = rng.uniform(0.006, 0.085)
            g = rng.uniform(0.2, 0.6) * np.exp(-d / 0.05) * rng.choice([-1, 1])
            acc[int(d * SR)] += g * 3.0
        fade = np.minimum(1.0, t / 0.012) ** 2  # 去掉过硬的首部
        ir[ch] = acc * fade
    d = int(predelay * SR)
    ir = np.concatenate([np.zeros((2, d)), ir[:, :-d]], axis=1)
    ir /= np.sqrt(np.sum(ir ** 2) / 2)
    return ir


def reverb_circular(x: np.ndarray, ir: np.ndarray) -> np.ndarray:
    """循环卷积混响: 尾巴自然流回开头, 循环播放时无断点."""
    L = x.shape[-1]
    out = np.zeros_like(x)
    for ch in range(2):
        y = signal.oaconvolve(x[ch], ir[ch])
        out[ch] = fold_loop(y[None, :], L)[0]
    return out


# ---------------------------------------------------------------------------
# 压缩 / 限幅 / 响度
# ---------------------------------------------------------------------------
def _env_follow(level, attack, release):
    """一阶包络 (attack/release 秒). 用 numpy 向量化的近似: 两段 lfilter 取较大者."""
    a_att = np.exp(-1.0 / (attack * SR))
    a_rel = np.exp(-1.0 / (release * SR))
    fast = signal.lfilter([1 - a_att], [1, -a_att], level)
    slow = signal.lfilter([1 - a_rel], [1, -a_rel], level)
    return np.maximum(fast, slow)


def compress(x, threshold_db=-22.0, ratio=1.8, attack=0.04, release=0.45, knee_db=6.0):
    mono = np.sqrt(np.mean(x ** 2, axis=0))
    env = np.sqrt(_env_follow(mono ** 2, attack, release) + 1e-12)
    lvl = 20 * np.log10(env + 1e-9)
    over = lvl - threshold_db
    gr = np.where(over <= -knee_db / 2, 0.0,
                  np.where(over >= knee_db / 2, over * (1 - 1 / ratio),
                           (1 - 1 / ratio) * (over + knee_db / 2) ** 2 / (2 * knee_db)))
    g = 10 ** (-gr / 20)
    return x * g


@njit(cache=True)
def _release_smooth(g, a):
    y = np.empty_like(g)
    prev = 1.0
    for i in range(g.size):
        v = a * prev + (1.0 - a) * g[i]
        if g[i] < v:
            v = g[i]
        y[i] = v
        prev = v
    return y


def limit(x, ceiling_db=-1.2, lookahead=0.005, release=0.12):
    """前瞻峰值限幅 (以 4 倍过采样估计真峰值)."""
    ceil = 10 ** (ceiling_db / 20)
    up = signal.resample_poly(x, 4, 1, axis=-1)
    n = x.shape[-1]
    peak = np.max(np.abs(up[:, : 4 * n]), axis=0).reshape(-1, 4).max(axis=1)
    req = np.minimum(1.0, ceil / (peak + 1e-12))
    la = max(1, int(lookahead * SR))
    g = minimum_filter1d(req, size=2 * la + 1)
    g = _release_smooth(g, float(np.exp(-1.0 / (release * SR))))
    g = uniform_filter1d(g, size=la + 1)
    return x * g


def loudness(x) -> float:
    meter = pyln.Meter(SR)
    return float(meter.integrated_loudness(x.T))


def true_peak_db(x) -> float:
    up = signal.resample_poly(x, 4, 1, axis=-1)
    return float(20 * np.log10(np.max(np.abs(up)) + 1e-12))
