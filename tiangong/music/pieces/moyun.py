"""原创古风曲《墨韵》—— 水墨晕染《墨韵云阙》的配乐.

1 = F, 羽调式 (以 6 = D 为主音), 4/4, ♩ = 56, 42 小节 = 180 秒. 古琴主奏, 箫相和, 留白多, 像墨在宣纸上慢慢化开.
古琴定弦 (正调, 1 = F): C2 D2 F2 G2 A2 C3 D3.

段落
  引  落墨  1-6    古琴散音一声, 泛音引子
  A   晕染  7-18   主题三句 (起 承 合), 古琴按音, 走音与吟猱
  B   留白  19-30  另一位歌者接过旋律, 句尾留出空白, 由对方轻轻回应
  A'  墨韵  31-38  主题再现, 两件乐器同奏一条旋律、各自加花 (支声), 第 35 小节最浓
  尾  收笔  39-42  泛音收束, 最后一声在曲末前约 11 秒, 余音在曲内散尽

主题 (简谱, 1 = F, 古琴低八度演奏):
  | 6,. 1 2 -   | 3 - . 5 3  | 2 3 2 1 6,  | 6, - - -  |
  | 3. 5 6 -    | 5. 6 5 3   | 2 3 5 3     | 2 - - -   |
  | 6,. 1 2 3   | 5 3 2. 3   | 1 2 1 6, -  | 6, - - -  |
"""
from __future__ import annotations

from ..jianpu import Scale
from .base import (P_HALF, P_LH, P_SYNC, PA, Score, Timing, arp, curve, gliss, ling, qin_bass, qin_harmonics, qin_line,
                   sheng_roots, xiao_line, zheng_line, zhong)

NAME = "moyun"
TITLE = "墨韵"
ARRANGEMENTS = {
    "full": "合奏",
    "solo": "古琴独奏",
    "duet": "琴箫合奏",
    "ambient": "空灵",
    "variation": "变奏",
}

SCALE = Scale(65)  # 1 = F4
T = Timing(bpm=56, n_bars=42, phrase_ends={6: 0.12, 10: 0.10, 14: 0.08, 18: 0.14, 22: 0.10, 26: 0.10, 30: 0.14,
                                             34: 0.10, 38: 0.18})
SECTIONS = [("引 落墨", 1, 6), ("A 晕染", 7, 18), ("B 留白", 19, 30), ("A' 墨韵", 31, 38), ("尾 收笔", 39, 42)]
QIN_OPEN = {36, 38, 41, 43, 45, 48, 50}  # 正调 1 = F: C2 D2 F2 G2 A2 C3 D3

_C, _D, _F, _G, _A = 36, 38, 41, 43, 45
ROOTS = ([_D, _D, _C, _A, _G, _D]
         + [_D, _A, _G, _D, _D, _C, _G, _G, _D, _A, _F, _D]
         + [_A, _F, _G, _A, _C, _F, _D, _C, _D, _G, _F, _G]
         + [_D, _A, _G, _D, _D, _A, _F, _D]
         + [_D, _A, _D, _D])
assert len(ROOTS) == T.n_bars

# ---------------------------------------------------------------------------
# 旋律材料
# ---------------------------------------------------------------------------
INTRO_HARM = "0:2 6:1 5:1 | 6:3 3:1 | 5:2 3:1 2:1 | 3:4 | 0:1 2:1 3:1 5:1 | 6:4"     # 1-6 泛音
_P1 = "6,:1.5 1:0.5 2:2 | 3^~:2.5 5-:0.5 3:1 | 2:1 3:0.5 2:0.5 1-:1 6,:1 | 6,~:4"
_P2 = "3:1.5 5:0.5 6:2 | 5v~:1.5 6:0.5 5-:1 3:1 | 2:1 3:1 5:1 3:1 | 2~:4"
_P3 = "6,:1.5 1:0.5 2:1 3:1 | 5:1 3:1 2-:1.5 3:0.5 | 1:1 2:0.5 1:0.5 6,^:2 | 6,~:4"
THEME = f"{_P1} | {_P2} | {_P3}"                    # 7-18
REPRISE = f"{_P1} | {_P3}"                          # 31-38 (原样)
B_MEL = ("3:1 5:1 6:2 | 1':1.5 6:0.5 5:2 | 6:1 5:0.5 3:0.5 2:2 | 3~:3.5 0:0.5 | "
         "5:1.5 6:0.5 1':1 2':1 | 3'~:2 2':1 1':1 | 6:1 1':1 6:0.5 5:0.5 3:1 | 5~:3.5 0:0.5 | "
         "6:2 5:1 3:1 | 2:1.5 3:0.5 5:1 3:1 | 2:1 1:1 6,:1 1:1 | 2~:3.5 0:0.5")          # 19-30
