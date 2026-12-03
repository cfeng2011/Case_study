"""导出《云阙》乐谱: 简谱文档 (给演奏家看) + MIDI (导入 MuseScore / DAW 出五线谱或换音源).

    python -m music.export_score      # -> score/yunque_jianpu.md, score/yunque.mid

MIDI 为"谱面版": 恒定 ♩=60, 不含合成时的弹性速度与装饰音弯音, 方便打谱和重新编配.
"""
from __future__ import annotations

import math
import re
from pathlib import Path

import mido

from . import score
from .jianpu import _TOKEN, penta_above
from .score import bb

ROOT = Path(__file__).resolve().parents[1]
SCORE_DIR = ROOT / "score"
TPB = 480

# ---------------------------------------------------------------------------
# MIDI
# ---------------------------------------------------------------------------
# (轨名, 通道, GM 音色号[0 起]) —— GM 里没有民族乐器, 选最接近的音色占位.
# 轨名/标记用拼音: MIDI 文本默认 Latin-1, 中文在不少 DAW 里会乱码.
TRACKS = {
    "xiao": ("Xiao", 0, 77),          # Shakuhachi
    "zheng": ("Guzheng", 1, 107),   # Koto
    "qin": ("Guqin", 2, 107),       # Koto
    "sheng": ("Sheng", 3, 20),        # Reed Organ
    "zhong": ("Bianzhong", 4, 14),  # Tubular Bells
    "ling": ("Pengling", 5, 112),   # Tinkle Bell
}


def _vel(v: float) -> int:
    return int(max(1, min(127, round(v * 118))))


def collect() -> dict[str, list[tuple[float, float, int, int]]]:
    """各声部音符 (起拍, 时值拍, midi, 力度)."""
    notes = {k: [] for k in TRACKS}
    for n in score.xiao_notes():
        if n.midi > 0:
            notes["xiao"].append((n.beat, n.dur, int(n.midi), _vel(n.vel)))
    for e in score.guzheng_events():
        if e["kind"] == "gliss":
            seq, m = [], e["lo"]
            while m <= e["hi"]:
                seq.append(m)
                m = penta_above(m)
            if not e["up"]:
                seq = seq[::-1]
            v0, v1 = e["vel"]
            for k, m in enumerate(seq):
                f = k / max(1, len(seq) - 1)
                notes["zheng"].append((e["beat"] + e["dur"] * f, 0.5, m, _vel(v0 + (v1 - v0) * f)))
        else:
            beat = e["beat"] + e.get("roll", 0) * 0.048
            notes["zheng"].append((beat, min(e.get("dur", 1.0), 4.0), int(e["midi"]), _vel(e["vel"])))
    for e in score.guqin_events():
        dur = 1.5 if e["kind"] == "harmonic" else min(e.get("dur", 1.0), 8.0)
        notes["qin"].append((e["beat"], dur, int(e["midi"]), _vel(e["vel"])))
        for off, m in e.get("slides", []):  # 走音: 谱面上记成连奏的下一个音
            notes["qin"].append((e["beat"] + off, 0.9, int(m), _vel(e["vel"] * 0.7)))
    for e in score.sheng_events():
        for m in e["notes"]:
            notes["sheng"].append((e["beat0"], e["beat1"] - e["beat0"], int(m), _vel(e["vel"])))
    for e in score.bell_events():
        if e["kind"] == "zhong":
            notes["zhong"].append((e["beat"], 4.0, int(e["midi"]), _vel(e["vel"])))
        else:
            notes["ling"].append((e["beat"], 2.0, 93, _vel(e["vel"])))
    return notes


