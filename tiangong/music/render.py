"""渲染曲目音频 (每条音轨首尾无缝, 可单曲循环).

用法:
    python -m music.render                          # 《云阙》 -> output/yunque_loop.wav (+ mp3)
    python -m music.render --ambience               # 叠加远处瀑布 + 山风环境声
    python -m music.render --stems                  # 额外导出分轨
    python -m music.render --piece qianli --arr all # 《千里》全部编配 -> output/music/qianli/*.wav|mp3|json
    python -m music.render --piece moyun --arr solo # 只渲染一个编配
"""
from __future__ import annotations

import argparse
import subprocess
import time
from pathlib import Path

import numpy as np
from scipy.io import wavfile

from . import instruments as ins
from . import pieces
from .dsp import (add_wrapped, compress, eq_circular, limit, loudness, make_ir, reverb_circular, to_stereo,
                  true_peak_db)

SR = ins.SR
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"

# 分轨目标响度 (LUFS, 干声) 与混响发送量
STEM_TARGET = {"xiao": -20.0, "zheng": -21.5, "qin": -22.0, "qin_harm": -25.0, "sheng": -29.5,
               "bells": -28.0, "chimes": -33.0, "amb": -40.0}
REVERB_SEND = {"xiao": 0.40, "zheng": 0.28, "qin": 0.26, "qin_harm": 0.5, "sheng": 0.45,
               "bells": 0.5, "chimes": 0.6, "amb": 0.0}
STEM_EQ = {
    "zheng": [("hp", 45), ("peak", 190, 2.5, 1.1), ("peak", 420, 1.5, 1.2), ("peak", 1150, 1.2, 1.4),
              ("peak", 3200, -2.0, 1.0), ("hs", 9000, -3.0)],
    "qin": [("hp", 30), ("peak", 100, 3.0, 1.0), ("peak", 220, 2.0, 1.2), ("peak", 520, 1.0, 1.5), ("hs", 5000, -4.0)],
    "qin_harm": [("hp", 200), ("hs", 9000, -2.0)],
    "xiao": [("hp", 180), ("peak", 2500, 1.0, 1.0), ("hs", 9000, -2.0)],
    "sheng": [("hp", 90), ("lp", 5000)],
    "bells": [("hp", 60)],
    "chimes": [("hp", 600)],
}


