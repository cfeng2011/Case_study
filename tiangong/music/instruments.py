"""民族乐器合成 (physically-informed additive / modal synthesis).

全部用代码合成, 不依赖任何采样音源:
  古筝  —— 钢丝尼龙弦拨弦: 拨弦位置决定泛音分布, 高频衰减快, 双偏振拍频, 义甲噪声, 按音/颤音/摇指/刮奏/花指
  古琴  —— 丝弦感: 更暗更沉, 散音/按音音色差别, 吟猱绰注, 走音时的擦弦声, 泛音
  箫    —— 气息感: 基音为主的谐波 + 跟随音高的窄带气声 + 宽带气流声, 气震音, 倚音, 连音滑动
  笙    —— 簧片和声: 丰富谐波 + 双簧微失谐合唱感, 缓起缓收
  编钟 / 碰铃 / 风铃 —— 非谐和模态合成
"""
from __future__ import annotations

import numpy as np
from numba import njit
from scipy import signal
from scipy.ndimage import gaussian_filter1d

SR = 48000
TWO_PI = 2.0 * np.pi


def hz(m):
    return 440.0 * 2.0 ** ((np.asarray(m, dtype=float) - 69.0) / 12.0)


def vel_gain(v: float) -> float:
    """力度 0..1 -> 线性增益 (约 30 dB 动态范围)."""
    return 10.0 ** ((-30.0 + 30.0 * float(np.clip(v, 0, 1))) / 20.0)


def smoothstep(x):
    x = np.clip(x, 0.0, 1.0)
    return x * x * (3.0 - 2.0 * x)


def bandpass_noise(n, lo, hi, rng, order=2):
    sos = signal.butter(order, [lo, hi], btype="band", fs=SR, output="sos")
    x = signal.sosfilt(sos, rng.standard_normal(n))
    return x / (np.std(x) + 1e-12)


def smooth_noise(n, sigma_s, rng):
    """单位方差的平滑随机曲线 (sigma_s 秒的高斯平滑)."""
    x = gaussian_filter1d(rng.standard_normal(n), max(1.0, sigma_s * SR))
    return x / (np.std(x) + 1e-12)


def lowpass_noise(n, fc, rng, order=2):
    sos = signal.butter(order, fc, btype="low", fs=SR, output="sos")
    x = signal.sosfilt(sos, rng.standard_normal(n))
    return x / (np.std(x) + 1e-12)


# ---------------------------------------------------------------------------
# numba 内核: 一组衰减正弦 (模态) 的累加
# ---------------------------------------------------------------------------
@njit(cache=True, fastmath=True)
def _modes_static(out, f0, amps, ratios, taus, after_w, after_mult, phases, beat_hz, beat_depth, nks, sr):
    for k in range(amps.shape[0]):
        w = 2.0 * np.pi * f0 * ratios[k] / sr
        c = np.cos(w)
        s = np.sin(w)
        re = np.cos(phases[k])
        im = np.sin(phases[k])
        d1 = np.exp(-1.0 / (taus[k] * sr))
        d2 = np.exp(-1.0 / (taus[k] * after_mult * sr))
        e1 = (1.0 - after_w) * amps[k]
        e2 = after_w * amps[k]
        bw = 2.0 * np.pi * beat_hz[k] / sr
        bc = np.cos(bw)
        bs = np.sin(bw)
        br = np.cos(phases[k] * 1.7)
        bi = np.sin(phases[k] * 1.7)
        for i in range(nks[k]):
            out[i] += (e1 + e2) * (1.0 + beat_depth * br) * im
            re, im = re * c - im * s, re * s + im * c
            br, bi = br * bc - bi * bs, br * bs + bi * bc
            e1 *= d1
            e2 *= d2
    return out


@njit(cache=True, fastmath=True)
def _modes_bend(out, base_phase, amps, ratios, taus, after_w, after_mult, phases, beat_hz, beat_depth, nks, sr):
    for k in range(amps.shape[0]):
        d1 = np.exp(-1.0 / (taus[k] * sr))
        d2 = np.exp(-1.0 / (taus[k] * after_mult * sr))
        e1 = (1.0 - after_w) * amps[k]
        e2 = after_w * amps[k]
        bw = 2.0 * np.pi * beat_hz[k] / sr
        r = ratios[k]
        ph = phases[k]
        for i in range(nks[k]):
            out[i] += (e1 + e2) * (1.0 + beat_depth * np.cos(bw * i + ph * 1.7)) * np.sin(base_phase[i] * r + ph)
            e1 *= d1
            e2 *= d2
    return out


