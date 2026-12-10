"""导出新曲目 (千里 / 墨韵 / 灯影) 的简谱文档与各编配的 MIDI.

    python -m music.export_suite qianli          # -> score/qianli_jianpu.md, score/qianli/qianli_<编配>.mid
    python -m music.export_suite all

MIDI 为"谱面版": 恒定速度, 不含合成时的弹性速度与装饰音弯音, 方便打谱和换音源.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import mido

from . import pieces
from .export_score import LEGEND, TPB, TRACKS, _vel, jianpu_lines
from .pieces.base import HOUR_ORDER, HOUR_ROUNDS

ROOT = Path(__file__).resolve().parents[1]
SCORE_DIR = ROOT / "score"
NEW_PIECES = ["qianli", "moyun", "dengying"]


def collect_score(S) -> dict[str, list[tuple[float, float, int, int]]]:
    """各声部音符 (起拍, 时值拍, midi, 力度)."""
    notes = {k: [] for k in TRACKS}
    for n in S.xiao:
        notes["xiao"].append((n.beat, n.dur, int(n.midi), _vel(n.vel)))
    for e in S.zheng:
        if e["kind"] == "gliss":
            seq, m = [], e["lo"]
            while m <= e["hi"]:
                seq.append(m)
                m = S.scale.above(m)
            if not e["up"]:
                seq = seq[::-1]
            v0, v1 = e["vel"]
            dur_b = e["dur"] / S.timing.sec_per_beat
            for k, m in enumerate(seq):
                f = k / max(1, len(seq) - 1)
                notes["zheng"].append((e["beat"] + dur_b * f, 0.5, m, _vel(v0 + (v1 - v0) * f)))
        else:
            beat = e["beat"] + e.get("roll", 0) * 0.048
            notes["zheng"].append((beat, min(e.get("dur", 1.0), 4.0), int(e["midi"]), _vel(e["vel"])))
    for e in S.qin:
        dur = 1.5 if e["kind"] == "harmonic" else min(e.get("dur", 1.0), 8.0)
        notes["qin"].append((e["beat"], dur, int(e["midi"]), _vel(e["vel"])))
        for off, m in e.get("slides", []):
            notes["qin"].append((e["beat"] + off, 0.9, int(m), _vel(e["vel"] * 0.7)))
    for e in S.sheng:
        for m in e["notes"]:
            notes["sheng"].append((e["beat0"], e["beat1"] - e["beat0"], int(m), _vel(e["vel"])))
    for e in S.bells:
        if e["kind"] == "zhong":
            notes["zhong"].append((e["beat"], 4.0, int(e["midi"]), _vel(e["vel"])))
        else:
            notes["ling"].append((e["beat"], 2.0, 93, _vel(e["vel"])))
    return {k: v for k, v in notes.items() if v}


def write_midi(mod, S, path: Path):
    T = S.timing
    total = int(T.total_beats * TPB)
    mid = mido.MidiFile(type=1, ticks_per_beat=TPB)
    meta = mido.MidiTrack()
    meta.append(mido.MetaMessage("track_name", name=f"{mod.PINYIN} {S.arrangement}", time=0))
    meta.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(T.bpm), time=0))
    meta.append(mido.MetaMessage("time_signature", numerator=T.beats_per_bar, denominator=4, time=0))
    meta.append(mido.MetaMessage("key_signature", key=mod.KEY_MIDI, time=0))
    last = 0
    for name, a, _b in S.sections:
        t = int(round(T.bb(a) * TPB))
        meta.append(mido.MetaMessage("marker", text=mod.SECTION_DESC[name.split()[0]][0], time=t - last))
        last = t
    meta.append(mido.MetaMessage("end_of_track", time=total - last))
    mid.tracks.append(meta)
    for key, items in collect_score(S).items():
        name, ch, prog = TRACKS[key]
        tr = mido.MidiTrack()
        tr.append(mido.MetaMessage("track_name", name=name, time=0))
        tr.append(mido.Message("program_change", channel=ch, program=prog, time=0))
        ev = []
        for beat, dur, m, v in items:
            t0 = max(0, int(round(beat * TPB)))
            t1 = min(int(round((beat + dur) * TPB)) - 1, total)
            ev.append((t0, 1, m, v))
            ev.append((max(t1, t0 + 1), 0, m, 0))
        ev.sort(key=lambda x: (x[0], x[1]))
        now = 0
        for t, on, m, v in ev:
            tr.append(mido.Message("note_on" if on else "note_off", channel=ch, note=m, velocity=v, time=t - now))
            now = t
        mid.tracks.append(tr)
    path.parent.mkdir(parents=True, exist_ok=True)
    mid.save(path)


def _mmss(t: float) -> str:
    return f"{int(t // 60)}:{t % 60:04.1f}"


_LETTER = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]


def _root_name(scale, m: int) -> str:
    deg = {0: "1", 2: "2", 4: "3", 7: "5", 9: "6"}[(m - scale.tonic) % 12]
    return f"{deg}({_LETTER[m % 12]})"


def build_markdown(name: str) -> str:
    mod = pieces.load(name)
    S = mod.build("full")
    T = S.timing
    m, s = divmod(round(T.loop_seconds), 60)
    out = [
        f"# 《{mod.TITLE}》简谱",
        "",
        f"原创古风纯音乐 · {mod.KEY} · {T.beats_per_bar}/4 · ♩ = {T.bpm:g} · {T.n_bars} 小节 ({m}分{s:02d}秒) · "
        f"{len(mod.ARRANGEMENTS)} 个编配, 可任意顺序首尾相接",
        "",
        f"> 本谱由 `python -m music.export_suite {name}` 从 `music/pieces/{name}.py` 自动生成, 与音频一致 "
        "(合成时另有乐句末的弹性速度与装饰音).",
        f"> 五线谱: 把 `score/{name}/{name}_<编配>.mid` 导入 MuseScore (免费) 即可得到总谱与分谱.",
        "",
        "## 曲式",
        "",
        "| 段落 | 小节 | 时间 | 内容 |",
        "|---|---|---|---|",
    ]
    for sec_name, a, b in S.sections:
        t0 = S.sec(T.bb(a))
        t1 = S.sec(T.bb(b + 1)) if b < T.n_bars else T.loop_seconds
        out.append(f"| {sec_name} | {a}–{b} | {_mmss(t0)}–{_mmss(t1)} | {mod.SECTION_DESC[sec_name.split()[0]][1]} |")
    out += ["", "## 五个编配", "", "| 编配 | 音频 | 配器与写法 |", "|---|---|---|"]
    for arr, title in mod.ARRANGEMENTS.items():
        out.append(f"| {title} `{arr}` | `{name}_{arr}.mp3` | {mod.ARR_NOTES[arr]} |")
    order = " → ".join(mod.ARRANGEMENTS[a] for a in HOUR_ORDER)
    out += ["", "## 一小时版", "",
            f"五个编配按 {order} 的顺序轮流 {HOUR_ROUNDS} 遍, 共 {HOUR_ROUNDS * len(HOUR_ORDER)} 首, "
            f"正好 {HOUR_ROUNDS * len(HOUR_ORDER) * T.loop_seconds / 60:.0f} 分钟. 每首的最后一声都在曲末前约 10 秒, "
            "余音在本首之内散尽, 所以任意两首相接都没有接缝 (`python -m music.check_suite " + name + "` 可检查).",
            "", *LEGEND, ""]
    for title, items in mod.SCORE_PARTS:
        out += [f"## {title}", ""]
        for label, text, bar in items:
            out += [f"**{label}**", "", "```"] + jianpu_lines(text, bar) + ["```", ""]
    roots = [_root_name(S.scale, r) for r in mod.ROOTS]
    bpl = 8
    out += ["## 根音进行", "", "伴奏 (古筝分解和弦、笙、古琴低音、编钟) 按每小节的根音 (低音区) 生成:", "", "```"]
    for i in range(0, len(roots), bpl):
        out.append(f"{i + 1:>3}  | " + " ".join(f"{r:<5}" for r in roots[i:i + bpl]).rstrip())
    out += ["```", ""]
    return "\n".join(out)


def export(name: str):
    mod = pieces.load(name)
    SCORE_DIR.mkdir(exist_ok=True)
    md = SCORE_DIR / f"{name}_jianpu.md"
    md.write_text(build_markdown(name), encoding="utf-8")
    print(md)
    for arr in mod.ARRANGEMENTS:
        p = SCORE_DIR / name / f"{name}_{arr}.mid"
        write_midi(mod, mod.build(arr), p)
        print(" ", p.relative_to(ROOT), p.stat().st_size, "bytes")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("piece", help="qianli / moyun / dengying / all")
    args = ap.parse_args()
    for name in NEW_PIECES if args.piece == "all" else [args.piece]:
        export(name)


if __name__ == "__main__":
    main()
