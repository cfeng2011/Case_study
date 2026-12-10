"""极简简谱解析器 (minimal jianpu / numbered-notation parser).

记法 (notation), 每个音符是一个 token, 用空格分隔, 小节用 | 分隔:

    [ (倚音) ] 音高 [八度] [装饰] : 时值(拍)

    音高   1-7, 0 = 休止
    八度   '  高八度 (可叠加 '' )      ,  低八度 (可叠加 ,, )
    装饰   ~  颤音/吟猱/气震音          ^  上滑音进入 (绰)
           v  下滑音 / 下滑进入 (注)     y  摇指 (古筝轮奏)
           h  泛音 (古琴)                r  回滑 (古筝按音上滑再回)
           b  按滑上行 (古筝从低一弦按上来)  f  花指 (古筝上行装饰)
           -  连到下一个音 (古琴走音, 不再弹弦)
           >  重音
    倚音   (6')5':2  表示 5' 前加一个 6' 的倚音

例:  "3':2 2':1 3':1 | (6')5':2 3':1 2':1"
1 = D (D 宫调), 1 对应 D4 (MIDI 62).
"""
from __future__ import annotations

import re
from dataclasses import dataclass

TONIC_MIDI = 62  # 1 = D4
DEGREE = {"1": 0, "2": 2, "3": 4, "4": 5, "5": 7, "6": 9, "7": 11}

_TOKEN = re.compile(
    r"^(?:\((?P<g>[1-7][',]*)\))?"
    r"(?P<p>[0-7])(?P<o>[',]*)"
    r"(?P<orn>[~^vyhrbf>\-]*)"
    r":(?P<d>\d+(?:\.\d+)?)$"
)


@dataclass
class Note:
    beat: float            # 起始拍 (从全曲开头算, 0 起)
    dur: float             # 时值 (拍)
    midi: float            # 音高
    orn: str = ""          # 装饰记号
    grace: float | None = None  # 倚音音高
    vel: float = 0.6       # 力度 0..1

    def has(self, flag: str) -> bool:
        return flag in self.orn


def to_midi(deg: str, octave_marks: str = "") -> int:
    shift = 12 * octave_marks.count("'") - 12 * octave_marks.count(",")
    return TONIC_MIDI + DEGREE[deg] + shift


def parse(text: str, start_bar: int, beats_per_bar: int = 4) -> list[Note]:
    """Parse jianpu text starting at bar `start_bar` (1-based). Validates bar lengths."""
    notes: list[Note] = []
    bars = [b.strip() for b in text.split("|") if b.strip()]
    beat = (start_bar - 1) * beats_per_bar
    for bi, bar in enumerate(bars):
        total = 0.0
        for tok in bar.split():
            m = _TOKEN.match(tok)
            if not m:
                raise ValueError(f"无法解析的音符 {tok!r} (第 {start_bar + bi} 小节)")
            d = float(m["d"])
            if m["p"] != "0":
                grace = None
                if m["g"]:
                    grace = to_midi(m["g"][0], m["g"][1:])
                notes.append(Note(beat, d, to_midi(m["p"], m["o"]), m["orn"], grace))
            beat += d
            total += d
        if abs(total - beats_per_bar) > 1e-6:
            raise ValueError(f"第 {start_bar + bi} 小节共 {total} 拍, 应为 {beats_per_bar} 拍: {bar!r}")
    return notes


# ---- 五声音阶工具 (pentatonic helpers, D 宫: D E F# A B) ----
PENTA_PCS = (2, 4, 6, 9, 11)
PENTA = [m for m in range(24, 110) if m % 12 in PENTA_PCS]


def penta_step(midi: int, steps: int) -> int:
    """从五声音阶中的 midi 音向上/下走 steps 个音级."""
    i = PENTA.index(int(midi))
    return PENTA[i + steps]


def penta_below(midi: int) -> int:
    """五声音阶中紧挨着的下一个音."""
    m = int(round(midi))
    if m in PENTA:
        return PENTA[PENTA.index(m) - 1]
    return max(p for p in PENTA if p < m)


def penta_above(midi: int) -> int:
    m = int(round(midi))
    if m in PENTA:
        return PENTA[PENTA.index(m) + 1]
    return min(p for p in PENTA if p > m)


# ---- 任意调的五声音阶 (多首曲子用; 上面的 D 宫函数保留给《云阙》) ----
class Scale:
    """以 tonic_midi 为 "1" 的五声音阶 (1 2 3 5 6). 例: Scale(67) 为 1 = G4."""

    def __init__(self, tonic_midi: int):
        self.tonic = int(tonic_midi)
        pcs = {(self.tonic + d) % 12 for d in (0, 2, 4, 7, 9)}
        self.notes = [m for m in range(21, 112) if m % 12 in pcs]

    def to_midi(self, deg: str, octave_marks: str = "") -> int:
        shift = 12 * octave_marks.count("'") - 12 * octave_marks.count(",")
        return self.tonic + DEGREE[deg] + shift

    def parse(self, text: str, start_bar: int, beats_per_bar: int = 4, shift: int = 0) -> list[Note]:
        """同模块级 parse(), 但按本调换算音高; shift 为整体移调 (半音, 如 -12 = 低八度)."""
        notes: list[Note] = []
        bars = [b.strip() for b in text.split("|") if b.strip()]
        beat = (start_bar - 1) * beats_per_bar
        for bi, bar in enumerate(bars):
            total = 0.0
            for tok in bar.split():
                m = _TOKEN.match(tok)
                if not m:
                    raise ValueError(f"无法解析的音符 {tok!r} (第 {start_bar + bi} 小节)")
                d = float(m["d"])
                if m["p"] != "0":
                    grace = self.to_midi(m["g"][0], m["g"][1:]) + shift if m["g"] else None
                    notes.append(Note(beat, d, self.to_midi(m["p"], m["o"]) + shift, m["orn"], grace))
                beat += d
                total += d
            if abs(total - beats_per_bar) > 1e-6:
                raise ValueError(f"第 {start_bar + bi} 小节共 {total} 拍, 应为 {beats_per_bar} 拍: {bar!r}")
        return notes

    def step(self, midi: int, steps: int) -> int:
        return self.notes[self.notes.index(int(midi)) + steps]

    def below(self, midi: int) -> int:
        m = int(round(midi))
        if m in self.notes:
            return self.notes[self.notes.index(m) - 1]
        return max(p for p in self.notes if p < m)

    def above(self, midi: int) -> int:
        m = int(round(midi))
        if m in self.notes:
            return self.notes[self.notes.index(m) + 1]
        return min(p for p in self.notes if p > m)