def modal_tone(f0, n, amps, ratios, taus, rng, ratio_curve=None, after_w=0.0, after_mult=2.0,
               beat_depth=0.0, thr=2e-5):
    """生成一组 (可滑音的) 衰减分音. ratio_curve: 每个采样点的音高倍率 (按音/滑音)."""
    amps = np.asarray(amps, float)
    ratios = np.asarray(ratios, float)
    taus = np.asarray(taus, float)
    rmax = 1.0 if ratio_curve is None else float(ratio_curve.max())
    keep = (f0 * ratios * rmax < 0.45 * SR) & (amps > 1e-6)
    amps, ratios, taus = amps[keep], ratios[keep], taus[keep]
    if amps.size == 0:
        return np.zeros(n)
    amax = amps.max()
    slow = taus * (after_mult if after_w > 0 else 1.0)
    w_slow = np.maximum(after_w, 1e-9) if after_w > 0 else 1.0
    t_need = slow * np.log(np.maximum(w_slow * amps / (thr * amax), 1.0001))
    nks = np.minimum(n, (t_need * SR).astype(np.int64) + 1)
    phases = rng.uniform(0, TWO_PI, amps.size)
    bhz = rng.uniform(0.15, 1.1, amps.size) * (1.0 + 0.15 * np.arange(amps.size))
    out = np.zeros(n)
    if ratio_curve is None:
        _modes_static(out, float(f0), amps, ratios, taus, float(after_w), float(after_mult), phases, bhz,
                      float(beat_depth), nks, float(SR))
    else:
        base_phase = TWO_PI * f0 * np.cumsum(ratio_curve[:n]) / SR
        _modes_bend(out, base_phase, amps, ratios, taus, float(after_w), float(after_mult), phases, bhz,
                    float(beat_depth), nks, float(SR))
    return out


def _fade_in(x, ms=1.2):
    k = min(len(x), int(ms * 1e-3 * SR))
    if k > 1:
        x[:k] *= 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, k))
    return x


def _fade_out_tail(x, sec=0.25):
    k = min(len(x), int(sec * SR))
    if k > 1:
        x[-k:] *= 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, k))
    return x


def _apply_damp(x, damp_s, release=0.09):
    if damp_s is None:
        return x
    i0 = int(damp_s * SR)
    if i0 >= len(x):
        return x
    k = int(release * SR)
    seg = x[i0:i0 + k]
    seg *= np.exp(-np.linspace(0, 7, len(seg)))
    x[i0 + k:] = 0.0
    return x


# ---------------------------------------------------------------------------
# 音高曲线 (半音为单位, 相对目标音)
# ---------------------------------------------------------------------------
def bend_vibrato_up(n, start=0.22, depth=0.45, rate=5.6, ramp=0.35, decay=None, rng=None):
    """古筝颤音: 左手有节奏地按弦, 音高只向上波动."""
    t = np.arange(n) / SR
    d = depth * smoothstep((t - start) / ramp)
    if decay:
        d *= np.exp(-np.maximum(t - start - ramp, 0) / decay)
    r = rate * (1.0 + (0.04 * np.sin(TWO_PI * 0.7 * t) if rng is None else 0.04 * smooth_noise(n, 0.15, rng)))
    ph = TWO_PI * np.cumsum(r) / SR
    return d * (0.5 - 0.5 * np.cos(ph)) * (t > start)


def bend_vibrato_sym(n, start=0.15, depth=0.3, rate=4.2, decay=1.8, ramp=0.25):
    """古琴吟猱: 围绕本音上下摆动, 幅度逐渐减小."""
    t = np.arange(n) / SR
    d = depth * smoothstep((t - start) / ramp) * np.exp(-np.maximum(t - start, 0) / decay)
    return d * np.sin(TWO_PI * rate * np.maximum(t - start, 0))


