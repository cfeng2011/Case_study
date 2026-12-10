"""原创古风曲《灯影》—— 纸雕灯《灯影云阙》的配乐.

1 = C, 宫调式, 3/4 (摇篮曲的摇曳感), ♩ = 64, 64 小节 = 180 秒.
古筝与笙为主, 小铃点缀, 像暖黄的灯光透过一层层剪纸. 古琴定弦用慢三弦 (1 = C): C2 D2 E2 G2 A2 C3 D3.

段落
  引  掌灯  1-4    古筝在高音区弹出八音盒般的分解和弦, 编钟一声, 灯亮了
  A   灯下  5-20   摇篮曲主题四句
  B   影戏  21-36  皮影戏开场: 更活泼的八分音符, 转羽调色彩, 碰铃打着拍子
  A'  团圆  37-56  主题再现 (合奏版由笙吹和音领奏), 第 45 小节最亮, 再加一句尾声
  尾  灯熄  57-64  主题动机慢慢收住, 第 61 小节最后一声编钟 (曲末前约 11 秒), 灯光渐暗

主题 (简谱, 1 = C):
  | 3 - 2  | 1. 2 3  | 5 - 3    | 2 - -  |
  | 3 - 5  | 6. 5 3  | 2 3 2    | 1 - -  |
  | 5 - 6  | 1' - 6  | 5 6 5 3  | 2 - -  |
  | 3 - 2  | 1. 6, 5, | 6, 1 2  | 1 - -  |
"""
from __future__ import annotations

from ..jianpu import Scale
from .base import (Score, Timing, arp, curve, ling, qin_bass, qin_harmonics, sheng_line, sheng_roots, xiao_line,
                   zheng_line, zhong)

NAME = "dengying"
TITLE = "灯影"
ARRANGEMENTS = {
    "full": "合奏",
    "solo": "古筝独奏",
    "duet": "笙箫合奏",
    "ambient": "空灵",
    "variation": "变奏",
}

BPB = 3
SCALE = Scale(72)  # 1 = C5
T = Timing(bpm=64, n_bars=64, beats_per_bar=BPB,
           phrase_ends={4: 0.10, 8: 0.06, 12: 0.08, 16: 0.06, 20: 0.12, 24: 0.06, 28: 0.08, 32: 0.06, 36: 0.12,
                        40: 0.06, 44: 0.08, 48: 0.08, 52: 0.12, 56: 0.14, 60: 0.16})
SECTIONS = [("引 掌灯", 1, 4), ("A 灯下", 5, 20), ("B 影戏", 21, 36), ("A' 团圆", 37, 56), ("尾 灯熄", 57, 64)]
QIN_OPEN = {36, 38, 40, 43, 45, 48, 50}  # 慢三弦 1 = C

_C, _D, _E, _G, _A = 36, 38, 40, 43, 45
_THEME_ROOTS = [_C, _C, _A, _G, _C, _A, _G, _C, _G, _A, _C, _G, _C, _A, _D, _C]
ROOTS = ([_C, _C, _A, _G] + _THEME_ROOTS
         + [_A, _D, _C, _A, _C, _G, _D, _A, _A, _C, _G, _C, _A, _C, _D, _G]
         + _THEME_ROOTS + [_C, _G, _A, _C]
         + [_C, _C, _A, _C, _C, _C, _C, _C])
assert len(ROOTS) == T.n_bars

# 3/4 拍的古筝伴奏型 (拍内偏移, [音级], 力度)
P3_ROCK = [(0, [0], 1.2), (.5, [3], .85), (1, [5], .95), (1.5, [7], .9), (2, [5], .9), (2.5, [3], .8)]  # 摇篮
P3_LH = [(0, [0], 1.2), (1, [5], .85), (2, [7], .8)]
P3_HALF = [(0, [0], 1.15), (2, [5, 7], .7)]
P3_BOX = [(0, [0], 1.0), (.5, [2], .75), (1, [3], .85), (1.5, [2], .7), (2, [5], .8), (2.5, [3], .7)]  # 八音盒 (根音 +2 八度)