def write_midi(path: Path):
    mid = mido.MidiFile(type=1, ticks_per_beat=TPB)
    meta = mido.MidiTrack()
    meta.append(mido.MetaMessage("track_name", name="Yunque", time=0))
    meta.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(score.BPM), time=0))
    meta.append(mido.MetaMessage("time_signature", numerator=4, denominator=4, time=0))
    meta.append(mido.MetaMessage("key_signature", key="D", time=0))
    last = 0
    pinyin = {"A": "A Yunqi", "B": "B Xianque", "C": "C Yunshen", "B'": "B' Hegui", "O": "O Guiyun"}
    for name, a, _b in score.SECTIONS:
        t = int(round(bb(a) * TPB))
        meta.append(mido.MetaMessage("marker", text=pinyin[name.split()[0]], time=t - last))
        last = t
    meta.append(mido.MetaMessage("end_of_track", time=int(score.TOTAL_BEATS * TPB) - last))
    mid.tracks.append(meta)

    for key, items in collect().items():
        name, ch, prog = TRACKS[key]
        tr = mido.MidiTrack()
        tr.append(mido.MetaMessage("track_name", name=name, time=0))
        tr.append(mido.Message("program_change", channel=ch, program=prog, time=0))
        ev = []
        for beat, dur, m, v in items:
            t0 = int(round(beat * TPB))
            t1 = min(int(round((beat + dur) * TPB)) - 1, score.TOTAL_BEATS * TPB)
            ev.append((t0, 1, m, v))
            ev.append((max(t1, t0 + 1), 0, m, 0))
        ev.sort(key=lambda x: (x[0], x[1]))  # 同一时刻先关后开
        now = 0
        for t, on, m, v in ev:
            tr.append(mido.Message("note_on" if on else "note_off", channel=ch, note=m, velocity=v, time=t - now))
            now = t
        mid.tracks.append(tr)
    path.parent.mkdir(parents=True, exist_ok=True)
    mid.save(path)


# ---------------------------------------------------------------------------
# 简谱 (Unicode 组合符号: 高音点在上, 低音点在下, 下划线 = 八分音符)
# ---------------------------------------------------------------------------
DOT_HI = {1: "̇", 2: "̈"}
DOT_LO = {1: "̣", 2: "̤"}
ORN_MARK = {"~": "～", "^": "↗", "v": "↘", "y": "(摇)", "h": "°", "r": "(回)", "b": "(滑)", "f": "(花)", "-": "⌒", ">": ">"}


def _pitch(p: str, o: str, underline: int = 0) -> str:
    s = p
    hi, lo = o.count("'"), o.count(",")
    if hi:
        s += DOT_HI[min(hi, 2)]
    if lo:
        s += DOT_LO[min(lo, 2)]
    s += "̲" * min(underline, 1) + "̳" * (underline >= 2)
    return s


def jianpu_lines(text: str, start_bar: int, bars_per_line: int = 4) -> list[str]:
    bars_out = []
    for bar_text in text.split("|"):
        toks = [_TOKEN.match(t) for t in bar_text.split()]
        if not toks:
            continue
        groups: dict[int, str] = {}
        pos = 0.0
        for k, m in enumerate(toks):
            d = float(m["d"])
            nxt = toks[k + 1] if k + 1 < len(toks) else None
            breath = (nxt is not None and nxt["p"] == "0" and float(nxt["d"]) == 0.5 and d >= 2.5 and d % 1 == 0.5)
            if m["p"] == "0" and d == 0.5 and k > 0 and pos % 1 == 0.5 and getattr(jianpu_lines, "_skip", False):
                jianpu_lines._skip = False
                groups[int(pos)] = groups.get(int(pos), "") + " V"
                pos += d
                continue
            under = 1 if d == 0.5 else (2 if d == 0.25 else 0)
            orn = "".join(ORN_MARK.get(c, "") for c in m["orn"])
            g = f"({_pitch(m['g'][0], m['g'][1:])})" if m["g"] else ""
            b = int(math.floor(pos + 1e-9))
            if m["p"] == "0" and d >= 1:
                for j in range(int(d)):
                    groups[b + j] = groups.get(b + j, "") + "0"
            else:
                sym = g + _pitch(m["p"], m["o"], under) + orn
                if d == 1.5:
                    sym += "·"
                groups[b] = groups.get(b, "") + sym
                if d >= 2:
                    for j in range(1, int(d + (0.5 if breath else 0))):
                        groups[b + j] = "-"
            jianpu_lines._skip = breath
            pos += d
        bars_out.append(" ".join(groups[i] for i in sorted(groups)))
    lines = []
    for i in range(0, len(bars_out), bars_per_line):
        n0 = start_bar + i
        lines.append(f"{n0:>3}  | " + " | ".join(bars_out[i:i + bars_per_line]) + " |")
    return lines


