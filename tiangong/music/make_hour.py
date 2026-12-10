"""把一首曲子的五个编配接成一小时的音频, 并生成章节列表与播放清单 (视频对拍用).

    python -m music.make_hour qianli          # 需要先 python -m music.render --piece qianli --arr all
    python -m music.make_hour all

输出 (output/music/<曲名>/):
  <曲名>_60min.mp3            五个编配按 HOUR_ORDER 轮流 HOUR_ROUNDS 遍 (WAV 无损拼接, 只编码一次)
  <曲名>_60min_chapters.txt   章节时间 (可直接贴到视频简介)
  <曲名>_60min_playlist.json  每一首的起止时间、编配、段落时间, 以及对应的 events.json (视频按它对拍)
"""
from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
import wave
from pathlib import Path

from . import pieces
from .pieces.base import HOUR_ORDER, HOUR_ROUNDS

ROOT = Path(__file__).resolve().parents[1]


def _clock(t: float) -> str:
    t = int(round(t))
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def _wav_seconds(p: Path) -> float:
    try:
        with wave.open(str(p)) as w:
            return w.getnframes() / w.getframerate()
    except wave.Error:  # 32 位浮点 WAV, wave 模块读不了, 用 ffprobe
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                             capture_output=True, text=True, check=True).stdout
        return float(out)


def make_hour(name: str, rounds: int = HOUR_ROUNDS, order=HOUR_ORDER, kbps: int = 192) -> Path:
    mod = pieces.load(name)
    d = ROOT / "output" / "music" / name
    seq = [a for _ in range(rounds) for a in order]
    wavs = [d / f"{name}_{a}.wav" for a in seq]
    missing = sorted({str(w) for w in wavs if not w.exists()})
    if missing:
        raise SystemExit("缺少音轨, 先渲染: python -m music.render --piece %s --arr all\n  %s" % (name, "\n  ".join(missing)))

    segs, chapters, t = [], [], 0.0
    for i, (a, w) in enumerate(zip(seq, wavs)):
        dur = _wav_seconds(w)
        ev = json.loads((d / f"{name}_{a}_events.json").read_text(encoding="utf-8"))
        segs.append(dict(index=i, start=round(t, 3), end=round(t + dur, 3), arrangement=a,
                         arrangement_title=mod.ARRANGEMENTS[a], round=i // len(order) + 1,
                         events=f"{name}_{a}_events.json",
                         sections=[dict(name=s["name"], start=round(t + s["start"], 3), end=round(t + s["end"], 3))
                                   for s in ev["sections"]]))
        chapters.append(f"{_clock(t)} 《{mod.TITLE}》{mod.ARRANGEMENTS[a]}")
        t += dur

    out = d / f"{name}_60min.mp3"
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
        for w in wavs:
            f.write(f"file '{w}'\n")
        lst = f.name
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-c:a", "libmp3lame", "-b:a", f"{kbps}k", "-id3v2_version", "3",
                    "-metadata", f"title={mod.TITLE} (一小时版)", "-metadata", "artist=天宫 · 原创古风",
                    str(out)], check=True)
    Path(lst).unlink()
    (d / f"{name}_60min_chapters.txt").write_text("\n".join(chapters) + "\n", encoding="utf-8")
    (d / f"{name}_60min_playlist.json").write_text(json.dumps(dict(
        piece=name, title=mod.TITLE, total_seconds=round(t, 3), order=list(order), rounds=rounds, tracks=segs),
        ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{out}  ({t / 60:.2f} 分钟, {out.stat().st_size / 1e6:.1f} MB)")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("piece", help="qianli / moyun / dengying / all")
    ap.add_argument("--rounds", type=int, default=HOUR_ROUNDS)
    ap.add_argument("--kbps", type=int, default=192)
    args = ap.parse_args()
    for name in ["qianli", "moyun", "dengying"] if args.piece == "all" else [args.piece]:
        make_hour(name, rounds=args.rounds, kbps=args.kbps)


if __name__ == "__main__":
    main()