# ---------------------------------------------------------------------------
# 旋律材料 (3/4)
# ---------------------------------------------------------------------------
_T1 = "3:2 2:1 | 1:1.5 2:0.5 3:1 | 5:2 3:1 | 2~:3"
_T2 = "3:2 5:1 | 6:1.5 5:0.5 3:1 | 2:1 3:1 (3)2:1 | 1~:3"
_T3 = "5:2 6:1 | 1':2 6:1 | 5:1 6:0.5 5:0.5 3:1 | 2~:3"
_T4 = "3:2 2:1 | 1:1.5 6,:0.5 5,:1 | 6,:1 1:1 2:1 | 1~:3"
THEME = " | ".join([_T1, _T2, _T3, _T4])
VAR = ("3:1 5:0.5 3:0.5 2:1 | 1:0.5 2:0.5 1:0.5 2:0.5 3:1 | 5:1 6:0.5 5:0.5 3:1 | 2:1.5 3:0.5 2:1 | "
       "3:1 5:0.5 3:0.5 5:1 | 6:0.5 1':0.5 6:0.5 5:0.5 3:1 | 2:0.5 3:0.5 5:0.5 3:0.5 2:1 | 1:1.5 2:0.5 1:1 | "
       "5:1 6:0.5 5:0.5 6:1 | 1':1 2':0.5 1':0.5 6:1 | 5:0.5 6:0.5 5:0.5 3:0.5 2:0.5 3:0.5 | 2:1.5 1:0.5 2:1 | "
       "3:1 5:0.5 3:0.5 2:1 | 1:0.5 2:0.5 6,:0.5 1:0.5 5,:1 | 6,:0.5 1:0.5 2:0.5 3:0.5 2:1 | 1~:3")
B_MEL = ("6,:0.5 1:0.5 2:1 3:1 | 2:0.5 1:0.5 6,:2 | 6,:0.5 1:0.5 2:0.5 3:0.5 5:1 | 3~:3 | "
         "5:0.5 6:0.5 5:1 3:1 | 2:0.5 3:0.5 2:1 1:1 | 6,:1 1:0.5 2:0.5 3:1 | 6,~:3 | "
         "1':1 6:0.5 5:0.5 6:1 | 5:1 3:1 5:1 | 6:0.5 5:0.5 3:0.5 2:0.5 3:1 | 5~:3 | "
         "3:0.5 5:0.5 6:1 5:1 | 3:1 2:0.5 1:0.5 2:1 | 3:1 2:1 6,:1 | 5,~:3")
TAG = "5:2 3:1 | 2:2 3:1 | 2:1 1:1 6,:1 | 1~:3"            # 53-56
CLOSE = "3:2 2:1 | 1:3 | 6,:1.5 5,:1.5 | 1~:3"             # 57-60
INTRO_CALL = "0:3 | 5,:2 6,:1 | 1:3 | 2~:3"                 # 箫在引子里的一声呼唤
# 箫的副旋律: 主题下方 (后两句) / 主题上方 (再现时) / B 段长音
COUNTER_LO = "0:3 | 0:3 | 0:3 | 0:3 | 0:3 | 0:3 | 0:3 | 0:3 | 3:3 | 3:2 1:1 | 1:3 | 5,:3 | 1:2 5,:1 | 6,:3 | 6,:1.5 5,:1.5 | 3,~:3"
COUNTER_HI = "5:3 | 5:3 | 1':3 | 6:3 | 5:3 | 1':3 | 6:2 5:1 | 5:3 | 1':3 | 2':2 1':1 | 1':3 | 6:3 | 5:3 | 3:3 | 3:2 2:1 | 5~:3"
COUNTER_B = "3:3 | 6,:3 | 1:3 | 6,:3 | 1:3 | 5,:3 | 6,:2 1:1 | 3,:3 | 3:3 | 1:3 | 3:2 2:1 | 2:3 | 1:3 | 5,:3 | 6,:3 | 2~:3"

