"""原创古风曲《云阙》—— 乐谱与编配 (score & arrangement).

1 = D (D 宫调式, 五声音阶 D E F# A B), 4/4, ♩ = 60, 共 48 小节 = 192 秒, 首尾无缝衔接可循环.

段落 (form)
  A  云起   1-8   古琴泛音 + 笙 持续音, 第 5 小节箫轻轻进入, 末尾古筝刮奏引入主题
  B  仙阙   9-24  箫奏主题 (起承转合四句), 古筝分解和弦伴奏, 古琴低音, 笙铺底
  C  云深   25-32 古筝主奏 (按音 / 颤音 / 摇指), 箫吹副旋律, 转向羽调色彩
  B' 鹤归   33-44 古琴奏主题 (低八度, 走音吟猱), 箫以骨干音支声相随, 古筝伴奏
  O  归云   45-48 古筝下行刮奏如飞瀑, 古琴泛音收束, 回到开头

主题 (箫, 简谱):
  | 3' - 2' 3' | 5' - 3' 2' | 1' 2' 6 5 | 6 - - - |
  | 6 1' 2'. 3'| 2' - 1' 6  | 5. 6 1' 6 | 5 - - - |
  | 5'. 6' 5' 3' | 2' 3' 5' - | 3'. 2' 1' 2'3' | 2' - - - |
  | 3' - 2' 3' | 5' 3' 2' 1' | 6. 1' 2' 3'2' | 1' - - - |
"""
from __future__ import annotations

import numpy as np

from .jianpu import Note, parse, penta_step

BPM = 60
BEATS_PER_BAR = 4
N_BARS = 48
TOTAL_BEATS = N_BARS * BEATS_PER_BAR
SEC_PER_BEAT = 60.0 / BPM
LOOP_SECONDS = TOTAL_BEATS * SEC_PER_BEAT

SECTIONS = [("A 云起", 1, 8), ("B 仙阙", 9, 24), ("C 云深", 25, 32), ("B' 鹤归", 33, 44), ("O 归云", 45, 48)]


def bb(bar: int, beat: float = 1.0) -> float:
    """(小节, 拍) -> 从 0 开始的绝对拍位置."""
    return (bar - 1) * BEATS_PER_BAR + (beat - 1)


# ---------------------------------------------------------------------------
# 速度弹性 (rubato): 每个乐句末尾稍稍拉宽, 之后在下一句里慢慢追回, 整体仍严格循环.
# ---------------------------------------------------------------------------
_PHRASE_ENDS = {4: 0.07, 8: 0.16, 12: 0.07, 16: 0.10, 20: 0.08, 24: 0.16,
                28: 0.08, 32: 0.14, 36: 0.07, 40: 0.09, 44: 0.18, 48: 0.14}


def _bump(x: np.ndarray, amp: float) -> np.ndarray:
    """x = 相对乐句末小节强拍的拍数. 从 -5 拍开始渐慢累计延迟, +2 拍达到最大, 之后 10 拍内追回."""
    up = np.clip((x + 5.0) / 7.0, 0, 1)
    down = np.clip((x - 2.0) / 10.0, 0, 1)
    s_up = 0.5 - 0.5 * np.cos(np.pi * up)
    s_dn = 0.5 - 0.5 * np.cos(np.pi * down)
    return amp * np.where(x < 2.0, s_up, 1.0 - s_dn) * ((x > -5.0) & (x < 12.0))


def beat_to_sec(beat):
    b = np.asarray(beat, dtype=float)
    w = np.zeros_like(b)
    for bar, amp in _PHRASE_ENDS.items():
        c = bb(bar)
        for wrap in (-TOTAL_BEATS, 0.0, TOTAL_BEATS):
            w = w + _bump(b - c + wrap, amp)
    return b * SEC_PER_BEAT + w


# ---------------------------------------------------------------------------
# 力度曲线 (dynamics): (小节位置, 力度) 折线
# ---------------------------------------------------------------------------
def _curve(points):
    xs = np.array([p[0] for p in points], float)
    ys = np.array([p[1] for p in points], float)
    return lambda beat: float(np.interp(beat / BEATS_PER_BAR + 1.0, xs, ys))


XIAO_DYN = _curve([(1, .35), (5, .36), (8.5, .46), (9, .56), (12, .6), (16, .55), (17, .66), (20, .62),
                   (21, .62), (24, .56), (25, .42), (32, .44), (33, .5), (36, .52), (37, .6), (40, .58),
                   (44, .52), (45, .36), (49, .35)])
ZHENG_DYN = _curve([(1, .4), (9, .38), (16, .42), (17, .47), (24, .45), (25, .62), (28, .66), (29, .62),
                    (32, .58), (33, .42), (37, .48), (40, .46), (44, .42), (45, .5), (49, .4)])