def bend_glide(n, from_st, t0, t1):
    t = np.arange(n) / SR
    return from_st * (1.0 - smoothstep((t - t0) / max(t1 - t0, 1e-3)))


def bend_bump(n, amt, t_up, up_len, hold, down_len):
    t = np.arange(n) / SR
    up = smoothstep((t - t_up) / up_len)
    dn = smoothstep((t - t_up - up_len - hold) / down_len)
    return amt * up * (1.0 - dn)


# ---------------------------------------------------------------------------
# 古筝
# ---------------------------------------------------------------------------
def guzheng_pluck(midi, vel, rng, bend=None, max_s=8.0, damp_s=None, bright=0.0, noise=1.0):
    f0 = float(hz(midi))
    n = int((max_s if damp_s is None else min(max_s, damp_s + 0.12)) * SR)
    tau1 = float(np.clip(1.25 * (440.0 / f0) ** 0.5, 0.7, 3.0))
    K = int(min(56, 0.45 * SR / (f0 * 1.2)))
    k = np.arange(1, K + 1, dtype=float)
    B = 1.0e-4 if f0 > 180 else 2.2e-4
    ratios = k * np.sqrt(1.0 + B * k * k)
    p = rng.uniform(0.11, 0.18)
    alpha = 1.28 - 0.45 * (vel - 0.5) - bright
    amps = np.abs(np.sin(np.pi * k * p)) / k ** alpha * np.abs(1.0 + 0.08 * rng.standard_normal(K))
    amps /= np.sqrt(np.sum(amps ** 2))
    fk = f0 * ratios
    taus = 1.0 / (1.0 / tau1 + (fk / 3200.0) ** 2 / 0.32)
    ratio_curve = None
    if bend is not None:
        b = bend[:n] if len(bend) >= n else np.pad(bend, (0, n - len(bend)), mode="edge")
        ratio_curve = 2.0 ** (b / 12.0)
    x = modal_tone(f0, n, amps, ratios, taus, rng, ratio_curve, after_w=0.08, after_mult=2.0, beat_depth=0.07)
    # 义甲触弦噪声
    nn = min(n, int(0.035 * SR))
    tick = bandpass_noise(nn, 1500, 7500, rng) * np.exp(-np.arange(nn) / (0.005 * SR))
    x[:nn] += 0.07 * noise * (0.6 + 0.6 * vel) * tick
    _fade_in(x)
    _apply_damp(x, damp_s)
    _fade_out_tail(x, 0.4)
    return x * vel_gain(vel)


# ---------------------------------------------------------------------------
# 古琴
# ---------------------------------------------------------------------------
QIN_OPEN = {33, 35, 38, 40, 42, 45, 47}  # 散音: A1 B1 D2 E2 F#2 A2 B2 (1=D 正调)


def guqin_pluck(midi, vel, rng, bend=None, max_s=9.0, stopped=None, slide_noise=True):
    f0 = float(hz(midi))
    if stopped is None:
        stopped = int(round(midi)) not in QIN_OPEN
    n = int(max_s * SR)
    tau1 = float(np.clip(2.1 * (220.0 / f0) ** 0.5, 1.0, 3.4)) * (0.8 if stopped else 1.0)
    K = int(min(60, 0.45 * SR / (f0 * 1.2)))
    k = np.arange(1, K + 1, dtype=float)
    ratios = k * np.sqrt(1.0 + 4e-5 * k * k)
    p = rng.uniform(0.08, 0.12)
    alpha = 1.72 + (0.22 if stopped else 0.0) - 0.35 * (vel - 0.5)
    amps = np.abs(np.sin(np.pi * k * p)) / k ** alpha * np.abs(1.0 + 0.08 * rng.standard_normal(K))
    amps /= np.sqrt(np.sum(amps ** 2))
    fk = f0 * ratios
    taus = 1.0 / (1.0 / tau1 + (fk / 2300.0) ** 2 / 0.35)
    ratio_curve = None
    if bend is not None:
        b = bend[:n] if len(bend) >= n else np.pad(bend, (0, n - len(bend)), mode="edge")
        ratio_curve = 2.0 ** (b / 12.0)
    x = modal_tone(f0, n, amps, ratios, taus, rng, ratio_curve, after_w=0.1, after_mult=2.2, beat_depth=0.05)
    nn = min(n, int(0.03 * SR))
    thump = bandpass_noise(nn, 250, 2500, rng) * np.exp(-np.arange(nn) / (0.006 * SR))
    x[:nn] += 0.05 * (0.6 + 0.6 * vel) * thump
    if bend is not None and slide_noise:
        # 走音/吟猱时手指在弦上摩擦的"沙沙"声
        b = bend[:n] if len(bend) >= n else np.pad(bend, (0, n - len(bend)), mode="edge")
        speed = np.abs(np.gradient(b)) * SR  # 半音/秒
        env = gaussian_filter1d(np.clip(speed / 12.0, 0, 1), SR * 0.01)
        env *= np.exp(-np.arange(n) / (1.5 * SR))
        if env.max() > 1e-3:
            x += 0.035 * env * bandpass_noise(n, 1800, 6000, rng)
    _fade_in(x, 2.0)
    _fade_out_tail(x, 0.5)
    return x * vel_gain(vel)