MEL_DYN = curve([(1, .42), (5, .5), (12, .52), (13, .56), (16, .55), (20, .5), (21, .55), (28, .6), (29, .6),
                 (32, .63), (36, .55), (37, .56), (45, .66), (48, .64), (52, .58), (53, .5), (56, .46), (57, .46),
                 (61, .4), (65, .4)], BPB)
ACC_DYN = curve([(1, .34), (5, .34), (21, .37), (37, .36), (45, .4), (52, .36), (57, .32), (65, .32)], BPB)


def _p(text, bar, shift=0):
    return SCALE.parse(text, bar, beats_per_bar=BPB, shift=shift)


def _acc(bars, pattern, gain=1.0, up=0):
    ev = []
    for b in bars:
        ev += arp(SCALE, T, b, ROOTS[b - 1] + up, pattern, ACC_DYN(T.bb(b)) * gain, accent=1.06)
    return ev


def _box(bars, gain=1.0):
    return _acc(bars, P3_BOX, gain * 1.1, up=24)


def _zl(text, bar, gain=1.0, **kw):
    return zheng_line(_p(text, bar), MEL_DYN, gain, bpb=BPB, **kw)


def _xl(text, bar, gain=1.0):
    return xiao_line(_p(text, bar), MEL_DYN, gain)


def _pad(b0, b1, vel):
    return sheng_roots(SCALE, T, ROOTS, b0, b1, vel)


def _bells(zhong_bars, ling_bars, vel=0.46, ling_vel=0.32):
    return [zhong(T, b, ROOTS[b - 1] + 12, vel) for b in zhong_bars] + [ling(T, b, ling_vel) for b in ling_bars]


def _final_harm(vel=0.46):
    return [dict(kind="harmonic", beat=T.bb(61), midi=72, vel=vel)]


def _chimes(**kw):
    c = dict(calm_s=[(0.0, float(T.beat_to_sec(T.bb(5)))), (float(T.beat_to_sec(T.bb(53))), T.loop_seconds)],
             until_s=T.loop_seconds - 10.0)
    c.update(kw)
    return c


