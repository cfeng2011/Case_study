"""多曲目 / 多编配的公共框架.

一首曲子 (piece) 提供: 调 (Scale)、速度与小节数 (Timing)、段落, 以及若干编配 (arrangement).
每个编配产出一个 Score: 各乐器的事件列表 + 混音设置, 交给 music.render 渲染成一条音轨.

新曲目统一采用"自然收尾": 最后一次发声至少在曲末前约 8 秒, 余音在本轨内衰减完.
所以同一首曲子的不同编配可以任意顺序首尾相接 (一小时成片), 单独循环也没有接缝.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from ..jianpu import Note, Scale


# 一小时版: 五个编配按这个顺序轮流 4 遍 (每首 3 分钟, 共 20 首 = 60 分钟)
HOUR_ORDER = ("full", "duet", "solo", "variation", "ambient")
HOUR_ROUNDS = 4


# ---------------------------------------------------------------------------
# 时间: 速度、小节、乐句末的弹性速度 (rubato)
# ---------------------------------------------------------------------------
@dataclass
class Timing:
    bpm: float
    n_bars: int
    beats_per_bar: int = 4
    phrase_ends: dict[int, float] = field(default_factory=dict)  # 乐句末小节 -> 最大拉宽 (秒)
    # 全曲整体推后一点点: 第一拍的起音 (钟的预起音、拨弦的随机提前量) 不会绕到曲末,
    # 这样不同编配首尾相接时, 接口处只有已经衰减完的余音.
    lead_in: float = 0.08

    @property
    def total_beats(self) -> int:
        return self.n_bars * self.beats_per_bar

    @property
    def sec_per_beat(self) -> float:
        return 60.0 / self.bpm

    @property
    def loop_seconds(self) -> float:
        return self.total_beats * self.sec_per_beat

    def bb(self, bar: int, beat: float = 1.0) -> float:
        """(小节, 拍) -> 从 0 开始的绝对拍位置."""
        return (bar - 1) * self.beats_per_bar + (beat - 1)

    @staticmethod
    def _bump(x, amp):
        # 与《云阙》相同: 乐句末前 5 拍开始渐慢, +2 拍最宽, 之后 10 拍内追回 (总时长不变)
        up = np.clip((x + 5.0) / 7.0, 0, 1)
        down = np.clip((x - 2.0) / 10.0, 0, 1)
        s_up = 0.5 - 0.5 * np.cos(np.pi * up)
        s_dn = 0.5 - 0.5 * np.cos(np.pi * down)
        return amp * np.where(x < 2.0, s_up, 1.0 - s_dn) * ((x > -5.0) & (x < 12.0))

    def beat_to_sec(self, beat):
        b = np.asarray(beat, dtype=float)
        w = np.zeros_like(b)
        T = self.total_beats
        for bar, amp in self.phrase_ends.items():
            c = self.bb(bar)
            for wrap in (-T, 0.0, T):
                w = w + self._bump(b - c + wrap, amp)
        return b * self.sec_per_beat + w + self.lead_in


def curve(points, beats_per_bar=4):
    """力度曲线: [(小节位置, 力度), ...] 折线 -> f(beat)."""
    xs = np.array([p[0] for p in points], float)
    ys = np.array([p[1] for p in points], float)
    return lambda beat: float(np.interp(beat / beats_per_bar + 1.0, xs, ys))


# ---------------------------------------------------------------------------
# 一条音轨的乐谱 (渲染器的输入)
# ---------------------------------------------------------------------------
@dataclass
class Score:
    piece: str                    # 曲目 id, 如 "qianli"
    title: str                    # 曲名, 如 "千里"
    arrangement: str              # 编配 id, 如 "full"
    arrangement_title: str        # 编配中文名, 如 "合奏"
    scale: Scale
    timing: Timing
    sections: list[tuple[str, int, int]]
    xiao: list[Note] = field(default_factory=list)
    zheng: list[dict] = field(default_factory=list)
    qin: list[dict] = field(default_factory=list)
    sheng: list[dict] = field(default_factory=list)
    bells: list[dict] = field(default_factory=list)
    qin_open: set[int] | None = None          # 古琴散音 (空弦) 音高; None = 沿用默认 (D 调)
    chimes: dict | None = field(default_factory=dict)  # 风铃: None = 不要; dict 见 render_bells
    mix: dict[str, float] = field(default_factory=dict)    # 分轨目标响度覆盖 (LUFS)
    send: dict[str, float] = field(default_factory=dict)   # 混响发送量覆盖
    reverb_gain: float = 0.9

    def sec(self, beat) -> float:
        return float(self.timing.beat_to_sec(beat))

    @property
    def loop_seconds(self) -> float:
        return self.timing.loop_seconds


# ---------------------------------------------------------------------------
# 编配工具: 旋律 -> 各乐器事件
# ---------------------------------------------------------------------------
def on_beat(beat: float, bpb: int = 4) -> bool:
    return abs(beat % bpb) < 1e-6


def xiao_line(notes: list[Note], dyn, gain: float = 1.0) -> list[Note]:
    out = []
    for n in notes:
        n = Note(n.beat, n.dur, n.midi, n.orn, n.grace, dyn(n.beat) * gain * (1.0 + 0.004 * (n.midi - 74)))
        out.append(n)
    return out


def zheng_line(notes: list[Note], dyn, gain: float = 1.0, tremolo_from: float | None = None,
               accent: float = 1.07, bpb: int = 4) -> list[dict]:
    """古筝旋律. '^' 记作按滑 (b); 倚音记成提前的轻拨; tremolo_from: 时值 >= 该值的长音用摇指."""
    ev = []
    for n in notes:
        orn = n.orn.replace("^", "b").replace("-", "")
        if tremolo_from is not None and n.dur >= tremolo_from and "y" not in orn:
            orn += "y"
        v = dyn(n.beat) * gain * (accent if on_beat(n.beat, bpb) else 1.0)
        if n.grace is not None:
            ev.append(dict(kind="pluck", beat=n.beat - 0.11, midi=int(n.grace), vel=v * 0.55, orn=""))
        ev.append(dict(kind="pluck", beat=n.beat, midi=int(n.midi), vel=v, orn=orn, dur=n.dur))
    return ev


def qin_line(notes: list[Note], dyn, gain: float = 1.0, bpb: int = 4) -> list[dict]:
    """古琴旋律. 带 '-' 的音与下一个音连成走音 (只弹一次弦, 左手滑过去)."""
    ev, i = [], 0
    while i < len(notes):
        group = [notes[i]]
        while group[-1].has("-") and i + 1 < len(notes):
            i += 1
            group.append(notes[i])
        first = group[0]
        ev.append(dict(kind="pluck", beat=first.beat, midi=int(first.midi),
                       vel=dyn(first.beat) * gain * (1.06 if on_beat(first.beat, bpb) else 1.0),
                       orn=first.orn.replace("-", ""), dur=sum(g.dur for g in group),
                       slides=[(g.beat - first.beat, int(g.midi)) for g in group[1:]],
                       last_orn=group[-1].orn))
        i += 1
    return ev


def qin_harmonics(notes: list[Note], vel: float, min_dur: float = 0.0, shift: int = 0) -> list[dict]:
    return [dict(kind="harmonic", beat=n.beat, midi=int(n.midi) + shift, vel=vel * (1.0 + 0.04 * np.sin(n.beat)))
            for n in notes if n.dur >= min_dur]


def qin_bass(T: Timing, roots: list[int], bars, vel: float, orn: str = "~", dur: float = 8.0) -> list[dict]:
    return [dict(kind="pluck", beat=T.bb(b), midi=int(roots[b - 1]), vel=vel, orn=orn, dur=dur) for b in bars]


def arp(S_scale: Scale, T: Timing, bar: int, root: int, pattern, vel: float, accent: float = 1.0) -> list[dict]:
    """分解和弦: pattern = [(拍内偏移, [音级...], 力度系数), ...], 音级按本调五声音阶从根音数."""
    ev = []
    for off, steps, vm in pattern:
        for ri, st in enumerate(steps):
            ev.append(dict(kind="pluck", beat=T.bb(bar) + off, midi=S_scale.step(root, st),
                           vel=vel * vm * (accent if off == 0 else 1.0), roll=ri))
    return ev


def sheng_voicing(scale: Scale, root: int) -> list[int]:
    r = root + 12
    return [r, scale.step(r, 3), scale.step(r, 6)]


def sheng_roots(scale: Scale, T: Timing, roots: list[int], bar_from: int, bar_to: int, vel) -> list[dict]:
    """笙: 按根音铺和声, 相同根音的相邻小节合并成一个长和弦. vel 可为数或 f(bar)."""
    ev, bar = [], bar_from
    while bar <= bar_to:
        r = roots[bar - 1]
        end = bar + 1
        while end <= bar_to and roots[end - 1] == r:
            end += 1
        v = vel(bar) if callable(vel) else vel
        ev.append(dict(beat0=T.bb(bar), beat1=T.bb(end), notes=sheng_voicing(scale, r), vel=v))
        bar = end
    return ev


def sheng_line(scale: Scale, notes: list[Note], dyn, gain: float = 1.0, attack: float = 0.07,
               release: float = 0.22) -> list[dict]:
    """笙奏旋律: 每个音配一个下方四度 (不在调内则用五度) 的和音, 这是笙最常见的吹法. 起音快, 音与音轻轻衔接."""
    pcs = {m % 12 for m in scale.notes}
    ev = []
    for n in notes:
        m = int(n.midi)
        below = next((m - d for d in (5, 7, 12) if (m - d) % 12 in pcs), m - 12)
        ev.append(dict(beat0=n.beat, beat1=n.beat + n.dur, notes=[m, below], vel=dyn(n.beat) * gain,
                       attack=attack, release=release, hold=0.02))
    return ev


def zhong(T: Timing, bar: int, midi: int, vel: float, beat: float = 1.0) -> dict:
    return dict(kind="zhong", beat=T.bb(bar, beat), midi=int(midi), vel=vel)


def ling(T: Timing, bar: int, vel: float = 0.4, beat: float = 1.0) -> dict:
    return dict(kind="ling", beat=T.bb(bar, beat), midi=0, vel=vel)


def gliss(T: Timing, bar: int, beat: float, lo: int, hi: int, up: bool, dur_s: float, v0: float, v1: float) -> dict:
    return dict(kind="gliss", beat=T.bb(bar, beat), dur=dur_s, lo=lo, hi=hi, up=up, vel=(v0, v1))


# 古筝分解和弦型 (与《云阙》同一套, 按根音在本调五声音阶上取音)
PA = [(0, [0], 1.25), (.5, [3], .9), (1, [5], 1.0), (1.5, [6], .9), (2, [7], 1.05), (2.5, [6], .9), (3, [5], .95), (3.5, [3], .85)]
PB = [(0, [0], 1.25), (.5, [3], .9), (1, [5], 1.0), (1.5, [3], .85), (2, [6], 1.0), (2.5, [3], .85), (3, [5], .95), (3.5, [3], .85)]
PC = [(0, [0], 1.25), (.5, [3], .9), (1, [5], 1.0), (1.5, [7], .95), (2, [8], 1.05), (2.5, [7], .9), (3, [5], .95), (3.5, [3], .85)]
PL = [(0, [0, 3, 5, 7], 1.1), (2, [8], .75), (3, [6], .7), (3.5, [5], .65)]
P_LH = [(0, [0], 1.2), (1, [3], .9), (2, [5], .95), (3, [3], .85)]
P_HALF = [(0, [0], 1.2), (2, [3, 5], .85)]
P_SYNC = [(0, [0], 1.25), (.75, [3], .8), (1.5, [5], .95), (2, [6], .9), (2.75, [5], .8), (3.5, [3], .85)]
