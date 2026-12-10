"""质检: 检查一首曲子各编配的响度、峰值、时长, 以及首尾接口是否干净.

    python -m music.check_suite qianli            # 打印表格
    python -m music.check_suite qianli --plot     # 另存 output/music/qianli/qianli_check.png (短时响度曲线)

"自然收尾"的要求: 曲末最后 0.5 秒的余音要足够轻 (默认 <= -50 dBFS), 开头 60 ms 也只有余音,
这样同一首曲子的任意两个编配首尾相接都不会有可闻的接缝.
"""
from __future__ import annotations

import argparse
import itertools
from pathlib import Path

import numpy as np
import pyloudnorm as pyln
from scipy.io import wavfile

from .dsp import true_peak_db

ROOT = Path(__file__).resolve().parents[1]


def _db(x):
    return float(20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-12))


def short_term(x, sr, win=3.0, hop=1.0):
    meter = pyln.Meter(sr)
    n, h = int(win * sr), int(hop * sr)
    xs = np.concatenate([x, x[:, :n]], axis=1)  # 循环: 曲末的窗口接回开头
    out = []
    for i in range(0, x.shape[1], h):
        with np.errstate(divide="ignore"):
            out.append(meter.integrated_loudness(xs[:, i:i + n].T))
    return np.maximum(np.array(out), -70.0)


def analyse(wav: Path):
    sr, data = wavfile.read(wav)
    x = data.T.astype(np.float64)
    if data.dtype.kind == "i":
        x /= float(np.iinfo(data.dtype).max)
    st = short_term(x, sr)
    body = st[: int(len(st) * 0.93)]
    quiet = max((len(list(g)) for k, g in itertools.groupby(body < -36.0) if k), default=0)
    return dict(name=wav.stem, sr=sr, x=x, dur=x.shape[1] / sr, lufs=pyln.Meter(sr).integrated_loudness(x.T),
                tp=true_peak_db(x), tail=_db(x[:, -sr // 2:]), head=_db(x[:, : int(0.06 * sr)]),
                st=st, st_max=float(st.max()), st_p10=float(np.percentile(body, 10)), quiet=quiet)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("piece")
    ap.add_argument("--plot", action="store_true")
    ap.add_argument("--tail-max", type=float, default=-50.0)
    args = ap.parse_args()
    d = ROOT / "output" / "music" / args.piece
    wavs = sorted(d.glob(f"{args.piece}_*.wav"))
    if not wavs:
        raise SystemExit(f"没有找到 {d}/{args.piece}_*.wav")
    res = [analyse(w) for w in wavs]
    print(f"{'编配':24s} {'时长':>8s} {'LUFS':>7s} {'真峰值':>7s} {'短时最大':>8s} {'P10':>6s} {'最长静段':>8s} {'曲末0.5s':>9s} {'开头60ms':>9s}")
    ok = True
    for r in res:
        flag = "" if r["tail"] <= args.tail_max and r["head"] <= args.tail_max else "  <-- 接口偏响"
        ok &= not flag
        print(f"{r['name']:24s} {r['dur']:7.2f}s {r['lufs']:7.2f} {r['tp']:7.2f} {r['st_max']:8.1f} {r['st_p10']:6.1f} "
              f"{r['quiet']:6d} s {r['tail']:8.1f} {r['head']:8.1f}{flag}")
    # 任意两条首尾相接时, 接口两侧的样本跳变
    jump = max(float(np.max(np.abs(a["x"][:, -1] - b["x"][:, 0]))) for a in res for b in res)
    print(f"任意两轨相接的最大样本跳变: {jump:.5f} ({20 * np.log10(jump + 1e-12):.1f} dBFS)")
    print("接口检查:", "通过" if ok else "未通过")
    if args.plot:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, axes = plt.subplots(len(res), 1, figsize=(12, 1.6 * len(res)), sharex=True)
        for ax, r in zip(np.atleast_1d(axes), res):
            t = np.arange(len(r["st"]))
            ax.plot(t, r["st"], lw=1.0, color="#3b5b7a")
            ax.set_ylim(-60, -8)
            ax.set_ylabel("LUFS-S", fontsize=8)
            ax.text(0.005, 0.86, r["name"], transform=ax.transAxes, fontsize=9)
            ax.grid(alpha=0.25)
        np.atleast_1d(axes)[-1].set_xlabel("seconds (3 s window)")
        fig.tight_layout()
        out = d / f"{args.piece}_check.png"
        fig.savefig(out, dpi=110)
        print("图:", out)


if __name__ == "__main__":
    main()