def render_guzheng(S, L, rng):
    buf = np.zeros((2, L))
    count = 0

    def pan_for(m):
        return float(np.clip(-0.5 + (m - 45) / 50.0 * 0.6, -0.6, 0.2))

    def put(x, t, m):
        nonlocal count
        add_wrapped(buf, int(round(t * SR)), to_stereo(x, pan_for(m)))
        count += 1

    sec, sc = S.sec, S.scale
    for e in S.zheng:
        if e["kind"] == "gliss":
            t0 = sec(e["beat"])
            notes = [p for p in sc.notes if e["lo"] <= p <= e["hi"]]
            if not e["up"]:
                notes = notes[::-1]
            N = len(notes)
            for j, m in enumerate(notes):
                x = j / max(N - 1, 1)
                tj = t0 + e["dur"] * x ** 0.92 + rng.normal(0, 0.004)
                v = e["vel"][0] + (e["vel"][1] - e["vel"][0]) * x
                put(ins.guzheng_pluck(m, v * (1 + 0.08 * rng.standard_normal()), rng, max_s=4.5, noise=0.6), tj, m)
            continue

        m, v, orn = e["midi"], e["vel"], e.get("orn", "")
        t = sec(e["beat"]) + e.get("roll", 0) * 0.048 + rng.normal(0, 0.006)
        v = float(np.clip(v * (1 + 0.07 * rng.standard_normal()), 0.05, 1.0))
        dur_s = sec(e["beat"] + e.get("dur", 1.0)) - sec(e["beat"])

        if "f" in orn:  # 花指: 从低八度快速上行到目标音
            run = [sc.step(m, s) for s in range(-5, 0)]
            for j, rm in enumerate(run):
                put(ins.guzheng_pluck(rm, 0.22 + 0.04 * j, rng, max_s=3.0, noise=0.5), t - (5 - j) * 0.034, rm)
            put(ins.guzheng_pluck(m, v, rng, max_s=6.0), t, m)
            continue

        if "y" in orn:  # 摇指: 每秒约 12.5 次快速往复弹奏, 可叠加颤音
            n_total = int((dur_s + 0.5) * SR)
            vib = ins.bend_vibrato_up(n_total, start=0.6, depth=0.35, rate=5.2, ramp=0.8, rng=rng) if "~" in orn else None
            k = 0
            tt = 0.0
            step = 1 / 12.5
            while tt < dur_s - 0.05:
                last = tt + step >= dur_s - 0.05
                x = tt / dur_s
                vv = v * (0.55 + 0.45 * np.sin(np.pi * min(x * 1.15, 1.0)) ** 0.8) * (0.92 if k % 2 else 1.0)
                i0 = int(tt * SR)
                bend = None if vib is None else vib[i0:]
                put(ins.guzheng_pluck(m, vv, rng, bend=bend, max_s=6.0 if last else 1.0,
                                      damp_s=None if last else step + 0.02, bright=-0.1, noise=0.45),
                    t + tt + rng.normal(0, 0.003), m)
                tt += step * (1 + 0.05 * rng.standard_normal())
                k += 1
            continue

        n = int(8.0 * SR)
        bend = None
        if "~" in orn:
            bend = ins.bend_vibrato_up(n, start=0.28, depth=0.42, rate=5.5, ramp=0.35, decay=2.5, rng=rng)
        if "r" in orn:  # 回滑: 按出半音再回来 (3->4->3)
            b = ins.bend_bump(n, 1.0, 0.32, 0.2, 0.22, 0.28)
            bend = b if bend is None else bend + b
        if "b" in orn:  # 按滑: 弹低一弦, 按上来到目标音
            src = sc.below(m)
            b = ins.bend_glide(n, src - m, 0.06, 0.28)
            bend = b if bend is None else bend + b
        if "v" in orn:
            src = sc.above(m)
            b = ins.bend_glide(n, src - m, 0.08, 0.3)
            bend = b if bend is None else bend + b
        put(ins.guzheng_pluck(m, v, rng, bend=bend, max_s=8.0 if bend is not None or v > 0.55 else 6.5), t, m)
    return buf, count


def render_guqin(S, L, rng):
    buf = np.zeros((2, L))
    harm = np.zeros((2, L))
    sec = S.sec
    if S.qin_open is not None:
        ins.QIN_OPEN = set(S.qin_open)
    for e in S.qin:
        t = sec(e["beat"]) + rng.normal(0, 0.004)
        if e["kind"] == "harmonic":
            x = ins.guqin_harmonic(e["midi"], e["vel"], rng)
            add_wrapped(harm, int(round(t * SR)), to_stereo(x, float(rng.uniform(-0.3, 0.25))))
            continue
        m, v, orn = e["midi"], e["vel"], e.get("orn", "")
        dur_s = sec(e["beat"] + e.get("dur", 1)) - sec(e["beat"])
        max_s = float(min(9.0, dur_s + 3.5))
        n = int(max_s * SR)
        tt = np.arange(n) / SR
        bend = np.zeros(n)
        has_bend = False
        if "^" in orn:
            bend += ins.bend_glide(n, -1.6, 0.0, 0.22)
            has_bend = True
        if "v" in orn:
            bend += ins.bend_glide(n, 1.6, 0.0, 0.22)
            has_bend = True
        cur = m
        last_t = 0.0
        for rel_beat, m2 in e.get("slides", []):
            ts = sec(e["beat"] + rel_beat) - sec(e["beat"])
            bend += (m2 - cur) * ins.smoothstep((tt - (ts - 0.13)) / 0.22)
            cur = m2
            last_t = ts
            has_bend = True
        vib_orn = e.get("last_orn", orn) if e.get("slides") else orn
        if "~" in vib_orn:
            depth = 0.3 if m < 50 else 0.38
            vib = ins.bend_vibrato_sym(n, start=0.2, depth=depth, rate=4.0 + rng.uniform(-.3, .3), decay=1.8)
            sh = min(n, int(last_t * SR))
            bend[sh:] += vib[: n - sh]
            has_bend = True
        x = ins.guqin_pluck(m, v, rng, bend=bend if has_bend else None, max_s=max_s,
                            stopped=None if not e.get("slides") else True)
        add_wrapped(buf, int(round(t * SR)), to_stereo(x, -0.12 + 0.002 * (m - 50)))
    return buf, harm


