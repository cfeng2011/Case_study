#!/usr/bin/env python3
"""《云阙》灯影版 —— 程序合成的古风纯音乐（古筝、古琴、箫、笙、编钟），192.0 s 无缝循环，48 kHz。

全部声音由算法生成，不使用任何采样：
- 古筝 / 古琴：扩展 Karplus-Strong 弦模型（numba）。三阶拉格朗日分数延时可以连续改变音高，
  所以能做揉弦、按音、回滑、摇指、绰注、上下走手音；琴体共鸣用频域 EQ。
- 古琴泛音、编钟：加法合成（编钟为非谐分音 + 拍频）。
- 箫：带颤音、倚音、气声与吐音起奏的谐波振荡器。
- 笙：双簧片波表合奏，随 8 秒（两小节）的呼吸起伏。
- 混响：合成冲激响应（分频段衰减）的环形卷积。
整首在 192 s 的环形缓冲区里渲染：越过结尾的余音会绕回开头，因此首尾天然无缝。

用法：python music.py yunque_dengying.wav [--spectro spec.png] [--lufs -16]
"""
import argparse
import math
import sys
import time
import wave

import numpy as np
from numba import njit

SR = 48000
LOOP = 192.0
N = int(round(LOOP * SR))          # 9 216 000 个采样，正好一圈
RNG = np.random.default_rng(20261203)


def mtof(m):
    return 440.0 * 2.0 ** ((np.asarray(m, dtype=np.float64) - 69.0) / 12.0)


_PC = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def nm(s):
    if not isinstance(s, str):
        return s
    acc, i = 0, 1
    if s[1] == '#':
        acc, i = 1, 2
    elif s[1] == 'b':
        acc, i = -1, 2
    return 12 * (int(s[i:]) + 1) + _PC[s[0]] + acc


def coef(tau):
    return 1.0 - math.exp(-1.0 / (tau * SR))


# ============================================================================
# 速度图：♩=60，每个四小节乐句的起点钉在给定时刻；乐句内部前略紧、句尾略宽（极轻的弹性）
# ============================================================================
PHRASE_T = [0.1, 16.1, 32.1, 48.1, 64.1, 80.1, 96.1, 112.1, 128.1, 144.1, 160.1, 176.2, 192.1]