# 加花 (主题第一、三句, 31-38)
VAR = ("6,:1 1:0.5 2:0.5 3:1 2:1 | 3:0.5 5:0.5 6:0.5 5:0.5 3~:1.5 2:0.5 | "
       "3:0.5 2:0.5 3:0.5 5:0.5 2:0.5 1:0.5 6,:1 | 6,~:3 1:0.5 2:0.5 | "
       "3:1 2:0.5 1:0.5 2:1 3:1 | 5:0.5 6:0.5 5:0.5 3:0.5 2:1 3:0.5 5:0.5 | "
       "3:0.5 2:0.5 1:0.5 2:0.5 1:0.5 6,:0.5 5,:0.5 6,:0.5 | 6,~:4")
# 箫的长音副旋律: A 段第二、三句 (11-18) 与 B 段 (19-30, 古琴领奏时)
COUNTER_A = "0:2 6:2 | 1':3 6:1 | 5:2 3:2 | 2~:4 | 0:2 3:2 | 5:2 6:1 5:1 | 3:2 2:2 | 6,~:3.5 0:0.5"
COUNTER_B = ("0:4 | 0:2 1':2 | 6:2 5:2 | 1'~:4 | 0:4 | 5:2 6:2 | 1':2 6:2 | 5~:4 | "
             "0:4 | 6:2 5:2 | 3:2 5:2 | 2'~:3.5 0:0.5")
# 古琴在对方的长音里轻声回应 (留白处), 低八度
QIN_ANSWER = ("0:4 | 0:4 | 0:4 | 0:2 6:1 5-:0.5 3:0.5 | 0:4 | 0:4 | 0:4 | 0:2 3:1 2-:0.5 1:0.5 | "
              "0:4 | 0:4 | 0:4 | 0:2 6,:1 1-:0.5 2:0.5")                                   # 19-30
QIN_ECHO = ("0:4 | 0:4 | 0:4 | 0:2 2:1 1-:0.5 6,:0.5 | 0:4 | 0:4 | 0:4 | 0:2 5:1 3-:0.5 2:0.5 | "
            "0:4 | 0:4 | 0:4 | 0:2 2:1 1-:0.5 6,:0.5")                                      # 7-18
O_HARM = "5:2 3:1 2:1 | 6,:2 6:2 | 0:4 | 0:4"   # 39-42: 最后一声泛音在第 40 小节第 3 拍 (约 169 秒)

MEL_DYN = curve([(1, .44), (6, .46), (7, .52), (10, .5), (11, .56), (14, .54), (15, .58), (18, .52), (19, .54),
                 (24, .64), (26, .58), (30, .54), (31, .58), (34, .6), (35, .67), (37, .62), (38, .56), (39, .46),
                 (43, .42)])
ACC_DYN = curve([(1, .36), (18, .36), (19, .38), (30, .38), (31, .4), (38, .4), (39, .34), (43, .34)])


def _p(text, bar, shift=0):
    return SCALE.parse(text, bar, shift=shift)


def _zheng_acc(bars, pattern, gain=1.0):
    ev = []
    for b in bars:
        ev += arp(SCALE, T, b, ROOTS[b - 1], pattern, ACC_DYN(T.bb(b)) * gain, accent=1.06)
    return ev


def _bells(zhong_bars, ling_bars, vel=0.46):
    return [zhong(T, b, ROOTS[b - 1] + 12, vel) for b in zhong_bars] + [ling(T, b, 0.34) for b in ling_bars]


def _chimes(**kw):
    c = dict(calm_s=[(0.0, float(T.beat_to_sec(T.bb(7)))), (float(T.beat_to_sec(T.bb(39))), T.loop_seconds)],
             until_s=T.loop_seconds - 10.0, gap_calm=(8, 14), gap=(16, 26))
    c.update(kw)
    return c