def render_xiao(S, L, rng):
    buf = np.zeros((2, L))
    sec = S.sec
    notes = S.xiao
    bpb = S.timing.beats_per_bar
    if not notes:
        return buf, 0
    phrases, cur = [], [notes[0]]
    for a, b in zip(notes, notes[1:]):
        if abs(b.beat - (a.beat + a.dur)) < 1e-6:
            cur.append(b)
        else:
            phrases.append(cur)
            cur = [b]
    phrases.append(cur)
    for ph in phrases:
        nd = []
        for i, nt in enumerate(ph):
            prev = ph[i - 1] if i > 0 else None
            tongue = prev is None or prev.midi == nt.midi or prev.dur >= 1.5 or nt.beat % bpb == 0 and rng.random() < 0.35
            nd.append(dict(t0=sec(nt.beat), t1=sec(nt.beat + nt.dur), midi=nt.midi, vel=nt.vel, orn=nt.orn,
                           grace=nt.grace, tongue=tongue))
        T0, y = ins.xiao_phrase(nd, rng)
        add_wrapped(buf, int(round(T0 * SR)), to_stereo(y, 0.22, width_delay_ms=0.0))
    return buf, len(phrases)


def render_sheng(S, L, rng):
    buf = np.zeros((2, L))
    sec = S.sec
    for e in S.sheng:
        t0, t1 = sec(e["beat0"]), sec(e["beat1"])
        # 默认是铺底的长和弦 (慢起慢收); 旋律音 (和音) 会给出较短的 attack / release / hold
        x = ins.sheng_chord(e["notes"], t1 - t0 + e.get("hold", 0.3), e["vel"], rng,
                            attack=e.get("attack", 1.1), release=e.get("release", 1.4))
        add_wrapped(buf, int(round(t0 * SR)), to_stereo(x, 0.0, width_delay_ms=9.0))
    return buf


def render_bells(S, L, rng):
    bells = np.zeros((2, L))
    chimes = np.zeros((2, L))
    side = 1
    sec = S.sec
    for e in S.bells:
        t = sec(e["beat"])
        if e["kind"] == "zhong":
            add_wrapped(bells, int(round((t - 0.004) * SR)), to_stereo(ins.bianzhong(e["midi"], e["vel"], rng), 0.12))
        else:
            side = -side
            add_wrapped(chimes, int(round(t * SR)), to_stereo(ins.pengling(e["vel"], rng), 0.45 * side))
    # 风铃: 檐角铜铃随风轻响 (安静段落多一些). S.chimes 为 None 时不加.
    if S.chimes is None:
        return bells, chimes
    c = S.chimes
    t = c.get("start_s", 3.0)
    calm = c.get("calm_s", [])
    until = c.get("until_s", S.loop_seconds - 1)
    gap_calm, gap = c.get("gap_calm", (6, 11)), c.get("gap", (14, 24))
    vol = c.get("vel", (0.22, 0.4))
    pitches = c.get("pitches", [86, 88, 90, 93, 95, 98])
    while t < until:
        in_calm = any(a <= t < b for a, b in calm)
        for j in range(int(rng.integers(2, 5))):
            m = int(rng.choice(pitches))
            x = ins.wind_chime(m, float(rng.uniform(*vol)), rng)
            add_wrapped(chimes, int(round((t + j * rng.uniform(0.08, 0.25)) * SR)), to_stereo(x, float(rng.uniform(-0.75, 0.75))))
        t += rng.uniform(*gap_calm) if in_calm else rng.uniform(*gap)
    return bells, chimes