def build(arrangement: str = "full") -> Score:
    S = Score(piece=NAME, title=TITLE, arrangement=arrangement, arrangement_title=ARRANGEMENTS[arrangement],
              scale=SCALE, timing=T, sections=SECTIONS, qin_open=QIN_OPEN)
    INTRO, A, B, A2 = range(1, 5), range(5, 21), range(21, 37), range(37, 53)
    TAGB, CLOSEB = range(53, 57), range(57, 61)

    if arrangement == "full":
        # 古筝唱主题 (A), 箫唱皮影戏 (B), 笙吹和音领奏再现 (A'), 箫在上方相和; 编钟、碰铃点灯
        S.zheng = (_box(INTRO) + _zl(THEME, 5) + _acc(A, P3_ROCK, 0.75) + _acc(B, P3_LH, 0.8)
                   + _acc(A2, P3_ROCK, 0.8) + _zl(TAG, 53, 0.9) + _acc(TAGB, P3_HALF, 0.7)
                   + _zl(CLOSE, 57, 0.85) + _acc(CLOSEB, P3_HALF, 0.62))
        S.xiao = _xl(COUNTER_LO, 5, 0.75) + _xl(B_MEL, 21) + _xl(COUNTER_HI, 37, 0.72)
        S.sheng = (_pad(1, 36, lambda b: 0.26 if b < 21 else 0.3) + sheng_line(SCALE, _p(THEME, 37), MEL_DYN, 0.95)
                   + _pad(53, 60, 0.26))
        S.qin = qin_bass(T, ROOTS, list(range(5, 37, 4)) + [37, 41, 45, 49, 57], 0.4) + _final_harm()
        S.bells = _bells([1, 21, 37, 45, 61], [5, 13, 25, 33, 49])
        S.chimes = _chimes()
        S.mix = {"zheng": -20.5, "xiao": -21.5, "sheng": -22.0, "qin": -25.0, "bells": -27.0}

    elif arrangement == "solo":
        # 古筝独奏: 八音盒引子 → 摇篮曲 → 皮影戏 (摇指) → 加花再现 → 尾声
        S.zheng = (_box(INTRO) + _zl(THEME, 5) + _acc(A, P3_ROCK, 0.8)
                   + _zl(B_MEL, 21, tremolo_from=3) + _acc(B, P3_LH, 0.82)
                   + _zl(VAR, 37) + _acc(A2, P3_ROCK, 0.78)
                   + _zl(TAG, 53, 0.92) + _acc(TAGB, P3_HALF, 0.72) + _zl(CLOSE, 57, 0.88) + _acc(CLOSEB, P3_HALF, 0.64)
                   + [dict(kind="pluck", beat=T.bb(61), midi=m, vel=0.3, roll=ri) for ri, m in enumerate((36, 43, 48, 52, 55))])
        S.chimes = None
        S.mix = {"zheng": -18.0}

    elif arrangement == "duet":
        # 笙箫合奏: 箫唱主题、笙铺和声; 皮影戏由笙吹和音、箫长音相托; 再现时箫加花、笙吹原样 (支声)
        S.xiao = (_xl(INTRO_CALL, 1, 0.85) + _xl(THEME, 5) + _xl(COUNTER_B, 21, 0.8) + _xl(VAR, 37, 0.9)
                  + _xl(TAG, 53, 0.92) + _xl(CLOSE, 57, 0.88))
        S.sheng = (_pad(1, 20, lambda b: 0.3 if b < 5 else 0.34) + sheng_line(SCALE, _p(B_MEL, 21), MEL_DYN, 0.92)
                   + sheng_line(SCALE, _p(THEME, 37), MEL_DYN, 0.8) + _pad(53, 60, 0.3))
        S.bells = _bells([1, 61], [], vel=0.38)
        S.chimes = None
        S.mix = {"xiao": -20.0, "sheng": -21.5}

    elif arrangement == "ambient":
        # 空灵: 笙铺底, 八音盒式的古筝只在段落交接处出现, 古琴泛音取主题长音, 钟铃与风铃
        S.sheng = _pad(1, 60, lambda b: 0.34 if b < 5 or b > 52 else 0.4)
        S.zheng = _box([1, 2, 3, 4, 19, 20, 35, 36, 53, 54, 55, 56], 0.62)
        S.qin = (qin_harmonics(_p(THEME, 5), 0.46, min_dur=2.0) + qin_harmonics(_p(B_MEL, 21), 0.44, min_dur=2.0)
                 + qin_harmonics(_p(THEME, 37), 0.46, min_dur=2.0) + qin_harmonics(_p(CLOSE, 57), 0.42, min_dur=2.0)
                 + _final_harm(0.44))
        S.xiao = _xl(COUNTER_B, 21, 0.55)
        S.bells = _bells([1, 9, 17, 25, 33, 41, 49, 61], [5, 13, 29, 45], vel=0.42, ling_vel=0.28)
        S.chimes = _chimes(calm_s=[(0.0, T.loop_seconds)], gap_calm=(5, 9), vel=(0.2, 0.34))
        S.mix = {"sheng": -24.0, "qin_harm": -22.0, "zheng": -25.0, "bells": -25.0, "chimes": -28.0, "xiao": -24.5}
        S.send = {"qin_harm": 0.65, "xiao": 0.6, "sheng": 0.55, "zheng": 0.45}

    elif arrangement == "variation":
        # 变奏 (灯会): A 古筝加花、箫原样; B 古筝摇指唱皮影戏、碰铃两小节一响; A' 箫加花、古筝原样
        S.zheng = (_box(INTRO) + _zl(VAR, 5) + _acc(A, P3_LH, 0.75)
                   + _zl(B_MEL, 21, tremolo_from=3) + _acc(B, P3_ROCK, 0.75)
                   + _zl(THEME, 37, 0.92) + _acc(A2, P3_ROCK, 0.78)
                   + _zl(TAG, 53, 0.9) + _acc(TAGB, P3_HALF, 0.7) + _zl(CLOSE, 57, 0.85) + _acc(CLOSEB, P3_HALF, 0.62))
        S.xiao = _xl(THEME, 5, 0.8) + _xl(COUNTER_B, 21, 0.75) + _xl(VAR, 37, 0.9)
        S.sheng = _pad(1, 4, 0.28) + _pad(21, 52, 0.28) + _pad(53, 60, 0.26)
        S.qin = qin_bass(T, ROOTS, [5, 9, 13, 17] + list(range(21, 37, 2)) + [37, 41, 45, 49, 57], 0.4) + _final_harm()
        S.bells = _bells([1, 21, 37, 45, 61], [5, 13] + list(range(21, 37, 2)) + [37, 45], ling_vel=0.3)
        S.chimes = _chimes()
        S.mix = {"zheng": -19.5, "xiao": -21.0, "sheng": -28.5, "qin": -24.5, "bells": -27.0}
    else:
        raise SystemExit(f"《{TITLE}》没有编配 {arrangement!r}, 可选: {', '.join(ARRANGEMENTS)}")
    return S