def TB(b):
    p = min(max(int(b // 16), 0), 11)
    x = (b - 16 * p) / 16.0
    a = 0.025
    w = x + a * (x ** 3 - x)
    return PHRASE_T[p] + (PHRASE_T[p + 1] - PHRASE_T[p]) * w


def T(bar, beat=0.0):
    return TB((bar - 1) * 4 + beat)


def Tc(bar, beat=0.0):
    k = (bar - 1) // 48
    return T(bar - 48 * k, beat) + LOOP * k


# ============================================================================
# 底层工具
# ============================================================================
@njit(cache=False)
def ks_core(x, D, g, b):
    n = x.shape[0]
    buf = np.zeros(4096)
    mask = 4095
    y = np.zeros(n)
    lp = 0.0
    w = 0
    for i in range(n):
        pos = w - D[i]
        fi = math.floor(pos)
        f = pos - fi
        i0 = int(fi)
        xm1 = buf[(i0 - 1) & mask]
        x0 = buf[i0 & mask]
        x1 = buf[(i0 + 1) & mask]
        x2 = buf[(i0 + 2) & mask]
        d = (xm1 * (-f * (f - 1.0) * (f - 2.0) / 6.0)
             + x0 * ((f + 1.0) * (f - 1.0) * (f - 2.0) / 2.0)
             + x1 * (-(f + 1.0) * f * (f - 2.0) / 2.0)
             + x2 * ((f + 1.0) * f * (f - 1.0) / 6.0))
        lp = (1.0 - b) * d + b * lp
        v = x[i] + g[i] * lp
        buf[w] = v
        y[i] = v
        w = (w + 1) & mask
    return y


@njit(cache=False)
def onepole_asym(x, a_up, a_dn):
    y = np.empty_like(x)
    s = 0.0
    for i in range(x.shape[0]):
        v = x[i]
        a = a_up if v > s else a_dn
        s += a * (v - s)
        y[i] = s
    return y


def bandpass_fft(x, lo, hi, order=4):
    n = x.shape[-1]
    f = np.fft.rfftfreq(n, 1 / SR)
    f[0] = 1e-3
    m = np.ones_like(f)
    if lo:
        m /= 1 + (lo / f) ** order
    if hi:
        m /= 1 + (f / hi) ** order
    return np.fft.irfft(np.fft.rfft(x) * m, n)


def slow_noise(n, rate_hz):
    k = int(n / SR * rate_hz) + 4
    pts = RNG.standard_normal(k)
    return np.interp(np.arange(n) / SR * rate_hz, np.arange(k), pts)


def pitch_path(n, t0, segs):
    """segs: [(时刻 s, 音高, 滑音时长 s)]，升余弦滑音；返回长度 n 的数组（数组起点时刻 t0）。"""
    segs = sorted(segs, key=lambda s: s[0])
    out = np.empty(n)
    idx = [max(0, min(n, int(round((s[0] - t0) * SR)))) for s in segs] + [n]
    cur = segs[0][1]
    out[:idx[0]] = cur
    for k, (_, val, gl) in enumerate(segs):
        i0, i1 = idx[k], idx[k + 1]
        if i1 <= i0:
            cur = val
            continue
        tt = np.arange(i1 - i0) / SR
        s = 0.5 - 0.5 * np.cos(np.pi * np.clip(tt / gl, 0, 1)) if gl > 0 else np.ones_like(tt)
        out[i0:i1] = cur + (val - cur) * s
        cur = out[i1 - 1]
    return out


def biquad_resp(freqs, kind, f0, q=0.707, gain_db=0.0):
    w0 = 2 * np.pi * f0 / SR
    cw, sw = math.cos(w0), math.sin(w0)
    A = 10 ** (gain_db / 40)
    alpha = sw / (2 * q)
    if kind == 'peak':
        b = [1 + alpha * A, -2 * cw, 1 - alpha * A]
        a = [1 + alpha / A, -2 * cw, 1 - alpha / A]
    elif kind == 'hp':
        b = [(1 + cw) / 2, -(1 + cw), (1 + cw) / 2]
        a = [1 + alpha, -2 * cw, 1 - alpha]
    elif kind == 'lp':
        b = [(1 - cw) / 2, 1 - cw, (1 - cw) / 2]
        a = [1 + alpha, -2 * cw, 1 - alpha]
    elif kind in ('highshelf', 'lowshelf'):
        al = sw / 2 * math.sqrt(2)
        sA = math.sqrt(A)
        if kind == 'highshelf':
            b = [A * ((A + 1) + (A - 1) * cw + 2 * sA * al), -2 * A * ((A - 1) + (A + 1) * cw), A * ((A + 1) + (A - 1) * cw - 2 * sA * al)]
            a = [(A + 1) - (A - 1) * cw + 2 * sA * al, 2 * ((A - 1) - (A + 1) * cw), (A + 1) - (A - 1) * cw - 2 * sA * al]
        else:
            b = [A * ((A + 1) - (A - 1) * cw + 2 * sA * al), 2 * A * ((A - 1) - (A + 1) * cw), A * ((A + 1) - (A - 1) * cw - 2 * sA * al)]
            a = [(A + 1) + (A - 1) * cw + 2 * sA * al, -2 * ((A - 1) + (A + 1) * cw), (A + 1) + (A - 1) * cw - 2 * sA * al]
    else:
        raise ValueError(kind)
    z1 = np.exp(-1j * 2 * np.pi * freqs / SR)
    z2 = z1 * z1
    return (b[0] + b[1] * z1 + b[2] * z2) / (a[0] + a[1] * z1 + a[2] * z2)


def filt_resp(specs):
    F = np.fft.rfftfreq(N, 1 / SR)
    H = np.ones(F.shape, np.complex128)
    for s in specs:
        H *= biquad_resp(F, *s)
    return H


def apply_resp(x, H):
    """x: (2,N) 环形缓冲。频域相乘 = IIR 的周期稳态解，首尾无缝。"""
    for c in range(x.shape[0]):
        x[c] = np.fft.irfft(np.fft.rfft(x[c].astype(np.float64)) * H, N).astype(np.float32)


class Bus:
    def __init__(self, name):
        self.name = name
        self.x = np.zeros((2, N), np.float32)

    def add(self, t, sig, pan=0.0):
        if sig.ndim == 1:
            a = (pan + 1) * np.pi / 4
            sig = np.stack([sig * math.cos(a), sig * math.sin(a)])
        i0 = int(round(t * SR)) % N
        L = min(sig.shape[1], N)
        e = i0 + L
        if e <= N:
            self.x[:, i0:e] += sig[:, :L]
        else:
            k = N - i0
            self.x[:, i0:] += sig[:, :k]
            self.x[:, :e - N] += sig[:, k:L]


# ============================================================================
# 乐器
# ============================================================================
def ks_exc(P, v, fc, pos):
    L = max(8, int(P))
    e = onepole_asym(RNG.standard_normal(L + 64), coef(1 / (2 * np.pi * fc)), coef(1 / (2 * np.pi * fc)))[64:]
    e = e - e.mean()
    d = max(1, int(round(pos * L)))
    e2 = e.copy()
    e2[d:] -= e[:-d]
    e2 -= e2.mean()
    r = max(2, L // 10)
    w = np.ones(L)
    w[:r] = 0.5 - 0.5 * np.cos(np.pi * np.arange(r) / r)
    w[-r:] = w[:r][::-1]
    e2 *= w
    return e2 * (v / (np.sqrt(np.mean(e2 ** 2)) + 1e-12))


def ks_note(m0, dur, plucks, curve=None, T60=5.0, b=0.2, fc=6000.0, pos=0.15, slide_damp=0.0, fade=0.06):
    """m0：弦的音高（midi）；curve：相对 m0 的半音偏移（每采样）；plucks：[(相对时刻 s, 力度)]"""
    n = int(dur * SR)
    f0 = float(mtof(m0))
    c = curve if curve is not None else np.zeros(n)
    f = f0 * 2.0 ** (c / 12.0)
    w = 2 * np.pi * f / SR
    D = SR / f - np.arctan2(b * np.sin(w), 1 - b * np.cos(w)) / w
    w0 = 2 * np.pi * f0 / SR
    H0 = (1 - b) / math.sqrt(1 - 2 * b * math.cos(w0) + b * b)
    G = 10.0 ** (-3.0 / (T60 * f0))
    g = np.full(n, min(G / H0, 0.999995))
    if slide_damp > 0:
        dc = np.abs(np.gradient(c)) * SR
        g *= 1 - slide_damp * (220.0 / f0) * np.minimum(dc, 40.0)
    x = np.zeros(n)
    for (tr, v) in plucks:
        i = int(tr * SR)
        if i >= n:
            continue
        e = ks_exc(SR / f[i], v, fc, pos)
        L = min(len(e), n - i)
        x[i:i + L] += e[:L]
    y = ks_core(x, D, g, float(b))
    k = int(fade * SR)
    if k > 0:
        y[-k:] *= np.linspace(1, 0, k) ** 2
    return y


def pick_click(v, ms=5.0, tau=0.0012, amp=0.05):
    n = int(ms / 1000 * SR)
    e = np.diff(RNG.standard_normal(n + 1))
    return e * np.exp(-np.arange(n) / (tau * SR)) * amp * v


def harmonic_tone(m, v, dur=6.5):
    """古琴泛音：近乎纯净的分音，清亮如磬。"""
    f = float(mtof(m))
    n = int(dur * SR)
    t = np.arange(n) / SR
    y = np.zeros(n)
    for k, a, T60 in ((1, 1.0, 6.0), (2, 0.20, 3.0), (3, 0.07, 1.6), (4, 0.025, 0.9)):
        fk = k * f * (1 + 0.00015 * k * k)
        if fk > 15000:
            break
        y += a * np.sin(2 * np.pi * fk * t + RNG.random() * 6.28) * np.exp(-6.91 * t / (T60 * (523 / f) ** 0.3))
    y *= (1 - np.exp(-t / 0.0015)) * v
    c = pick_click(v, 3, 0.0006, 0.04)
    y[:len(c)] += c
    return y


def bell_tone(m, v, side=1.19, side_amp=0.1, dur=9.0):
    """编钟：非谐分音 + 成对分音的拍频 + 木槌击打声。"""
    f = float(mtof(m))
    n = int(dur * SR)
    t = np.arange(n) / SR
    L = np.zeros(n)
    R = np.zeros(n)
    parts = [(0.5, 0.28, 7.0), (1.0, 1.0, 5.0), (side, side_amp, 3.8), (1.5, 0.10, 2.6), (2.0, 0.25, 2.6),
             (2.42, 0.14, 1.8), (2.98, 0.09, 1.3), (4.07, 0.05, 0.8), (5.36, 0.035, 0.5)]
    for k, (r, a, T60) in enumerate(parts):
        fk = f * r
        if fk > 12000:
            continue
        beat = 0.55 + 0.22 * k
        dec = np.exp(-6.91 * t / T60)
        s1 = np.sin(2 * np.pi * (fk - beat / 2) * t + RNG.random() * 6.28)
        s2 = np.sin(2 * np.pi * (fk + beat / 2) * t + RNG.random() * 6.28)
        L += a * dec * (0.62 * s1 + 0.38 * s2)
        R += a * dec * (0.38 * s1 + 0.62 * s2)
    att = 1 - np.exp(-t / 0.003)
    out = np.stack([L, R]) * att * v * 0.5
    ns = int(0.03 * SR)
    thump = bandpass_fft(RNG.standard_normal(ns), 80, 900, 2) * np.exp(-np.arange(ns) / (0.006 * SR)) * 0.15 * v
    out[:, :ns] += thump
    return out


SHENG_TAB = {}


def sheng_table(m):
    if m not in SHENG_TAB:
        f0 = float(mtof(m))
        K = int(min(24, 4500 / f0))
        ph = np.arange(4096) / 4096
        w = np.zeros(4096)
        for k in range(1, K + 1):
            w += k ** -1.5 * (1.25 if k % 2 else 1.0) * np.sin(2 * np.pi * k * ph + 0.3 * k)
        w /= np.abs(w).max()
        SHENG_TAB[m] = np.append(w, w[0])
    return SHENG_TAB[m]


# ============================================================================
# 乐谱
# ============================================================================
THEME = [
    [(2, 'A4'), (1, 'B4'), (1, 'D5')],
    [(3, 'E5'), (0.5, 'D5'), (0.5, 'B4')],
    [(1.5, 'A4'), (0.5, 'B4'), (1, 'A4'), (1, 'F#4')],
    [(4, 'E4')],
    [(2, 'A4'), (1, 'B4'), (1, 'D5')],
    [(1.5, 'E5'), (0.5, 'F#5'), (2, 'A5')],
    [(1, 'F#5'), (1, 'E5'), (1, 'D5'), (1, 'B4')],
    [(4, 'D5')],
    [(2, 'F#5'), (1, 'A5'), (1, 'B5')],
    [(2, 'A5'), (1, 'F#5'), (1, 'E5')],
    [(1.5, 'D5'), (0.5, 'E5'), (1, 'F#5'), (1, 'A5')],
    [(4, 'E5')],
    [(2, 'D5'), (1, 'B4'), (1, 'A4')],
    [(1.5, 'B4'), (0.5, 'D5'), (2, 'E5')],
    [(1, 'A4'), (1, 'B4'), (1, 'F#4'), (1, 'E4')],
    [(4, 'D4')],
]
CH_THEME = ['D', 'A', 'Bm', 'E', 'D', 'Bm', 'A', 'D', 'Bm', 'D', 'E', 'A', 'Bm', 'E', 'A', 'D']
CH_C = ['Bm', 'Bm', 'E', 'E', 'E', 'Bm', 'E', 'Bm']
CH_PC = {'D': (2, 9, 4, 6), 'A': (9, 4, 11), 'Bm': (11, 6, 2, 9), 'E': (4, 11, 6, 9)}
CH_ROOT = {'D': 2, 'A': 9, 'Bm': 11, 'E': 4}
GZ_STR = [m for m in range(38, 87) if (m - 2) % 12 in (0, 2, 4, 7, 9)]   # 古筝 21 弦：D2…D6，D 宫五声


def bar_chord(bar):
    bar = (bar - 1) % 48 + 1
    if bar <= 4:
        return 'D'
    if bar <= 6:
        return 'Bm'
    if bar <= 8:
        return 'A'
    if bar <= 24:
        return CH_THEME[bar - 9]
    if bar <= 32:
        return CH_C[bar - 25]
    if bar <= 36:
        return CH_THEME[bar - 33]
    if bar <= 40:
        return CH_THEME[8 + bar - 37]
    if bar <= 44:
        return CH_THEME[12 + bar - 41]
    return 'D'


def ch_tones(ch, lo, hi):
    pcs = CH_PC[ch]
    return [m for m in GZ_STR if lo <= m <= hi and m % 12 in pcs]


def ch_bass(ch, lo=38):
    return min(m for m in GZ_STR if m >= lo and m % 12 == CH_ROOT[ch])


# ---------------- 古筝 ----------------
GZ = []


def gz(t, s, v, dur=3.0, curve=None, plucks=None):
    GZ.append(dict(t=float(t), s=int(s), plucks=plucks if plucks is not None else [(0.0, float(v))], curve=curve, dur=float(dur)))


def hum(v, sd=0.1):
    return float(max(0.05, v * (1 + sd * RNG.standard_normal())))


def gliss(t0, t1, lo, hi, v0, v1, up=True, p=1.0, dur=3.5):
    strs = [m for m in GZ_STR if lo <= m <= hi]
    if not up:
        strs = strs[::-1]
    k = len(strs)
    for i, s in enumerate(strs):
        u = i / (k - 1)
        gz(t0 + (t1 - t0) * u ** p + RNG.normal(0, 0.004), s, hum(v0 + (v1 - v0) * u, 0.08), dur=dur)


def c_vib(depth=0.3, rate=5.5, start=0.25):
    def f(t):
        r = np.clip((t - start) / 0.45, 0, 1)
        return depth * r * (0.5 - 0.5 * np.cos(2 * np.pi * rate * np.maximum(t - start, 0)))
    return f


def c_bendback(t_up, t_dn, amt=2.0, gl=0.3):
    def f(t):
        s1 = 0.5 - 0.5 * np.cos(np.pi * np.clip((t - t_up) / gl, 0, 1))
        s2 = 0.5 - 0.5 * np.cos(np.pi * np.clip((t - t_dn) / gl, 0, 1))
        return amt * (s1 - s2)
    return f


def c_press(amt=1.0):
    def f(t):
        return amt - 0.35 * amt * np.exp(-t / 0.035)
    return f


def trem(dur, v, rate=13.0):
    ts = np.arange(0, max(dur - 0.08, 0.1), 1 / rate)
    out = []
    for i, t in enumerate(ts):
        u = t / ts[-1] if len(ts) > 1 else 0
        out.append((float(t + (RNG.normal(0, 0.004) if i else 0.0)), hum(v * (0.72 + 0.28 * math.sin(math.pi * u)), 0.1)))
    return out


def gz_pattern(bar, kind, vel=1.0):
    ch = bar_chord(bar)
    b0 = (bar - 1) * 4
    bass = ch_bass(ch)
    seq = []
    ring = 2.6
    if kind in ('q', 'qh'):
        lo = 74 if kind == 'qh' else 57
        tones = ch_tones(ch, lo, 88)
        st = int(RNG.integers(0, 2))
        bm = bass + 12 if kind == 'qh' else bass
        seq = [(0, bm, 0.40)] + [(k, tones[min(st + k - 1, len(tones) - 1)], 0.29) for k in (1, 2, 3)]
        ring = 3.0
    elif kind in ('e', 'eh'):
        tones = ch_tones(ch, bass + (19 if kind == 'eh' else 12), 86)
        idx = [0, 1, 2, 3, 4, 3, 1]
        seq = [(0, bass, 0.38)] + [(0.5 * (k + 1), tones[min(i, len(tones) - 1)], 0.27 + 0.03 * (k == 3)) for k, i in enumerate(idx)]
        ring = 2.2
    elif kind == 's':
        tones = ch_tones(ch, bass + 7, 86)
        idx = list(range(8)) + list(range(6, -1, -1))
        seq = [(0, bass, 0.40)] + [(0.25 * (k + 1), tones[min(i, len(tones) - 1)], 0.25 + 0.06 * (k % 4 == 3)) for k, i in enumerate(idx)]
        ring = 1.7
    elif kind == 'roll':
        tones = [bass] + ch_tones(ch, bass + 7, 79)
        seq = [(0.07 * k, m, 0.34 - 0.012 * k) for k, m in enumerate(tones)]
        ring = 5.0
    for bt, m, v in seq:
        dur = 4.5 if m == bass and bt == 0 else ring
        gz(TB(b0 + bt) + RNG.normal(0, 0.006), m, hum(v * vel), dur=dur)


C_MEL = [
    (25, 0, 2, 'B4', 'vib'), (25, 2, 1, 'A4', ''), (25, 3, 1, 'F#4', ''),
    (26, 0, 1.5, 'E4', 'vib'), (26, 1.5, 0.5, 'F#4', ''), (26, 2, 2, 'A4', 'trem'),
    (27, 0, 1, 'B4', ''), (27, 1, 1, 'D5', ''), (27, 2, 1, 'B4', ''), (27, 3, 0.5, 'A4', ''), (27, 3.5, 0.5, 'F#4', ''),
    (28, 0, 3, 'E4', 'bendback'),
    (29, 0, 1, 'F#4', ''), (29, 1, 1, 'A4', ''), (29, 2, 2, 'B4', 'trem'),
    (30, 0, 1.5, 'D5', 'vib'), (30, 1.5, 0.5, 'B4', ''), (30, 2, 1, 'A4', ''), (30, 3, 1, 'F#4', ''),
    (31, 0, 1, 'E4', ''), (31, 1, 1, 'G4', 'press'), (31, 2, 1, 'F#4', ''), (31, 3, 1, 'E4', 'vib'),
    (32, 0, 4, 'B3', 'vib'),
]
C_BASS = [(25, 0, 'B2'), (26, 2, 'E2'), (27, 0, 'E3'), (28, 0, 'E2'), (29, 0, 'E2'), (30, 0, 'B2'), (31, 0, 'E2'), (32, 0, 'B2')]

ARP = {9: 'q', 10: 'q', 11: 'q', 12: 'q', 13: 'e', 14: 'e', 15: 'e', 16: 'roll', 17: 'eh', 18: 'eh', 19: 'eh', 20: 'eh',
       21: 'e', 22: 'e', 23: 'q', 24: 'roll', 33: 'qh', 34: 'qh', 35: 'qh', 36: 'qh', 37: 's', 38: 's', 39: 's', 40: 's',
       41: 'e', 42: 'e', 43: 'q', 44: 'roll'}


def arp_vel(bar):
    if bar <= 12:
        return 0.85
    if bar <= 16:
        return 0.95
    if bar <= 20:
        return 1.05
    if bar <= 24:
        return 0.9
    if bar <= 36:
        return 0.8
    if bar <= 40:
        return 1.15
    return 0.85


def build_guzheng():
    for bar, kind in ARP.items():
        gz_pattern(bar, kind, arp_vel(bar))
    for bar, beat, d, name, tech in C_MEL:
        t, te = T(bar, beat), T(bar, beat + d)
        m = nm(name)
        v = hum(0.52, 0.06)
        ring = te - t + 1.8
        if tech == 'press':
            gz(t, m - 1, v, ring, curve=c_press(1.0))
        elif tech == 'vib':
            gz(t, m, v, ring, curve=c_vib())
        elif tech == 'trem':
            gz(t, m, v, te - t + 0.7, plucks=trem(te - t, 0.36))
        elif tech == 'bendback':
            gz(t, m, v, ring, curve=c_bendback(T(bar, beat + 1) - t, T(bar, beat + 2) - t))
        else:
            gz(t, m, v, ring)
    for bar, beat, name in C_BASS:
        gz(T(bar, beat), nm(name), hum(0.30), dur=4.5)
    # 刮奏
    gliss(31.2, 32.0, nm('D3'), nm('D6'), 0.16, 0.48, up=True, p=1.3)
    gliss(143.2, 144.0, nm('D2'), nm('D6'), 0.18, 0.58, up=True, p=1.3)
    gliss(176.2, 177.9, nm('D3'), nm('D6'), 0.55, 0.26, up=False, p=1.0, dur=4.0)
    gz(T(45, 2.2), nm('D2'), 0.32, dur=6.0)
    gz(T(45, 2.6), nm('A2'), 0.24, dur=6.0)


def render_guzheng(bus):
    GZ.sort(key=lambda e: e['t'])
    nxt = {}
    for e in reversed(GZ):     # 同一根弦再弹时，前一个音被止住
        if e['s'] in nxt:
            e['dur'] = min(e['dur'], max(0.12, nxt[e['s']] - e['t'] + 0.05))
        nxt[e['s']] = e['t']
    for e in GZ:
        f0 = float(mtof(e['s']))
        T60 = float(np.clip(6.5 * (196 / f0) ** 0.55, 1.5, 9.0))
        b = float(np.clip(0.16 * (196 / f0) ** 0.35, 0.04, 0.35))
        n = int(e['dur'] * SR)
        c = e['curve'](np.arange(n) / SR) if e['curve'] else None
        vmax = max(v for _, v in e['plucks'])
        y = ks_note(e['s'], e['dur'], e['plucks'], curve=c, T60=T60, b=b, fc=2500 + 6500 * vmax, pos=0.16, fade=0.08)
        for tr, v in e['plucks']:
            ck = pick_click(v)
            i = int(tr * SR)
            L = min(len(ck), n - i)
            if L > 0:
                y[i:i + L] += ck[:L]
        bus.add(e['t'], y, pan=-0.45 + 0.5 * (e['s'] - 38) / 48)


# ---------------- 古琴 ----------------
GQ = []
HQ = []


def gq_g(bar, beat, name, v, path=(), vib=(), chuo=None, dur_beats=1.0, ring=1.4, cuo=None):
    """一次弹弦 + 之后的走手音。path: [(相对拍, 音名, 滑音秒)]；vib: [(起拍, 止拍, 深度半音, 速率Hz)]"""
    t = T(bar, beat)
    m = nm(name)
    segs = [(0.0, m, 0.0)] if chuo is None else [(0.0, m + chuo, 0.0), (0.0, m, 0.2)]
    for db, nn, gl in path:
        segs.append((T(bar, beat + db) - t, nm(nn), gl))
    vibs = [(T(bar, beat + a) - t, T(bar, beat + b) - t, dep, rate) for a, b, dep, rate in vib]
    end = T(bar, beat + dur_beats) - t + ring
    GQ.append(dict(t=t, m=m, v=v, segs=segs, vib=vibs, dur=end, open_=False))
    if cuo:
        GQ.append(dict(t=t + 0.014, m=nm(cuo), v=v * 0.75, segs=None, vib=[], dur=end + 1.5, open_=True))


def gq_open(bar, beat, name, v, dur=7.5):
    GQ.append(dict(t=T(bar, beat), m=nm(name), v=v * 0.85, segs=None, vib=[], dur=dur, open_=True))


def build_guqin():
    # 散音（低音空弦）
    for bar, name, v in [(1, 'D2', 0.40), (3, 'A2', 0.30), (5, 'B2', 0.32), (7, 'A2', 0.30),
                         (9, 'D2', 0.40), (11, 'B2', 0.36), (13, 'D2', 0.38), (15, 'A2', 0.36), (17, 'B2', 0.40),
                         (19, 'E2', 0.38), (21, 'B2', 0.38), (23, 'A2', 0.36), (24, 'D2', 0.34), (45, 'D2', 0.42)]:
        gq_open(bar, 0, name, v)
    # 泛音
    harm = [(1, 0, 'A5', .40), (1, 2, 'B5', .32), (1, 3, 'D6', .32), (2, 0, 'E6', .38), (2, 2.5, 'D6', .28), (2, 3, 'B5', .30),
            (3, 0, 'A5', .36), (3, 3, 'F#5', .28), (4, 0, 'E5', .34), (5, 0, 'A5', .38), (5, 1.5, 'B5', .28), (5, 2, 'D6', .32),
            (6, 0, 'E6', .36), (6, 2, 'F#6', .30), (6, 3, 'E6', .28), (7, 0, 'D6', .34), (7, 2, 'B5', .30), (8, 0, 'A5', .32),
            (28, 2, 'B5', .22), (28, 3, 'F#5', .20), (32, 1.5, 'F#5', .22), (32, 3, 'B5', .22),
            (45, 2, 'D6', .26), (46, 0, 'B5', .26), (46, 2, 'A5', .24), (47, 0, 'E5', .24), (47, 2, 'F#5', .22)]
    for bar, beat, name, v in harm:
        HQ.append((T(bar, beat) + RNG.normal(0, 0.01), nm(name), v))
    # B'1：主题第一句（低八度），走手音
    v = 0.55
    gq_g(33, 0, 'A3', v, path=[(2, 'B3', 0.18)], vib=[(0.5, 1.9, 0.10, 4.0)], dur_beats=3)
    gq_g(33, 3, 'D4', v * 0.9)
    gq_g(34, 0, 'E4', v, chuo=-2, path=[(3, 'D4', 0.12)], vib=[(0.8, 2.8, 0.12, 3.8)], dur_beats=3.5)
    gq_g(34, 3.5, 'B3', v * 0.85)
    gq_g(35, 0, 'A3', v, path=[(1.5, 'B3', 0.12), (2, 'A3', 0.15)], vib=[(2.2, 2.9, 0.08, 4.0)], dur_beats=3)
    gq_g(35, 3, 'F#3', v * 0.9)
    gq_g(36, 0, 'E3', v, vib=[(0.6, 3.6, 0.25, 2.8)], dur_beats=4, ring=2.5)
    # B'3：高潮（撮：同时勾低八度）
    v = 0.72
    gq_g(37, 0, 'F#4', v, vib=[(0.6, 1.9, 0.12, 4.2)], dur_beats=2, cuo='F#3')
    gq_g(37, 2, 'A4', v * 0.85)
    gq_g(37, 3, 'B4', v * 0.9)
    gq_g(38, 0, 'A4', v, vib=[(0.6, 1.9, 0.12, 4.2)], dur_beats=2, cuo='A3')
    gq_g(38, 2, 'F#4', v * 0.85, path=[(1, 'E4', 0.12)], dur_beats=2)
    gq_g(39, 0, 'D4', v, path=[(1.5, 'E4', 0.10)], dur_beats=2, cuo='D3')
    gq_g(39, 2, 'F#4', v * 0.85)
    gq_g(39, 3, 'A4', v * 0.9)
    gq_g(40, 0, 'E4', v, chuo=-2, vib=[(0.8, 3.7, 0.22, 3.0)], dur_beats=4, ring=2.5, cuo='E3')
    # B'4：回落
    v = 0.52
    gq_g(41, 0, 'D4', v, vib=[(0.6, 1.9, 0.10, 4.0)], dur_beats=2)
    gq_g(41, 2, 'B3', v * 0.9, path=[(1, 'A3', 0.12)], dur_beats=2)
    gq_g(42, 0, 'B3', v, path=[(1.5, 'D4', 0.14)], dur_beats=2)
    gq_g(42, 2, 'E4', v, chuo=-2, vib=[(0.6, 1.9, 0.12, 3.8)], dur_beats=2)
    gq_g(43, 0, 'A3', v, path=[(1, 'B3', 0.12)], dur_beats=2)
    gq_g(43, 2, 'F#3', v * 0.9, path=[(1, 'E3', 0.14)], dur_beats=2)
    gq_g(44, 0, 'D3', v, vib=[(0.8, 3.8, 0.14, 3.2)], dur_beats=4, ring=3.5, cuo='D2')


def render_guqin(bus):
    for e in GQ:
        m = e['m']
        f0 = float(mtof(m))
        n = int(e['dur'] * SR)
        t = np.arange(n) / SR
        c = pitch_path(n, 0.0, [(a, p - m, g) for a, p, g in e['segs']]) if e['segs'] else np.zeros(n)
        for (a, b2, dep, rate) in e['vib']:
            env = np.clip((t - a) / 0.35, 0, 1) * np.clip((b2 - t) / 0.3, 0, 1)
            c = c + dep * env * np.sin(2 * np.pi * rate * np.maximum(t - a, 0))
        T60 = float(np.clip(9.0 * (110 / f0) ** 0.5, 2.0, 12.0)) * (1.0 if e['open_'] else 0.75)
        b = float(np.clip(0.42 * (110 / f0) ** 0.2, 0.2, 0.6))
        fc = (600 + 1500 * e['v']) if e['open_'] else (900 + 2600 * e['v'])
        y = ks_note(m, e['dur'], [(0.0, e['v'])], curve=c, T60=T60, b=b, fc=fc, pos=0.12,
                    slide_damp=0.0008, fade=0.25)
        ka = int((0.006 if e['open_'] else 0.003) * SR)   # 指肉触弦，起音略圆
        y[:ka] *= np.linspace(0, 1, ka) ** 1.5
        dc = np.abs(np.gradient(c)) * SR
        if dc.max() > 0.5:         # 走手音的摩擦声
            fr = bandpass_fft(RNG.standard_normal(n), 700, 2600)
            sm = onepole_asym(np.minimum(dc, 30.0), coef(0.01), coef(0.05))
            y += fr * sm * 0.0025 * e['v']
        ck = pick_click(e['v'], 4, 0.0009, 0.015)
        y[:len(ck)] += ck
        bus.add(e['t'], y, pan=0.22)
    for t, m, v in HQ:
        bus.add(t, harmonic_tone(m, v), pan=0.18 + 0.1 * RNG.standard_normal())


# ---------------- 箫 ----------------
XIAO_GRACE = {(1, 0): 'F#5', (5, 2): 'B5', (8, 0): 'E5', (9, 0): 'B5', (13, 2): 'F#5'}


def xiao_theme(bars, start_bar, vel):
    notes = []
    k_total = sum(len(THEME[tb]) for tb in bars)
    k = 0
    for i, tb in enumerate(bars):
        beat = 0.0
        for j, (d, name) in enumerate(THEME[tb]):
            b = (start_bar - 1 + i) * 4 + beat
            t, te = TB(b), TB(b + d)
            u = k / max(k_total - 1, 1)
            g = XIAO_GRACE.get((tb, j))
            notes.append(dict(t=t, d=te - t, m=nm(name), v=vel * (0.92 + 0.16 * math.sin(math.pi * u)),
                              grace=nm(g) if g else None, downbeat=(beat == 0)))
            beat += d
            k += 1
        if i % 4 == 1:        # 第二小节末换一口气
            notes[-1]['d'] -= 0.22
    notes[-1]['d'] -= 0.35
    return notes


def xiao_list(items, vel, att_first=0.0, fade_last=0.0):
    notes = []
    for bar, beat, d, name in items:
        t, te = T(bar, beat), T(bar, beat + d)
        notes.append(dict(t=t, d=te - t, m=nm(name), v=vel, grace=None, downbeat=(beat == 0)))
    if att_first:
        notes[0]['att'] = att_first
    if fade_last:
        notes[-1]['fadeout'] = fade_last
    return notes


def render_xiao(notes, bus, pan=0.08):
    notes = sorted(notes, key=lambda d: d['t'])
    for i, nt in enumerate(notes):
        prev_end = notes[i - 1]['t'] + notes[i - 1]['d'] if i else -1e9
        nt['start'] = (i == 0) or (nt['t'] - prev_end > 0.08)
        same = i > 0 and notes[i - 1]['m'] == nt['m']
        nt['tongue'] = 0.0 if nt['start'] else (0.5 if same else (0.22 if nt['downbeat'] else 0.0))
    t0 = notes[0]['t'] - 0.3
    t1 = notes[-1]['t'] + notes[-1]['d'] + 1.2
    n = int((t1 - t0) * SR)
    tt = t0 + np.arange(n) / SR
    segs = []
    for nt in notes:
        if nt['grace'] is not None:
            segs.append((nt['t'], nt['grace'], 0.01))
            segs.append((nt['t'] + 0.075, nt['m'], 0.025))
        else:
            segs.append((nt['t'], nt['m'], 0.0 if nt['start'] else 0.03))
    pitch = pitch_path(n, t0, segs)
    cents = slow_noise(n, 0.7) * 3.5
    for nt in notes:
        if nt['d'] >= 0.9:
            i0 = int(round((nt['t'] - t0) * SR))
            i1 = int(round((nt['t'] + nt['d'] - t0) * SR))
            tl = np.arange(i1 - i0) / SR
            ramp = np.clip((tl - 0.4) / 0.6, 0, 1)
            fade = np.clip((nt['d'] - tl) / 0.15, 0, 1)
            depth = 13 + 6 * min(1.0, (nt['d'] - 0.9) / 2)
            rate = 4.9 + 0.25 * RNG.standard_normal()
            cents[i0:i1] += depth * ramp * fade * np.sin(2 * np.pi * rate * tl)
    f = mtof(pitch + cents / 100)
    ph = 2 * np.pi * np.cumsum(f) / SR
    tgt = np.zeros(n)
    for nt in notes:
        i0 = int(round((nt['t'] - t0) * SR))
        i1 = int(round((nt['t'] + nt['d'] - t0) * SR))
        L = i1 - i0
        tl = np.arange(L) / SR
        lvl = np.full(L, nt['v'])
        if nt['d'] > 1.5:
            lvl *= 0.88 + 0.12 * np.sin(np.pi * tl / nt['d']) ** 0.8
        if nt.get('att'):
            lvl *= np.clip(tl / nt['att'], 0, 1) ** 1.3
        if nt.get('fadeout'):
            lvl *= np.clip((nt['d'] - tl) / nt['fadeout'], 0, 1)
        tgt[i0:i1] = lvl
    env = onepole_asym(tgt, coef(0.045), coef(0.16))
    for nt in notes:
        if nt['tongue'] > 0:
            env *= 1 - nt['tongue'] * np.exp(-((tt - nt['t'] - 0.01) / 0.022) ** 2)
    env *= 1 + 0.004 * (cents - cents.mean())
    A = np.clip(env / 0.75, 0, 1)
    tone = (np.sin(ph) + (0.07 + 0.12 * A) * np.sin(2 * ph + 0.4) + (0.05 + 0.09 * A) * np.sin(3 * ph + 1.3)
            + (0.012 + 0.035 * A) * np.sin(4 * ph + 2.1))
    jet = bandpass_fft(RNG.standard_normal(n) * (0.55 + 0.45 * np.cos(ph)), 200, 5500)
    hiss = bandpass_fft(RNG.standard_normal(n), 3500, 12000)
    breathy = 0.055 + 0.05 * np.clip((69 - pitch) / 7, 0, 1) + 0.03 * (1 - A)
    sig = env * (tone + 2.0 * breathy * jet + 0.02 * hiss)
    for nt in notes:
        if nt['start'] or nt['tongue'] > 0.3:
            i0 = int(round((nt['t'] - t0) * SR))
            L = min(int(0.06 * SR), n - i0)
            bst = bandpass_fft(RNG.standard_normal(L), 1500, 7000) * np.exp(-np.arange(L) / (0.014 * SR))
            sig[i0:i0 + L] += bst * (0.10 if nt['start'] else 0.05) * nt['v'] * (0.25 if nt.get('att') else 1.0)
    bus.add(t0, sig, pan)


def build_xiao():
    ph = []
    ph.append(xiao_list([(5, 0, 6, 'A4'), (6, 2, 2, 'B4'), (7, 0, 3, 'D5'), (7, 3, 1, 'B4'), (8, 0, 2.6, 'A4')], 0.40,
                        att_first=2.2, fade_last=1.2))
    for k, (start, vel) in enumerate([(9, 0.55), (13, 0.62), (17, 0.72), (21, 0.60)]):
        ph.append(xiao_theme(list(range(4 * k, 4 * k + 4)), start, vel))
    ph.append(xiao_list([(30, 0, 4, 'F#5'), (31, 0, 2, 'E5'), (31, 2, 2, 'D5'), (32, 0, 3.5, 'B4')], 0.28,
                        att_first=1.4, fade_last=1.5))
    ph.append(xiao_theme([8, 9, 10, 11], 37, 0.74))
    ph.append(xiao_list([(41, 0, 4, 'F#5'), (42, 0, 2, 'E5'), (42, 2, 2, 'D5'), (43, 0, 2, 'B4'), (43, 2, 2, 'A4'),
                         (44, 0, 3.5, 'A4')], 0.42, att_first=0.8, fade_last=2.0))
    return ph


# ---------------- 笙 ----------------
SH_VOICE = {'D': (62, 69, 76), 'A': (64, 69, 71), 'Bm': (62, 66, 71), 'E': (64, 66, 71)}


def sheng_bar_vel(bar):
    bar = (bar - 1) % 48 + 1
    if bar <= 8:
        return 0.30
    if bar <= 24:
        return 0.34
    if bar <= 32:
        return 0.22
    if bar <= 36:
        return 0.32
    if bar <= 40:
        return 0.46
    if bar <= 44:
        return 0.32
    return 0.28


def render_sheng(bus):
    bars_of = {}
    for b in range(1, 49):
        ch = bar_chord(b)
        for m in SH_VOICE[ch]:
            bars_of.setdefault(m, set()).add(b)
        if 37 <= b <= 40:
            bars_of.setdefault(45 + (CH_ROOT[ch] - 9) % 12, set()).add(b)
    times = np.array([T((b - 1) % 48 + 1, 2) + LOOP * ((b - 1) // 48) for b in range(-1, 52)])
    vels = np.array([sheng_bar_vel(b) for b in range(-1, 52)])
    for m, bars in bars_of.items():
        bars = sorted(bars)
        assert len(bars) < 48
        starts = [b for b in bars if ((b - 2) % 48 + 1) not in bars]
        for sb in starts:
            L = 0
            while ((sb - 1 + L) % 48 + 1) in bars:
                L += 1
            t_on, t_off = Tc(sb), Tc(sb + L)
            if sb + L > 48 and sb <= 48:
                t_off = T(sb + L - 48) + LOOP
            att, rel = 0.9, 1.4
            dur = t_off - t_on + rel
            n = int(dur * SR)
            tl = np.arange(n) / SR
            ta = t_on + tl
            env = (0.5 - 0.5 * np.cos(np.pi * np.clip(tl / att, 0, 1))) * np.where(tl < dur - rel, 1.0, np.exp(-(tl - (dur - rel)) / 0.35))
            env *= np.interp(ta, times, vels) * (1 + 0.10 * np.sin(2 * np.pi * ta / 8.0 + 0.5))
            tab = sheng_table(m)
            f0 = float(mtof(m))
            out = np.zeros((2, n))
            for side, det in ((0, -2.5), (1, 2.5)):
                f = f0 * 2 ** ((det + 1.2 * slow_noise(n, 0.3)) / 1200)
                p = (np.cumsum(f) / SR + RNG.random()) % 1.0
                x = p * 4096
                i = x.astype(np.int64)
                fr = x - i
                s = tab[i] * (1 - fr) + tab[i + 1] * fr
                out[0] += s * (0.85 if side == 0 else 0.4)
                out[1] += s * (0.4 if side == 0 else 0.85)
            bus.add(t_on, out * env)


# ---------------- 编钟 ----------------
BELLS = [(0.1, ['D3'], 0.45), (16.1, ['A3'], 0.35), (32.1, ['D3', 'D4'], 0.60), (64.1, ['B2'], 0.50), (80.1, ['D4'], 0.40),
         (96.1, ['B2'], 0.50), (112.1, ['E3'], 0.40), (128.1, ['D3'], 0.55), (144.1, ['D3', 'A3'], 0.70),
         (160.1, ['B2'], 0.50), (176.2, ['D3'], 0.60)]


def render_bells(bus):
    for t, names, v in BELLS:
        for k, name in enumerate(names):
            m = nm(name)
            pc = m % 12
            side, sa = {2: (1.26, 0.14), 11: (1.19, 0.14)}.get(pc, (1.19, 0.06))
            bus.add(t + 0.02 * k, bell_tone(m, v * (1.0 if k == 0 else 0.7), side, sa))


# ============================================================================
# 混响与母带
# ============================================================================
def make_ir(seed, seconds=6.5, predelay=0.028):
    r = np.random.default_rng(seed)
    n = int(seconds * SR)
    t = np.arange(n) / SR
    X = np.fft.rfft(r.standard_normal(n))
    f = np.maximum(np.fft.rfftfreq(n, 1 / SR), 1.0)
    lf = np.log2(f)

    def s(c):
        return np.clip(0.5 + (lf - math.log2(c)), 0, 1)
    edges = [300, 1200, 4000, 9000]
    rts = [3.9, 3.5, 2.7, 1.8, 1.0]
    ir = np.zeros(n)
    for k, rt in enumerate(rts):
        m = np.ones_like(f)
        if k > 0:
            m *= s(edges[k - 1])
        if k < len(edges):
            m *= 1 - s(edges[k])
        ir += np.fft.irfft(X * m, n) * np.exp(-6.91 * t / rt)
    ir *= 1 - np.exp(-t / 0.03)
    ir /= np.sqrt(np.sum(ir ** 2))
    for _ in range(12):
        d = r.uniform(0.006, 0.08)
        ir[int(d * SR)] += r.choice([-1, 1]) * r.uniform(0.15, 0.4) * (1 - d / 0.1) * 0.12
    pd = int(predelay * SR)
    ir = np.concatenate([np.zeros(pd), ir])[:n]
    return ir / np.sqrt(np.sum(ir ** 2))


def reverb(send):
    out = np.zeros((2, N), np.float32)
    S = [np.fft.rfft(send[c].astype(np.float64)) for c in range(2)]
    for c in range(2):
        Ha = np.fft.rfft(make_ir(100 + c), N)
        Hb = np.fft.rfft(make_ir(200 + c), N)
        out[c] = np.fft.irfft(S[c] * Ha + 0.35 * S[1 - c] * Hb, N).astype(np.float32)
    return out


def active_rms(x):
    m = (x[0].astype(np.float64) ** 2 + x[1].astype(np.float64) ** 2) / 2
    w = int(0.4 * SR)
    k = N // w
    r = np.sqrt(m[:k * w].reshape(k, w).mean(1))
    r = r[r > r.max() * 10 ** (-30 / 20)]
    return float(np.sqrt(np.mean(r ** 2)))


def lufs(x):
    H = filt_resp([('highshelf', 1681.97, 0.7072, 3.99984), ('hp', 38.135, 0.5003)])
    hop, blk = int(0.1 * SR), int(0.4 * SR)
    ms = 0
    for c in range(2):
        y = np.fft.irfft(np.fft.rfft(x[c].astype(np.float64)) * H, N)
        e = y * y
        cs = np.concatenate([[0.0], np.cumsum(np.concatenate([e, e[:blk]]))])
        st = np.arange(0, N, hop)
        ms = ms + (cs[st + blk] - cs[st]) / blk
    L = -0.691 + 10 * np.log10(ms + 1e-20)
    g1 = ms[L > -70]
    Lr = -0.691 + 10 * np.log10(g1.mean()) - 10
    return float(-0.691 + 10 * np.log10(ms[(L > -70) & (L > Lr)].mean()))


def write_wav24(path, x):
    q = np.ascontiguousarray(np.round(np.clip(x.T, -1, 1) * 8388607).astype('<i4'))
    b = q.view(np.uint8).reshape(-1, 4)[:, :3].tobytes()
    with wave.open(path, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(3)
        w.setframerate(SR)
        w.writeframes(b)


def spectrogram_png(x, path):
    from PIL import Image
    mono = (x[0] + x[1]).astype(np.float64)
    win, hop = 4096, 2048
    nf = (N - win) // hop
    idx = np.arange(win)[None, :] + hop * np.arange(nf)[:, None]
    S = np.abs(np.fft.rfft(mono[idx] * np.hanning(win), axis=1))
    f = np.fft.rfftfreq(win, 1 / SR)
    rows = np.geomspace(40, 14000, 360)
    Sl = np.stack([np.interp(rows, f, s) for s in S], axis=1)[::-1]
    db = 20 * np.log10(Sl + 1e-9)
    db = np.clip((db - (db.max() - 80)) / 80, 0, 1)
    cols = np.linspace(0, nf - 1, 1600).astype(int)
    img = (db[:, cols] * 255).astype(np.uint8)
    rgb = np.stack([img, (img * 0.85).astype(np.uint8), (img * 0.55).astype(np.uint8)], axis=2)
    for s in [0.1, 16.1, 32.1, 64.1, 80.1, 96.1, 112.1, 128.1, 144.1, 160.1, 176.2]:
        c = int(s / LOOP * 1600)
        rgb[:, c] = [60, 120, 200]
    Image.fromarray(rgb).save(path)


# ============================================================================
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--spectro', default=None)
    ap.add_argument('--lufs', type=float, default=-16.0)
    args = ap.parse_args()
    t_all = time.time()
    build_guzheng()
    build_guqin()
    xiao_phrases = build_xiao()
    buses = {k: Bus(k) for k in ('guzheng', 'guqin', 'xiao', 'sheng', 'bells')}
    t0 = time.time()
    render_guzheng(buses['guzheng'])
    print(f'guzheng {len(GZ)} notes {time.time() - t0:.1f}s', file=sys.stderr)
    t0 = time.time()
    render_guqin(buses['guqin'])
    print(f'guqin {len(GQ)}+{len(HQ)} notes {time.time() - t0:.1f}s', file=sys.stderr)
    t0 = time.time()
    for p in xiao_phrases:
        render_xiao(p, buses['xiao'])
    render_sheng(buses['sheng'])
    render_bells(buses['bells'])
    print(f'xiao/sheng/bells {time.time() - t0:.1f}s', file=sys.stderr)
    # 琴体 / 音色 EQ
    eq = {
        'guzheng': [('hp', 65, 0.7), ('peak', 200, 1.2, 2.5), ('peak', 600, 1.2, 1.5), ('peak', 3000, 0.8, 2.0), ('lp', 12000, 0.7)],
        'guqin': [('hp', 50, 0.7), ('peak', 110, 1.2, 3.0), ('peak', 230, 1.0, 2.0), ('peak', 3200, 0.8, -3.0), ('lp', 9000, 0.7)],
        'xiao': [('hp', 180, 0.7), ('peak', 1200, 0.9, 1.0), ('lp', 11000, 0.7)],
        'sheng': [('hp', 120, 0.7), ('lp', 2600, 0.6), ('peak', 900, 1.0, 1.5)],
        'bells': [('hp', 45, 0.7), ('lp', 8000, 0.7)],
    }
    # 相对电平（dB，以“发声时”的 RMS 计）与混响发送量
    level = {'xiao': 0.0, 'guqin': -1.5, 'guzheng': -3.5, 'sheng': -12.0, 'bells': -9.0}
    send = {'xiao': 0.45, 'guqin': 0.38, 'guzheng': 0.40, 'sheng': 0.55, 'bells': 0.70}
    mix = np.zeros((2, N), np.float32)
    rv_in = np.zeros((2, N), np.float32)
    for k, b in buses.items():
        apply_resp(b.x, filt_resp(eq[k]))
        g = 0.1 * 10 ** (level[k] / 20) / (active_rms(b.x) + 1e-12)
        b.x *= g
        mix += b.x
        rv_in += b.x * send[k]
        print(f'  {k:8s} gain {20 * np.log10(g):+6.1f} dB', file=sys.stderr)
    apply_resp(rv_in, filt_resp([('hp', 220, 0.7), ('lp', 9000, 0.7)]))
    t0 = time.time()
    wet = reverb(rv_in)
    print(f'reverb {time.time() - t0:.1f}s', file=sys.stderr)
    mix += wet * 0.55
    apply_resp(mix, filt_resp([('hp', 30, 0.7), ('highshelf', 9000, 0.7, -1.5)]))
    L0 = lufs(mix)
    mix *= 10 ** ((args.lufs - L0) / 20)
    ceil = 10 ** (-1.5 / 20)
    th = 0.7 * ceil
    a = np.abs(mix)
    over = a > th
    if over.any():
        mix[over] = np.sign(mix[over]) * (th + (ceil - th) * np.tanh((a[over] - th) / (ceil - th)))
    L1 = lufs(mix)
    pk = 20 * np.log10(np.abs(mix).max())
    print(f'loudness {L0:.1f} -> {L1:.1f} LUFS, sample peak {pk:.2f} dBFS, limited samples {int(over.sum())}', file=sys.stderr)
    write_wav24(args.out, mix)
    if args.spectro:
        spectrogram_png(mix, args.spectro)
    print(f'total {time.time() - t_all:.1f}s -> {args.out}', file=sys.stderr)


if __name__ == '__main__':
    main()
