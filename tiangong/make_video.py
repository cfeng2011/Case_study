"""成片组装: 192 秒无缝循环画面 + 192 秒无缝循环音乐 -> 演示版 / 任意时长长视频.

    python make_video.py                    # 演示版: 1 遍 (3分12秒), 片头标题 + 云雾色淡入淡出
    python make_video.py --minutes 60       # 长视频: 拼到 >= 60 分钟 (19 遍 = 60分48秒)
    python make_video.py --loops 10         # 直接指定遍数
    python make_video.py --loop-only        # 纯循环版: 无标题、无淡入淡出 (店铺/大屏/直播间循环)

原理: 只有首段 (淡入 + 标题) 和末段 (淡出) 需要重新编码, 中间各遍直接流复制拼接,
所以 1 小时成片也只需 2~3 分钟. 音乐用无损 WAV 首尾相接后整体编码一次 AAC, 循环点无缝.
"""
from __future__ import annotations

import argparse
import math
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
LOOP_S = 192.0
FPS = 30
W, H = 1920, 1080
MIST = "0xEFEAE2"  # 淡入淡出用云雾色, 而非黑场: 从云中来, 归云中去

# 必须与 visuals/render.py 的编码参数一致, 才能与中间段流复制拼接
X264 = ["-c:v", "libx264", "-preset", "medium", "-pix_fmt", "yuv420p", "-g", str(FPS * 4), "-r", str(FPS)]


def run(cmd):
    print("  $", " ".join(str(c) for c in cmd[:6]), "...", flush=True)
    subprocess.run([str(c) for c in cmd], check=True)


def ensure_inputs(args):
    video = Path(args.video)
    audio = Path(args.audio)
    if not audio.exists():
        print("未找到无损循环音频, 先渲染音乐 (约 4 分钟)...")
        run([sys.executable, "-m", "music.render"])
    if not video.exists():
        sys.exit(f"未找到 {video}. 请先运行: python -m visuals.render   (4 核约 7 分钟)")
    title = OUT / "title_overlay.png"
    if not title.exists():
        run([sys.executable, "-m", "visuals.title", "--out", title])
    return video, audio, title


def encode_segment(src, dst, title=None, fade_in=0.0, fade_out=0.0, crf=20):
    """重编码一遍循环: 可选片头标题 (1.8s 淡入, 10.5s 起淡出) 与整体云雾色淡入/淡出."""
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", src]
    chain = "[0:v]"
    graph = []
    if title is not None:
        cmd += ["-loop", "1", "-framerate", str(FPS), "-t", "14", "-i", title]
        graph.append("[1:v]format=rgba,fade=t=in:st=1.8:d=2.6:alpha=1,fade=t=out:st=10.5:d=3:alpha=1[t]")
        graph.append(f"{chain}[t]overlay=0:0:eof_action=pass[ov]")
        chain = "[ov]"
    # 云雾色淡入/淡出: 叠一层 alpha 渐变的纯色层, 不用 fade 滤镜的 color 模式 ——
    # 后者会让淡变区间以外的所有帧也整体暗约 1 级, 与流复制的中间段拼接时出现亮度台阶.
    # 纯色层只在淡变区间存在, 其余时间 overlay 原样透传.
    solid = f"color=c={MIST}:s={W}x{H}:r={FPS}"
    if fade_in > 0:
        graph.append(f"{solid}:d={fade_in},format=yuva420p,fade=t=out:st=0:d={fade_in}:alpha=1[mist_in]")
        graph.append(f"{chain}[mist_in]overlay=0:0:eof_action=pass[fi]")
        chain = "[fi]"
    if fade_out > 0:
        st = LOOP_S - fade_out
        graph.append(f"{solid}:d={fade_out},format=yuva420p,fade=t=in:st=0:d={fade_out}:alpha=1,"
                     f"setpts=PTS+{st}/TB[mist_out]")
        graph.append(f"{chain}[mist_out]overlay=0:0:eof_action=pass[fo]")
        chain = "[fo]"
    graph.append(f"{chain}format=yuv420p[v]")
    cmd += ["-filter_complex", ";".join(graph), "-map", "[v]", "-an", *X264, "-crf", str(crf), dst]
    run(cmd)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--minutes", type=float, default=None, help="目标时长 (分钟), 向上取整到整遍")
    ap.add_argument("--loops", type=int, default=None, help="循环遍数 (与 --minutes 二选一)")
    ap.add_argument("--loop-only", action="store_true", help="不加标题与淡入淡出")
    ap.add_argument("--video", default=str(OUT / "tiangong_loop_silent.mp4"))
    ap.add_argument("--audio", default=str(OUT / "yunque_loop.wav"))
    ap.add_argument("--abr", default="256k", help="AAC 码率")
    ap.add_argument("--crf", type=int, default=20, help="首尾段重编码质量; 与画面渲染保持一致才能与中间段无缝流复制")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    n = args.loops or (math.ceil(args.minutes * 60 / LOOP_S - 1e-9) if args.minutes else 1)
    n = max(1, n)
    total = n * LOOP_S
    if args.out is None:
        if args.loop_only:
            name = f"tiangong_yunque_loop_x{n}.mp4"
        elif n == 1:
            name = "tiangong_yunque_demo.mp4"
        else:
            name = f"tiangong_yunque_{round(total / 60)}min.mp4"
        args.out = str(OUT / name)
    video, audio, title = ensure_inputs(args)
    t0 = time.time()
    print(f"组装 {n} 遍 = {int(total // 60)}分{int(total % 60):02d}秒 -> {args.out}")

    seg_dir = OUT / "_segments"
    seg_dir.mkdir(parents=True, exist_ok=True)
    if args.loop_only:
        segs = [video] * n
    elif n == 1:
        one = seg_dir / "single.mp4"
        encode_segment(video, one, title=title, fade_in=2.5, fade_out=6.0, crf=args.crf)
        segs = [one]
    else:
        first, last = seg_dir / "first.mp4", seg_dir / "last.mp4"
        encode_segment(video, first, title=title, fade_in=2.5, crf=args.crf)
        encode_segment(video, last, fade_out=6.0, crf=args.crf)
        segs = [first] + [video] * (n - 2) + [last]

    vlist = seg_dir / "video.txt"
    vlist.write_text("".join(f"file '{Path(s).resolve()}'\n" for s in segs))
    alist = seg_dir / "audio.txt"
    alist.write_text(f"file '{Path(audio).resolve()}'\n" * n)

    afilt = "anull" if args.loop_only else f"afade=t=in:d=2.5,afade=t=out:st={total - 8:.3f}:d=8"
    run(["ffmpeg", "-y", "-loglevel", "error",
         "-f", "concat", "-safe", "0", "-i", vlist,
         "-f", "concat", "-safe", "0", "-i", alist,
         "-filter_complex", f"[1:a]{afilt},aresample=48000[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", args.abr,
         "-t", f"{total:.3f}", "-movflags", "+faststart", args.out])
    shutil.rmtree(seg_dir, ignore_errors=True)
    size = Path(args.out).stat().st_size / 1e6
    print(f"完成 {args.out}  ({size:.0f} MB, 用时 {time.time() - t0:.0f}s)")


if __name__ == "__main__":
    main()