def build(arrangement: str = "full") -> Score:
    S = Score(piece=NAME, title=TITLE, arrangement=arrangement, arrangement_title=ARRANGEMENTS[arrangement],
              scale=SCALE, timing=T, sections=SECTIONS, qin_open=QIN_OPEN)
    A, B, A2 = range(7, 19), range(19, 31), range(31, 39)
    # 引子: 散音撮 D2+D3 一声, 再起泛音; 尾声: 泛音 + 散音
    opening = ([dict(kind="pluck", beat=0.0, midi=38, vel=0.46, orn="~", dur=8.0),
                dict(kind="pluck", beat=0.03, midi=50, vel=0.36, orn="~", dur=8.0)]
               + qin_harmonics(_p(INTRO_HARM, 1), 0.5))
    ending = qin_harmonics(_p(O_HARM, 39), 0.48) + qin_bass(T, ROOTS, [39], 0.4)
    sheng_v = lambda b: 0.34 if b < 19 else (0.4 if b < 31 else 0.38)

    if arrangement == "full":
        # 古琴领奏 A, 箫领奏 B (古琴在留白处回应), A' 琴箫同奏 (箫加花); 笙、筝轻轻托底
        S.qin = (opening + qin_line(_p(THEME, 7, -12), MEL_DYN) + qin_line(_p(QIN_ANSWER, 19, -12), MEL_DYN, 0.85)
                 + qin_bass(T, ROOTS, list(range(19, 31, 2)), 0.4) + qin_line(_p(REPRISE, 31, -12), MEL_DYN, 0.95)
                 + qin_bass(T, ROOTS, [31, 35], 0.4) + ending)
        S.xiao = (xiao_line(_p(COUNTER_A, 11), MEL_DYN, 0.78) + xiao_line(_p(B_MEL, 19), MEL_DYN)
                  + xiao_line(_p(VAR, 31), MEL_DYN, 0.85))
        S.zheng = ([gliss(T, 18, 3, 62, 86, True, 1.3, 0.16, 0.32)] + _zheng_acc(B, P_HALF, 0.8)
                   + _zheng_acc(A2, P_LH, 0.75))
        S.sheng = sheng_roots(SCALE, T, ROOTS, 7, 38, sheng_v) + sheng_roots(SCALE, T, ROOTS, 39, 40, 0.32)
        S.bells = _bells([1, 19, 31, 39], [11, 23, 35])
        S.chimes = _chimes()
        S.mix = {"qin": -19.5, "qin_harm": -23.0, "xiao": -21.5, "zheng": -25.5, "sheng": -30.0}

    elif arrangement == "solo":
        # 古琴独奏: 泛音起 → 按音主题 → B 段全用泛音 → 加花再现 → 泛音收
        S.qin = (opening + qin_line(_p(THEME, 7, -12), MEL_DYN) + qin_bass(T, ROOTS, [7, 11, 15], 0.38)
                 + qin_harmonics(_p(B_MEL, 19), 0.52) + qin_bass(T, ROOTS, [19, 23, 27], 0.36, dur=6.0)
                 + qin_line(_p(VAR, 31, -12), MEL_DYN, 0.98) + qin_bass(T, ROOTS, [31, 35], 0.4) + ending)
        S.chimes = None
        S.mix = {"qin": -19.0, "qin_harm": -21.0}

    elif arrangement == "duet":
        # 琴箫合奏, 与合奏版角色互换: A 箫领奏、古琴回应; B 古琴领奏、箫长音相托; A' 箫加花、古琴原样
        S.qin = (opening + qin_bass(T, ROOTS, list(A), 0.4, dur=6.0) + qin_line(_p(QIN_ECHO, 7, -12), MEL_DYN, 0.85)
                 + qin_line(_p(B_MEL, 19, -12), MEL_DYN) + qin_bass(T, ROOTS, [19, 23, 27], 0.36)
                 + qin_line(_p(REPRISE, 31, -12), MEL_DYN, 0.92) + ending)
        S.xiao = (xiao_line(_p(THEME, 7), MEL_DYN) + xiao_line(_p(COUNTER_B, 19), MEL_DYN, 0.8)
                  + xiao_line(_p(VAR, 31), MEL_DYN, 0.9))
        S.bells = _bells([1, 39], [], vel=0.38)
        S.chimes = None
        S.mix = {"xiao": -20.0, "qin": -20.5, "qin_harm": -23.5}

    elif arrangement == "ambient":
        # 空灵: 笙铺底, 古琴泛音只取各段的长音, 编钟、碰铃、风铃, 远处一管箫
        S.qin = (opening + qin_harmonics(_p(THEME, 7), 0.48, min_dur=2.0)
                 + qin_harmonics(_p(B_MEL, 19), 0.46, min_dur=2.0) + qin_harmonics(_p(REPRISE, 31), 0.48, min_dur=2.0)
                 + ending)
        S.sheng = sheng_roots(SCALE, T, ROOTS, 1, 40, lambda b: 0.36 if b < 7 or b > 38 else 0.42)
        S.xiao = xiao_line(_p(COUNTER_B, 19), MEL_DYN, 0.55)
        S.zheng = [gliss(T, 18, 3, 62, 86, True, 1.4, 0.14, 0.3), gliss(T, 39, 1, 62, 86, False, 1.8, 0.3, 0.16)]
        S.bells = _bells([1, 5, 9, 13, 17, 21, 25, 29, 33, 37], [7, 15, 23, 31], vel=0.42)
        S.chimes = _chimes(calm_s=[(0.0, T.loop_seconds)], gap_calm=(6, 10), vel=(0.2, 0.34))
        S.mix = {"sheng": -24.0, "qin_harm": -21.5, "qin": -24.0, "bells": -25.0, "chimes": -28.0, "xiao": -24.5,
                 "zheng": -27.0}
        S.send = {"qin_harm": 0.65, "xiao": 0.6, "sheng": 0.55}

    elif arrangement == "variation":
        # 变奏: 古筝奏主题 (按滑、摇指), 箫在 B 段领奏, A' 古筝加花 / 箫原样; 古琴改弹泛音与散音
        S.zheng = (_zheng_acc(range(1, 7), P_HALF, 0.85) + zheng_line(_p(THEME, 7), MEL_DYN, tremolo_from=3.5)
                   + _zheng_acc(A, P_LH, 0.85) + _zheng_acc(B, P_SYNC, 0.75)
                   + zheng_line(_p(VAR, 31), MEL_DYN, 0.95) + _zheng_acc(A2, P_HALF, 0.8)
                   + [dict(kind="pluck", beat=T.bb(39, 3), midi=m, vel=0.3, roll=ri) for ri, m in enumerate((38, 45, 50, 57))])
        S.qin = (opening + qin_bass(T, ROOTS, list(range(7, 39, 2)), 0.42) + qin_harmonics(_p(B_MEL, 19), 0.44, min_dur=2.0)
                 + ending)
        S.xiao = (xiao_line(_p(COUNTER_A, 11), MEL_DYN, 0.75) + xiao_line(_p(B_MEL, 19), MEL_DYN)
                  + xiao_line(_p(REPRISE, 31), MEL_DYN, 0.82))
        S.sheng = sheng_roots(SCALE, T, ROOTS, 19, 38, sheng_v)
        S.bells = _bells([1, 19, 31, 39], [7, 23, 35])
        S.chimes = _chimes()
        S.mix = {"zheng": -19.5, "xiao": -21.0, "qin": -22.5, "qin_harm": -23.5, "sheng": -30.0}
    else:
        raise SystemExit(f"《{TITLE}》没有编配 {arrangement!r}, 可选: {', '.join(ARRANGEMENTS)}")
    return S