# ---------------------------------------------------------------------------
# 乐谱文档 / MIDI 用的说明 (python -m music.export_suite dengying)
# ---------------------------------------------------------------------------
PINYIN = "Dengying"
KEY = "1 = C · 宫调式 · 3/4 · 古琴慢三弦 C D E G A c d"
KEY_MIDI = "C"
SECTION_DESC = {
    "引": ("Intro Zhangdeng", "古筝在高音区弹出八音盒般的分解和弦, 编钟一声, 灯亮了"),
    "A": ("A Dengxia", "摇篮曲主题四句"),
    "B": ("B Yingxi", "皮影戏开场: 八分音符更活泼, 转羽调色彩, 碰铃打拍子"),
    "A'": ("A' Tuanyuan", "主题再现, 第 45 小节最亮, 再加一句尾声"),
    "尾": ("Coda Dengxi", "主题动机慢慢收住, 第 61 小节最后一声编钟, 灯光渐暗"),
}
ARR_NOTES = {
    "full": "古筝唱主题 (A), 箫唱皮影戏 (B), 笙吹和音领奏再现 (A'), 箫在上方相和; 古琴低音, 编钟、碰铃、风铃",
    "solo": "古筝独奏: 八音盒引子 → 摇篮曲 → 皮影戏 (摇指) → 加花再现 → 尾声",
    "duet": "笙箫合奏: 箫唱主题、笙铺和声; 皮影戏由笙吹和音、箫长音相托; 再现时箫加花、笙吹原样 (支声)",
    "ambient": "空灵: 笙铺底, 八音盒式的古筝只在段落交接处出现, 古琴泛音取主题长音, 钟铃与风铃",
    "variation": "变奏 (灯会): A 段古筝加花、箫原样; B 段古筝摇指唱皮影戏、碰铃两小节一响; A' 段箫加花、古筝原样",
}
SCORE_PARTS = [
    ("引 掌灯 (1–4 小节)", [("箫 呼唤 (笙箫合奏版)", INTRO_CALL, 1)]),
    ("A 灯下 (5–20 小节) —— 主题", [("主题", THEME, 5), ("加花 (变奏版)", VAR, 5), ("箫 下方副旋律 (合奏版)", COUNTER_LO, 5)]),
    ("B 影戏 (21–36 小节)", [("旋律", B_MEL, 21), ("箫 长音", COUNTER_B, 21)]),
    ("A' 团圆 (37–56 小节)", [("主题 (合奏版: 笙吹和音)", THEME, 37), ("箫 上方副旋律 (合奏版)", COUNTER_HI, 37),
                            ("尾句", TAG, 53)]),
    ("尾 灯熄 (57–64 小节)", [("收束", CLOSE, 57)]),
]