QIN_DYN = _curve([(1, .5), (9, .52), (24, .52), (25, .55), (33, .62), (37, .66), (44, .6), (45, .5), (49, .5)])


# ---------------------------------------------------------------------------
# 箫 (xiao) —— 主旋律 / 副旋律 / 骨干音
# ---------------------------------------------------------------------------
XIAO_TEXT = {
    5: "5~:4 | 6:2 1':2 | 2'~:4 | 1':2 2':1.5 0:0.5",
    9: ("3'^:2 2':1 3':1 | (6')5':2 3':1 2':1 | 1':1 2':1 6:1 5:1 | 6~:3.5 0:0.5 | "
        "6:1 1':1 2':1.5 3':0.5 | 2':2 1':1 6:1 | 5:1.5 6:0.5 1':1 6:1 | 5~:3.5 0:0.5 | "
        "(6')5':1.5 6':0.5 5':1 3':1 | 2':1 3':1 5'~:2 | 3':1.5 2':0.5 1':1 2':0.5 3':0.5 | 2'~:3.5 0:0.5 | "
        "3':2 2':1 3':1 | (6')5':1 3':1 2':1 1':1 | 6:1.5 1':0.5 2':1 3':0.5 2':0.5 | 1'~:4"),
    25: "0:2 3':2 | 2'~:4 | 1':2 6:2 | 6~:3.5 0:0.5 | 5:2 6:2 | 3':3 2':1 | 1'~:4 | 6:2 5:1.5 0:0.5",
    33: ("3'~:4 | 5':2 2':2 | 1':2 6:2 | 6~:3.5 0:0.5 | (6')5':2 3':2 | 2':2 5'~:2 | 3':2 1':2 | 2'~:3.5 0:0.5 | "
         "3':4 | 5':2 1':2 | 6:2 3':2 | 1'~:4"),
    45: "5~:3.5 0:0.5",
}
XIAO_SECTION_GAIN = {(25, 32): 0.82, (33, 44): 0.85}  # 副旋律 / 骨干音稍弱