def guqin_harmonic(midi, vel, rng, max_s=6.0):
    """泛音: 清透如钟磬, 以泛音频率本身为基."""
    f0 = float(hz(midi))
    n = int(max_s * SR)
    k = np.arange(1, 8, dtype=float)
    ratios = k * np.sqrt(1.0 + 3e-5 * k * k)
    amps = np.array([1.0, 0.13, 0.05, 0.03, 0.015, 0.008, 0.004]) * np.abs(1 + 0.1 * rng.standard_normal(7))
    taus = 2.4 / k ** 0.75 * (523.0 / f0) ** 0.25
    x = modal_tone(f0, n, amps, ratios, taus, rng, None, after_w=0.12, after_mult=1.8, beat_depth=0.04)
    k_on = int(0.004 * SR)
    x[:k_on] *= np.linspace(0, 1, k_on) ** 1.5
    nn = int(0.02 * SR)
    x[:nn] += 0.02 * bandpass_noise(nn, 2000, 7000, rng) * np.exp(-np.arange(nn) / (0.004 * SR))
    _fade_out_tail(x, 0.6)
    return x * vel_gain(vel)


# ---------------------------------------------------------------------------
# 箫 (以乐句为单位连续合成)
# ---------------------------------------------------------------------------
def xiao_phrase(notes, rng):
    """notes: list of dict(t0, t1, midi, vel, orn, grace, tongue). 返回 (起始秒, 信号)."""
    pre, post = 0.08, 0.45
    T0 = notes[0]["t0"] - pre
    T1 = notes[-1]["t1"] + post
    n = int((T1 - T0) * SR)
    t = np.arange(n) / SR + T0

    def idx(sec):
        return int(np.clip((sec - T0) * SR, 0, n))

    pitch = np.full(n, float(notes[0]["midi"]))
    level = np.zeros(n)
    artic = np.ones(n)
    expr = np.zeros(n)        # 额外的音高装饰 (半音)
    amp_mod = np.ones(n)
    chiff = np.zeros(n)

    for i, nt in enumerate(notes):
        i0, i1 = idx(nt["t0"]), idx(nt["t1"])
        nxt = notes[i + 1] if i + 1 < len(notes) else None
        i_end = idx(nxt["t0"]) if nxt is not None else n
        pitch[i0:i_end] = nt["midi"]
        lv = nt["vel"]
        level[i0:i1] = lv
        dur = nt["t1"] - nt["t0"]
        tl = t[i0:i_end] - nt["t0"]
        # 倚音
        if nt.get("grace") is not None:
            g1 = idx(nt["t0"] + 0.085)
            pitch[i0:g1] = nt["grace"]
        # 上滑音进入
        if "^" in nt["orn"]:
            expr[i0:i_end] += -1.6 * (1.0 - smoothstep(tl / 0.22))
        # 下滑音收尾
        if "v" in nt["orn"]:
            expr[i0:i_end] += -2.0 * smoothstep((tl - (dur - 0.3)) / 0.3)
        # 吐音起音: 稍低一点再归位 + 气流"噗"声
        if nt["tongue"]:
            expr[i0:i_end] += -0.22 * np.exp(-tl / 0.03)
            k = min(i_end - i0, int(0.05 * SR))
            chiff[i0:i0 + k] += lv * np.exp(-np.arange(k) / (0.012 * SR))
            if i > 0 and notes[i - 1]["t1"] >= nt["t0"] - 0.02:  # 连续吐音: 前音微断
                j = max(0, i0 - int(0.035 * SR))
                artic[j:i0] = np.minimum(artic[j:i0], np.linspace(1.0, 0.35, i0 - j))
        elif i > 0:  # 连音: 指法切换时的轻微起伏
            j0 = max(0, i0 - int(0.02 * SR))
            j1 = min(n, i0 + int(0.03 * SR))
            artic[j0:j1] *= 1.0 - 0.12 * np.hanning(j1 - j0)
        # 气震音 (长音自动加)
        if "~" in nt["orn"] or dur >= 1.4:
            v_start, v_ramp = 0.32, 0.6
            depth = 0.13 * smoothstep((tl - v_start) / v_ramp)
            rate = 5.1 + 0.25 * rng.standard_normal()
            ph = TWO_PI * rate * tl + rng.uniform(0, TWO_PI)
            expr[i0:i_end] += depth * np.sin(ph)
            amp_mod[i0:i_end] *= 1.0 + 0.55 * depth * np.sin(ph - 0.6)
        # 长音的"渐强-渐弱"
        if dur >= 1.4:
            x = np.clip(tl / dur, 0, 1)
            amp_mod[i0:i_end] *= 0.86 + 0.22 * np.sin(np.pi * x) ** 1.2 - 0.12 * smoothstep((x - 0.8) / 0.2)

    # 平滑: 音高滑动 & 力度过渡
    pitch = gaussian_filter1d(pitch, SR * 0.011) + expr
    pitch += 0.035 * smooth_noise(n, 0.12, rng)  # 慢速音准漂移 (约 3-4 音分)
    level = gaussian_filter1d(level, SR * 0.035)
    env = level * gaussian_filter1d(artic, SR * 0.006) * amp_mod
    env *= 1.0 + 0.035 * lowpass_noise(n, 6.0, rng)
    env = np.maximum(env, 0)

    f = hz(pitch)
    phase = TWO_PI * np.cumsum(f) / SR
    reg = np.clip((80 - pitch) / 20.0, 0, 1)  # 低音区更浑厚
    dyn = np.clip(env / 0.7, 0, 1.2)
    base = np.array([1.0, 0.16, 0.065, 0.03, 0.014, 0.007])
    grow = np.array([0.0, 0.7, 1.0, 1.2, 1.3, 1.4])
    y = np.zeros(n)
    for k in range(1, 7):
        hk = base[k - 1] * (1.0 + grow[k - 1] * (dyn - 0.5)) * (1.0 + 0.6 * reg * (k > 1))
        phk = rng.uniform(0, TWO_PI)
        y += hk * np.sin(k * phase + phk)
        if k <= 3:  # 跟随音高的窄带气声
            nb = lowpass_noise(n, 140.0 + 40 * k, rng)
            y += hk * (0.16 + 0.06 * k) * nb * np.sin(k * phase + rng.uniform(0, TWO_PI))
    y *= env
    breath = bandpass_noise(n, 1800, 8000, rng)
    y += breath * env * (0.03 + 0.03 * np.clip(0.7 - env, 0, 0.7))
    y += 0.12 * chiff * bandpass_noise(n, 900, 5000, rng)
    sos = signal.butter(2, 9500, btype="low", fs=SR, output="sos")
    y = signal.sosfilt(sos, y)
    # 乐句首尾
    a = int(0.06 * SR)
    y[:a] *= np.linspace(0, 1, a)
    _fade_out_tail(y, 0.05)
    return T0, y