# ---------------------------------------------------------------------------
# 乐谱文档 / MIDI 用的说明 (python -m music.export_suite moyun)
# ---------------------------------------------------------------------------
PINYIN = "Moyun"
KEY = "1 = F · 羽调式 (以 6 为主音) · 古琴正调 C D F G A c d"
KEY_MIDI = "F"
SECTION_DESC = {
    "引": ("Intro Luomo", "古琴散音一声 (撮 D), 泛音引子"),
    "A": ("A Yunran", "主题三句 (起 承 合), 走音与吟猱"),
    "B": ("B Liubai", "另一件乐器接过旋律, 句尾留白, 由对方轻声回应"),
    "A'": ("A' Moyun", "主题再现, 两件乐器同奏一条旋律、各自加花 (支声), 第 35 小节最浓"),
    "尾": ("Coda Shoubi", "泛音收束, 最后一声在曲末前约 11 秒"),
}
ARR_NOTES = {
    "full": "古琴领奏 A 段, 箫领奏 B 段 (古琴在留白处回应), A' 段琴箫同奏 (箫加花); 笙与古筝轻轻托底, 编钟、碰铃、风铃",
    "solo": "古琴独奏: 泛音起 → 按音主题 → B 段全用泛音 → 加花再现 → 泛音收",
    "duet": "琴箫合奏, 与合奏版角色互换: A 段箫领奏、古琴回应; B 段古琴领奏、箫长音相托; A' 段箫加花、古琴原样",
    "ambient": "空灵: 笙铺底, 古琴泛音只取各段长音, 编钟、碰铃、风铃, 远处一管箫",
    "variation": "变奏: 古筝奏主题 (按滑、摇指), B 段箫领奏, A' 段古筝加花、箫原样; 古琴改弹泛音与散音",
}
SCORE_PARTS = [
    ("引 落墨 (1–6 小节)", [("古琴泛音", INTRO_HARM, 1)]),
    ("A 晕染 (7–18 小节) —— 主题", [("主题 (古琴低八度演奏)", THEME, 7), ("箫 副旋律 (合奏版)", COUNTER_A, 11),
                                   ("古琴 回应 (琴箫合奏版)", QIN_ECHO, 7)]),
    ("B 留白 (19–30 小节)", [("旋律", B_MEL, 19), ("古琴 回应 (合奏版)", QIN_ANSWER, 19), ("箫 长音 (琴箫合奏版)", COUNTER_B, 19)]),
    ("A' 墨韵 (31–38 小节)", [("加花", VAR, 31), ("原样 (第一、三句)", REPRISE, 31)]),
    ("尾 收笔 (39–42 小节)", [("古琴泛音", O_HARM, 39)]),
]