def periodic_ambience(L, rng):
    """频域生成的噪声天然首尾相接 (周期为 L)."""
    out = np.zeros((2, L))
    f = np.fft.rfftfreq(L, 1 / SR)
    for ch in range(2):
        spec = (rng.standard_normal(f.size) + 1j * rng.standard_normal(f.size))
        water = np.where((f > 150) & (f < 6000), 1.0, 0.0) / np.sqrt(np.maximum(f, 1) / 300)
        wind = np.where(f < 500, 1.0, 0.0) / np.sqrt(np.maximum(f, 20) / 40)
        x_w = np.fft.irfft(spec * water, n=L)
        spec2 = (rng.standard_normal(f.size) + 1j * rng.standard_normal(f.size))
        x_wind = np.fft.irfft(spec2 * wind, n=L)
        tt = np.arange(L) / L
        mod = 0.6 + 0.25 * np.sin(2 * np.pi * 3 * tt + ch) + 0.15 * np.sin(2 * np.pi * 7 * tt + 1.3 * ch)
        out[ch] = x_w / np.std(x_w) + 0.7 * x_wind / np.std(x_wind) * mod
    return out


def render_score(S, seed=2026, target_lufs=-16.0, ambience=False, log=print):
    """把一个 Score 渲染成首尾无缝的立体声混音. 返回 (mix[2, L], stems)."""
    rng = np.random.default_rng(seed)
    L = int(round(S.loop_seconds * SR))
    t_start = time.time()

    stems = {}
    stems["zheng"], n_z = render_guzheng(S, L, rng)
    log(f"古筝 {n_z} 次拨弦  ({time.time() - t_start:.1f}s)")
    stems["qin"], stems["qin_harm"] = render_guqin(S, L, rng)
    log(f"古琴  ({time.time() - t_start:.1f}s)")
    stems["xiao"], n_p = render_xiao(S, L, rng)
    log(f"箫 {n_p} 个乐句  ({time.time() - t_start:.1f}s)")
    stems["sheng"] = render_sheng(S, L, rng)
    log(f"笙  ({time.time() - t_start:.1f}s)")
    stems["bells"], stems["chimes"] = render_bells(S, L, rng)
    log(f"编钟/碰铃/风铃  ({time.time() - t_start:.1f}s)")
    if ambience:
        stems["amb"] = periodic_ambience(L, rng)

    target = {**STEM_TARGET, **S.mix}
    sends = {**REVERB_SEND, **S.send}
    dry = np.zeros((2, L))
    send = np.zeros((2, L))
    for name in list(stems):
        x = stems[name]
        if not np.any(x):          # 本编配里没有这件乐器
            del stems[name]
            continue
        if name in STEM_EQ:
            x = eq_circular(x, STEM_EQ[name])
        lu = loudness(x)
        g = 10 ** ((target[name] - lu) / 20)
        x = x * g
        stems[name] = x
        log(f"  {name:9s} {lu:7.2f} LUFS -> {target[name]:.1f}  (gain {20 * np.log10(g):+.1f} dB)")
        dry += x
        send += x * sends[name]

    ir = make_ir()
    wet = reverb_circular(send, ir)
    wet = eq_circular(wet, [("hp", 120), ("hs", 7000, -2.5)])
    mix = dry + S.reverb_gain * wet
    mix = eq_circular(mix, [("hp", 28), ("hs", 12000, -1.0)])

    # 母带: 压缩/限幅在三圈拼接上做, 取中间一圈 -> 循环点前后增益状态一致
    mix *= 10 ** ((-18.0 - loudness(mix)) / 20)
    tiled = np.concatenate([mix, mix, mix], axis=1)
    tiled = compress(tiled, threshold_db=-24.0, ratio=1.7, attack=0.05, release=0.6)
    mix = tiled[:, L:2 * L]
    mix *= 10 ** ((target_lufs - loudness(mix)) / 20)
    tiled = limit(np.concatenate([mix, mix, mix], axis=1), ceiling_db=-1.2)
    mix = tiled[:, L:2 * L]
    log(f"母带: {loudness(mix):.2f} LUFS, 真峰值 {true_peak_db(mix):.2f} dBTP, 时长 {L / SR:.2f}s  ({time.time() - t_start:.0f}s)")
    return mix, stems