# ---------------------------------------------------------------------------
# 笙
# ---------------------------------------------------------------------------
def sheng_chord(notes_midi, dur, vel, rng, attack=1.1, release=1.4):
    n = int((dur + release) * SR)
    t = np.arange(n) / SR
    env = smoothstep(t / attack) * (1.0 - smoothstep((t - dur) / release))
    env *= 1.0 + 0.06 * np.sin(TWO_PI * 0.13 * t + rng.uniform(0, TWO_PI)) + 0.025 * lowpass_noise(n, 1.5, rng)
    x = np.zeros(n)
    k = np.arange(1, 15, dtype=float)
    for m in notes_midi:
        for det in (-2.5, 2.5):
            f0 = float(hz(m)) * 2 ** ((det + 0.8 * rng.standard_normal()) / 1200)
            amps = 1.0 / k ** 1.2 * (1.0 + 0.25 * (k % 2 == 1))
            taus = np.full(k.size, 1e6)
            x += modal_tone(f0, n, amps, k, taus, rng, None)
    sos = signal.butter(2, 2600, btype="low", fs=SR, output="sos")
    x = signal.sosfilt(sos, x) * env
    return x / (len(notes_midi) * 2) * vel_gain(vel)


# ---------------------------------------------------------------------------
# 编钟 / 碰铃 / 风铃
# ---------------------------------------------------------------------------
def bianzhong(midi, vel, rng, max_s=7.0):
    f0 = float(hz(midi))
    n = int(max_s * SR)
    ratios = np.array([0.5, 1.0, 1.19, 2.02, 2.47, 3.01, 3.94, 4.61, 5.83])
    amps = np.array([0.12, 1.0, 0.32, 0.42, 0.3, 0.22, 0.13, 0.08, 0.05])
    taus = np.array([2.6, 2.0, 1.5, 1.1, 0.8, 0.55, 0.35, 0.25, 0.16])
    x = modal_tone(f0, n, amps * np.abs(1 + 0.1 * rng.standard_normal(9)), ratios * (1 + 0.003 * rng.standard_normal(9)),
                   taus, rng, None, after_w=0.15, after_mult=1.8, beat_depth=0.12)
    nn = int(0.03 * SR)
    x[:nn] += 0.25 * bandpass_noise(nn, 200, 1500, rng) * np.exp(-np.arange(nn) / (0.006 * SR))
    _fade_in(x, 1.5)
    _fade_out_tail(x, 1.0)
    return x * vel_gain(vel)