def build_markdown() -> str:
    X = score.XIAO_TEXT
    parts = [
        ("A 云起 (1–8 小节)", [
            ("古琴泛音", score.QIN_HARMONICS_A, 1),
            ("箫 (第 5 小节轻入)", X[5], 5),
        ]),
        ("B 仙阙 (9–24 小节) —— 主题", [("箫 主旋律", X[9], 9)]),
        ("C 云深 (25–32 小节)", [
            ("古筝 主奏", score.ZHENG_MELODY_C, 25),
            ("箫 副旋律", X[25], 25),
        ]),
        ("B' 鹤归 (33–44 小节)", [
            ("古琴 主奏 (低八度)", score.QIN_MELODY_B2, 33),
            ("箫 骨干音", X[33], 33),
        ]),
        ("O 归云 (45–48 小节)", [
            ("古琴泛音", score.QIN_HARMONICS_O, 45),
            ("箫", X[45], 45),
        ]),
    ]
    out = [
        "# 《云阙》简谱",
        "",
        "原创古风纯音乐 · 1 = D · 4/4 · ♩ = 60 · 48 小节 (3分12秒) · 首尾相接无缝循环",
        "",
        "> 本谱由 `python -m music.export_score` 从 `music/score.py` 自动生成, 与音频完全一致.",
        "> 五线谱: 把同目录的 `yunque.mid` 导入 MuseScore (免费) 即可得到总谱与分谱.",
        "",
        "## 记号说明",
        "",
        "| 记号 | 含义 | 记号 | 含义 |",
        "|---|---|---|---|",
        "| 3̇ / 6̣ | 上加点 = 高八度, 下加点 = 低八度 | 3̲ | 下划线 = 半拍 (八分音符) |",
        "| 5· | 附点 (一拍半) | - | 延长一拍 |",
        "| 0 | 休止 | V | 换气 (句尾留半拍呼吸) |",
        "| ～ | 颤音 (箫: 气震音; 古筝: 按颤; 古琴: 吟猱) | (6̇)5̇ | 倚音 |",
        "| ↗ | 上滑进入 (古琴: 绰; 箫: 由下滑入) | ↘ | 下滑 (注) |",
        "| ⌒ | 古琴走音: 不再弹弦, 左手滑到下一个音 | ° | 古琴泛音 |",
        "| (摇) | 古筝摇指 | (回) | 古筝回滑音 (按弦上滑再回) |",
        "| (滑) | 古筝按滑 (从下方弦按上来) | (花) | 古筝花指 |",
        "",
        "## 曲式与配器",
        "",
        "| 段落 | 小节 | 时间 | 内容 |",
        "|---|---|---|---|",
    ]
    for name, a, b in score.SECTIONS:
        t0 = score.beat_to_sec(bb(a))
        t1 = score.beat_to_sec(bb(b + 1)) if b < score.N_BARS else score.LOOP_SECONDS
        desc = {
            "A": "古琴泛音 + 笙持续音, 第 5 小节箫轻入, 末尾古筝上行刮奏引入主题",
            "B": "箫奏主题 (起承转合四句), 古筝分解和弦伴奏, 古琴低音, 笙铺底",
            "C": "古筝主奏 (按音 / 颤音 / 摇指), 箫吹副旋律, 转羽调色彩",
            "B'": "古琴以走音、吟猱奏主题 (低八度), 箫以骨干音相随, 古筝伴奏",
            "O": "古筝下行刮奏如飞瀑, 古琴泛音收束, 回到开头",
        }[name.split()[0]]
        out.append(f"| {name} | {a}–{b} | {int(t0 // 60)}:{t0 % 60:04.1f}–{int(t1 // 60)}:{t1 % 60:04.1f} | {desc} |")
    out += ["", "伴奏声部 (古筝分解和弦、笙和弦、编钟、碰铃) 由根音进行生成, 见 `music/score.py`; 根音进行:", "",
            "```", "B / B' (每小节):  " + " ".join(_root_name(r) for r in score.ROOTS_THEME),
            "C       (每小节):  " + " ".join(_root_name(r) for r in score.ROOTS_C), "```", ""]
    for title, items in parts:
        out += [f"## {title}", ""]
        for label, text, bar in items:
            out += [f"**{label}**", "", "```"] + jianpu_lines(text, bar) + ["```", ""]
    return "\n".join(out)


def _root_name(m: int) -> str:
    deg = {2: "1", 4: "2", 6: "3", 9: "5", 11: "6"}[m % 12]
    return deg + ("̣" if m < 62 else "") + ("̣" if m < 50 else "")


def main():
    SCORE_DIR.mkdir(exist_ok=True)
    md = SCORE_DIR / "yunque_jianpu.md"
    md.write_text(build_markdown(), encoding="utf-8")
    mid = SCORE_DIR / "yunque.mid"
    write_midi(mid)
    print(md, "\n" + str(mid), mid.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