def write_audio(mix, wav: Path, mp3_kbps: int = 256):
    wav.parent.mkdir(parents=True, exist_ok=True)
    wavfile.write(wav, SR, mix.T.astype(np.float32))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-c:a", "libmp3lame", "-b:a", f"{mp3_kbps}k",
                    str(wav.with_suffix(".mp3"))], check=True)


def _render_arrangement(job):
    piece_name, arr, seed, target = job
    from .export_events import build_from_score
    mod = pieces.load(piece_name)
    S = mod.build(arr)
    tag = f"[{mod.TITLE}·{S.arrangement_title}]"
    mix, _ = render_score(S, seed=seed, target_lufs=target, log=lambda m: print(tag, m, flush=True))
    d = OUT / "music" / piece_name
    write_audio(mix, d / f"{piece_name}_{arr}.wav", mp3_kbps=192)
    (d / f"{piece_name}_{arr}_events.json").write_text(build_from_score(S, as_json=True), encoding="utf-8")
    return arr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--piece", default="yunque", help="曲目: yunque / qianli / moyun / dengying")
    ap.add_argument("--arr", default=None, help="编配 id, 或 all (默认: 《云阙》为 full)")
    ap.add_argument("--jobs", type=int, default=3, help="并行渲染的编配数")
    ap.add_argument("--ambience", action="store_true")
    ap.add_argument("--stems", action="store_true")
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--target-lufs", type=float, default=-16.0)
    ap.add_argument("--name", default="yunque_loop")
    args = ap.parse_args()

    OUT.mkdir(exist_ok=True)
    if args.piece != "yunque":
        mod = pieces.load(args.piece)
        arrs = list(mod.ARRANGEMENTS) if args.arr in (None, "all") else args.arr.split(",")
        # 每个编配的随机种子只取决于它在 ARRANGEMENTS 里的位置: 单独重渲某个编配, 结果与 --arr all 时相同
        order = list(mod.ARRANGEMENTS)
        jobs = [(args.piece, a, args.seed + order.index(a), args.target_lufs) for a in arrs]
        if args.jobs > 1 and len(jobs) > 1:
            import multiprocessing as mp
            with mp.get_context("fork").Pool(min(args.jobs, len(jobs))) as pool:
                for a in pool.imap_unordered(_render_arrangement, jobs):
                    print(f"完成 {args.piece}_{a}", flush=True)
        else:
            for j in jobs:
                print(f"完成 {args.piece}_{_render_arrangement(j)}", flush=True)
        return

    # 《云阙》: 与改造前完全相同的流程与输出文件名
    S = pieces.load("yunque").build("full")
    t_start = time.time()
    mix, stems = render_score(S, seed=args.seed, target_lufs=args.target_lufs, ambience=args.ambience)
    wav = OUT / f"{args.name}.wav"
    write_audio(mix, wav)
    if args.stems:
        sd = OUT / "stems"
        sd.mkdir(exist_ok=True)
        for name, x in stems.items():
            wavfile.write(sd / f"{name}.wav", SR, x.T.astype(np.float32))
    np.save(OUT / f"{args.name}_mix.npy", mix.astype(np.float32))
    print(f"完成: {wav}  ({time.time() - t_start:.1f}s)")


if __name__ == "__main__":
    main()