def pengling(vel, rng, max_s=5.0):
    """碰铃: 两只小铃相碰, 清脆悠长."""
    n = int(max_s * SR)
    x = np.zeros(n)
    f0 = rng.uniform(2550, 2650)
    for j, (dt, a, df) in enumerate(((0.0, 1.0, 1.0), (0.012, 0.6, 1.016))):
        i0 = int(dt * SR)
        y = modal_tone(f0 * df, n - i0, np.array([1.0, 0.35, 0.12]), np.array([1.0, 2.76, 5.40]),
                       np.array([2.2, 0.7, 0.25]), rng, None, beat_depth=0.1)
        x[i0:] += a * y
    _fade_in(x, 0.5)
    _fade_out_tail(x, 0.8)
    return x * vel_gain(vel)


def wind_chime(midi, vel, rng, max_s=4.0):
    f0 = float(hz(midi))
    n = int(max_s * SR)
    x = modal_tone(f0, n, np.array([1.0, 0.3, 0.1]), np.array([1.0, 2.756, 5.404]),
                   np.array([1.8, 0.6, 0.22]), rng, None, beat_depth=0.08)
    _fade_in(x, 0.5)
    _fade_out_tail(x, 0.6)
    return x * vel_gain(vel)


# ---------------------------------------------------------------------------
# 环境声 (可选): 远处瀑布 + 山风
# ---------------------------------------------------------------------------
def ambience(n, rng):
    """返回立体声 (2, n). 周期性无关, 由调用方做循环折叠."""
    out = np.zeros((2, n))
    for ch in range(2):
        water = bandpass_noise(n, 180, 2400, rng, order=2)
        water += 0.5 * bandpass_noise(n, 2400, 6000, rng, order=1)
        wind = lowpass_noise(n, 500, rng) * np.clip(0.6 + 0.35 * smooth_noise(n, 2.0, rng), 0.1, None)
        out[ch] = 0.8 * water + 0.5 * wind
    return out / np.max(np.abs(out))