def xiao_notes() -> list[Note]:
    notes = []
    for bar, text in XIAO_TEXT.items():
        notes += parse(text, bar)
    for n in notes:
        bar = int(n.beat // BEATS_PER_BAR) + 1
        g = 1.0
        for (a, b), gg in XIAO_SECTION_GAIN.items():
            if a <= bar <= b:
                g = gg
        n.vel = XIAO_DYN(n.beat) * g * (1.0 + 0.004 * (n.midi - 74))  # 高音略亮
    return notes


# ---------------------------------------------------------------------------
# 古筝 (guzheng)
# ---------------------------------------------------------------------------
# 伴奏型: (拍内偏移, [五声音级], 力度系数)
PA = [(0, [0], 1.25), (.5, [3], .9), (1, [5], 1.0), (1.5, [6], .9), (2, [7], 1.05), (2.5, [6], .9), (3, [5], .95), (3.5, [3], .85)]
PB = [(0, [0], 1.25), (.5, [3], .9), (1, [5], 1.0), (1.5, [3], .85), (2, [6], 1.0), (2.5, [3], .85), (3, [5], .95), (3.5, [3], .85)]
PC = [(0, [0], 1.25), (.5, [3], .9), (1, [5], 1.0), (1.5, [7], .95), (2, [8], 1.05), (2.5, [7], .9), (3, [5], .95), (3.5, [3], .85)]
PL = [(0, [0, 3, 5, 7], 1.1), (2, [8], .75), (3, [6], .7), (3.5, [5], .65)]
PBL = [(0, [0], 1.2), (.5, [3], .85), (1, [5], .9), (1.5, [3], .8), (2, [0], 1.0), (2.5, [3], .8), (3, [5], .9), (3.5, [3], .8)]
P_LH = [(0, [0], 1.2), (1, [3], .9), (2, [5], .95), (3, [3], .85)]

# 每小节根音 (D3=50, E3=52, A2=45, B2=47)
ROOTS_THEME = [50, 47, 52, 47, 50, 52, 45, 45, 47, 50, 52, 45, 50, 47, 45, 50]
ROOTS_C = [47, 52, 50, 47, 52, 45, 47, 45]
ROOTS_B2 = ROOTS_THEME[0:4] + ROOTS_THEME[8:12] + ROOTS_THEME[12:16]

ZHENG_MELODY_C = ("6~:2 5:0.5 3:0.5 5:1 | 6:1 1':1 6:1.5 5:0.5 | 3r:2 2:1 3:1 | 6,y~:4 | "
                  "3:1.5 5:0.5 6:1 1'b:1 | 2'~:2 3':1 2':1 | 1':1 6:1 5:1 3:1 | 5:1 3:1 2~:2")


def _arp(bar, root, pattern, vel, ev, accent=1.0):
    for off, steps, vm in pattern:
        for ri, st in enumerate(steps):
            ev.append(dict(kind="pluck", beat=bb(bar) + off, midi=penta_step(root, st),
                           vel=vel * vm * (accent if off == 0 else 1.0), roll=ri))


def guzheng_events() -> list[dict]:
    ev: list[dict] = []
    # A 末: 上行刮奏引入主题
    ev.append(dict(kind="gliss", beat=bb(8, 4) + 0.05, dur=0.85, lo=62, hi=86, up=True, vel=(0.22, 0.5)))

    # B 主题伴奏
    pats = [PA, PA, PA, PL, PB, PB, PB, PL, PA, PA, PA, PL, PC, PC, PC, PL]
    for i, (root, pat) in enumerate(zip(ROOTS_THEME, pats)):
        bar = 9 + i
        _arp(bar, root, pat, ZHENG_DYN(bb(bar)), ev)
    for bar, target in ((9, 74), (17, 81), (21, 78)):  # 花指点缀
        ev.append(dict(kind="pluck", beat=bb(bar), midi=target, vel=0.42, orn="f"))

    # C 古筝主奏 + 左手
    for n in parse(ZHENG_MELODY_C, 25):
        ev.append(dict(kind="pluck", beat=n.beat, midi=n.midi, vel=ZHENG_DYN(n.beat) * (1.08 if n.beat % 4 == 0 else 1.0),
                       orn=n.orn, dur=n.dur))
    for i, root in enumerate(ROOTS_C):
        bar = 25 + i
        if bar == 28:  # 摇指小节: 左手只弹一个低音双音
            ev.append(dict(kind="pluck", beat=bb(bar), midi=root, vel=0.4, roll=0))
            ev.append(dict(kind="pluck", beat=bb(bar), midi=penta_step(root, 3), vel=0.32, roll=1))
            continue
        _arp(bar, root, P_LH, 0.36, ev, accent=1.1)

    # B' 伴奏 (低区, 给古琴旋律让出空间), 转句加高音点缀
    pats = [PBL, PBL, PBL, PL, PBL, PBL, PBL, PL, PBL, PBL, PBL, PL]
    for i, (root, pat) in enumerate(zip(ROOTS_B2, pats)):
        bar = 33 + i
        _arp(bar, root, pat, ZHENG_DYN(bb(bar)) * 0.92, ev)
    for bar, hi in ((37, (86, 83)), (38, (88, 86)), (39, (90, 88))):
        ev.append(dict(kind="pluck", beat=bb(bar, 2), midi=hi[0], vel=0.3))
        ev.append(dict(kind="pluck", beat=bb(bar, 4), midi=hi[1], vel=0.27))
    ev.append(dict(kind="gliss", beat=bb(36, 4) + 0.15, dur=0.7, lo=57, hi=81, up=True, vel=(0.2, 0.42)))

    # O: 下行刮奏 (如飞瀑), 之后一个轻轻的 D 和弦
    ev.append(dict(kind="gliss", beat=bb(45, 1), dur=1.5, lo=62, hi=86, up=False, vel=(0.5, 0.26)))
    for ri, m in enumerate((50, 57, 62, 66)):
        ev.append(dict(kind="pluck", beat=bb(46, 1), midi=m, vel=0.3, roll=ri))
    return ev


# ---------------------------------------------------------------------------
# 古琴 (guqin)
# ---------------------------------------------------------------------------
QIN_HARMONICS_A = ("1'h:1 2'h:1 3'h:2 | 5h:2 6h:2 | 2'h:1 1'h:1 6h:1 5h:1 | 6h:4 | "
                   "1'h:1 2'h:1 3'h:1 5'h:1 | 6'h:2 5'h:2 | 3'h:1 2'h:1 1'h:1 2'h:1 | 2'h:2 0:2")
QIN_MELODY_B2 = ("3^:2 2:1 3:1 | 5:2 3-:1 2:1 | 1:1 2-:1 6,:1 5,:1 | 6,~:4 | "
                 "5:1.5 6:0.5 5:1 3:1 | 2:1 3:1 5~:2 | 3:1.5 2:0.5 1:1 2:0.5 3:0.5 | 2~:4 | "
                 "3:2 2:1 3:1 | 5:1 3-:1 2:1 1:1 | 6,:1.5 1:0.5 2:1 3:0.5 2:0.5 | 1~:4")
QIN_HARMONICS_O = "0:2 1'h:2 | 6h:1 5h:1 3h:2 | 2h:2 1h:2 | 5,h:4"


def guqin_events() -> list[dict]:
    ev: list[dict] = []
    for n in parse(QIN_HARMONICS_A, 1):
        ev.append(dict(kind="harmonic", beat=n.beat, midi=n.midi, vel=0.5 + 0.04 * np.sin(n.beat)))
    ev.append(dict(kind="pluck", beat=bb(1), midi=38, vel=0.42, orn="~", dur=8))   # 散音 D2
    ev.append(dict(kind="pluck", beat=bb(5), midi=33, vel=0.4, orn="~", dur=8))    # 散音 A1

    # B: 低音, 每两小节一次, 带吟
    for bar, m in zip(range(9, 25, 2), (38, 40, 38, 33, 35, 40, 38, 33)):
        ev.append(dict(kind="pluck", beat=bb(bar), midi=m, vel=0.5, orn="~", dur=8))

    # C: 低音 + 泛音点缀
    for bar, m, orn in ((25, 35, "~"), (27, 38, "^"), (29, 40, "~"), (31, 35, "~")):
        ev.append(dict(kind="pluck", beat=bb(bar), midi=m, vel=0.52, orn=orn, dur=8))
    ev.append(dict(kind="harmonic", beat=bb(28, 3), midi=83, vel=0.48))
    ev.append(dict(kind="harmonic", beat=bb(32, 3), midi=81, vel=0.46))

    # B': 古琴主奏主题 (低八度). 带 '-' 的音与下一个音连成走音.
    mel = parse(QIN_MELODY_B2, 33)
    i = 0
    while i < len(mel):
        group = [mel[i]]
        while group[-1].has("-") and i + 1 < len(mel):
            i += 1
            group.append(mel[i])
        first = group[0]
        ev.append(dict(kind="pluck", beat=first.beat, midi=first.midi, vel=QIN_DYN(first.beat) * (1.06 if first.beat % 4 == 0 else 1.0),
                       orn=first.orn.replace("-", ""), dur=sum(g.dur for g in group),
                       slides=[(g.beat - first.beat, g.midi) for g in group[1:]],
                       last_orn=group[-1].orn))
        i += 1

    # O: 泛音收束
    for n in parse(QIN_HARMONICS_O, 45):
        ev.append(dict(kind="harmonic", beat=n.beat, midi=n.midi, vel=0.46))
    ev.append(dict(kind="pluck", beat=bb(47), midi=38, vel=0.36, orn="~", dur=8))
    return ev


# ---------------------------------------------------------------------------
# 笙 (sheng) —— 柔和的和声铺底
# ---------------------------------------------------------------------------
SHENG_VOICING = {50: [50, 57, 64], 47: [47, 54, 62], 52: [52, 59, 66], 45: [45, 52, 59]}


def sheng_events() -> list[dict]:
    ev = [dict(beat0=bb(1), beat1=bb(5), notes=[50, 57], vel=0.42),
          dict(beat0=bb(5), beat1=bb(9), notes=[50, 57, 64], vel=0.46)]
    roots = {}
    for i, r in enumerate(ROOTS_THEME):
        roots[9 + i] = r
    for i, r in enumerate(ROOTS_C):
        roots[25 + i] = r
    for i, r in enumerate(ROOTS_B2):
        roots[33 + i] = r
    bar = 13
    while bar <= 44:
        r = roots[bar]
        end = bar + 1
        while end <= 44 and roots.get(end) == r:  # 同根音合并
            end += 1
        vel = 0.5 if 25 <= bar <= 32 else 0.46
        ev.append(dict(beat0=bb(bar), beat1=bb(end), notes=SHENG_VOICING[r], vel=vel))
        bar = end
    ev.append(dict(beat0=bb(45), beat1=bb(47), notes=[50, 57, 64], vel=0.42))
    ev.append(dict(beat0=bb(47), beat1=bb(49), notes=[50, 57], vel=0.38))
    return ev


# ---------------------------------------------------------------------------
# 编钟 / 碰铃
# ---------------------------------------------------------------------------
def bell_events() -> list[dict]:
    ev = []
    for bar, m, v in ((1, 50, .5), (5, 45, .42), (9, 50, .5), (17, 47, .48), (21, 50, .46), (25, 47, .5),
                      (29, 52, .42), (33, 50, .52), (37, 45, .46), (41, 50, .48), (45, 50, .52)):
        ev.append(dict(kind="zhong", beat=bb(bar), midi=m, vel=v))
    for bar in (3, 7, 13, 19, 27, 31, 35, 39, 43, 47):
        ev.append(dict(kind="ling", beat=bb(bar), midi=0, vel=0.4))
    return ev
