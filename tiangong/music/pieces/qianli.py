"""原创古风曲《千里》—— 青绿山水长卷《千里云阙》的配乐.

1 = G, 徵调式 (以 5 = D 为主音), 4/4, ♩ = 72, 54 小节 = 180 秒. 古筝主奏, 箫相和, 像在山水间一路前行.

段落
  A  启程  1-6    古筝流水般的分解和弦起步, 箫远远一声呼唤
  B  山行  7-22   主题四句 (起承转合)
  C  江阔  23-34  江面开阔, 转羽调色彩, 旋律舒展
  B' 千里  35-50  主题再现, 加花变奏, 第 43 小节达到高潮
  O  归途  51-54  下行刮奏, 泛音收束, 余音在曲末前自然散尽

主题 (简谱, 1 = G):
  | 5,. 6, 1 2 | 3. 5 3 2 | 1 2 1 6, 5, | 6, - - - |
  | 5,. 6, 1 2 | 3 2 1 6, | 1 2 3 2 6,  | 5, - - - |
  | 3 5 6. 5   | 3 2 3 5 - | 6 5 3 2 3  | 2 - - -  |
  | 5,. 6, 1 2 | 3 5 3 2 1 | 2. 3 2 1 6, | 5, - - - |
"""
from __future__ import annotations

from ..jianpu import Scale
from .base import (P_HALF, P_LH, P_SYNC, PA, PB, Score, Timing, arp, curve, gliss, ling, qin_bass, qin_harmonics,
                   qin_line, sheng_roots, xiao_line, zheng_line, zhong)

NAME = "qianli"
TITLE = "千里"
ARRANGEMENTS = {
    "full": "合奏",
    "solo": "古筝独奏",
    "duet": "箫与古琴",
    "ambient": "空灵",
    "variation": "变奏",
}

SCALE = Scale(67)  # 1 = G4
T = Timing(bpm=72, n_bars=54, phrase_ends={6: 0.08, 10: 0.06, 14: 0.10, 18: 0.07, 22: 0.12, 26: 0.07, 30: 0.09,
                                             34: 0.12, 38: 0.06, 42: 0.09, 46: 0.08, 50: 0.16})
SECTIONS = [("A 启程", 1, 6), ("B 山行", 7, 22), ("C 江阔", 23, 34), ("B' 千里", 35, 50), ("O 归途", 51, 54)]
QIN_OPEN = {38, 40, 43, 45, 47, 50, 52}  # 古琴定弦 1 = G: D2 E2 G2 A2 B2 D3 E3

_D, _E, _G, _A = 38, 40, 43, 45
_THEME_ROOTS = [_D, _G, _E, _A, _D, _G, _E, _D, _G, _E, _A, _A, _D, _G, _A, _D]
ROOTS = ([_D, _D, _G, _A, _E, _A] + _THEME_ROOTS
         + [_E, _G, _E, _E, _G, _D, _E, _G, _E, _A, _D, _A] + _THEME_ROOTS + [_D, _G, _D, _D])
assert len(ROOTS) == T.n_bars

# ---------------------------------------------------------------------------
# 旋律材料 (简谱记法见 music/jianpu.py)
# ---------------------------------------------------------------------------
A_CALL = "5,:2 6,:1 1:1 | 2:4 | 3:2 5:1 3:1 | 2~:3.5 0:0.5"                       # 3-6 小节
THEME = ("5,:1.5 6,:0.5 1:1 2:1 | (5)3:1.5 5:0.5 3:1 2:1 | 1:1 2:0.5 1:0.5 6,:1 5,:1 | 6,~:3.5 0:0.5 | "
         "5,:1.5 6,:0.5 1:1 2:1 | 3:1 2:1 1:1 6,:1 | 1:1 2:0.5 3:0.5 2:1 6,:1 | 5,~:3.5 0:0.5 | "
         "3^:1 5:1 6:1.5 5:0.5 | 3:1 2:0.5 3:0.5 5~:2 | 6:1 5:0.5 3:0.5 2:1 3:1 | 2~:3.5 0:0.5 | "
         "5,:1.5 6,:0.5 1:1 2:1 | (5)3:1 5:0.5 3:0.5 2:1 1:1 | 2:1.5 3:0.5 2:0.5 1:0.5 6,:1 | 5,~:4")
# 古琴版主题 (低八度演奏): 加走音 (-) 与绰 (^), 句尾不换气
QIN_THEME = ("5,^:1.5 6,:0.5 1:1 2:1 | 3:1.5 5-:0.5 3:1 2:1 | 1:1 2-:0.5 1:0.5 6,:1 5,:1 | 6,~:4 | "
             "5,:1.5 6,:0.5 1:1 2:1 | 3:1 2:1 1:1 6,:1 | 1:1 2:0.5 3-:0.5 2:1 6,:1 | 5,~:4 | "
             "3^:1 5:1 6:1.5 5:0.5 | 3:1 2:0.5 3:0.5 5~:2 | 6:1 5-:0.5 3:0.5 2:1 3:1 | 2~:4 | "
             "5,:1.5 6,:0.5 1:1 2:1 | 3:1 5-:0.5 3:0.5 2:1 1:1 | 2:1.5 3:0.5 2:0.5 1:0.5 6,:1 | 5,~:4")
C_MEL = ("6,:2 1:1 2:1 | 3~:3 2:1 | 1:2 6,:1 5,:1 | 6,~:3.5 0:0.5 | "
         "3:2 5:1 6:1 | 5:2 3:1 2:1 | 3:1 5:1 3:1 2:1 | 1~:3.5 0:0.5 | "
         "6:2 5:1 3:1 | 2~:3 1:1 | 6,:1 1:1 2:1 3:1 | 2~:3.5 0:0.5")
# 加花变奏 (保留主题骨干音, 用八分音符串起来)
VAR = ("5,:0.5 6,:0.5 1:0.5 6,:0.5 1:1 2:0.5 3:0.5 | 3:0.5 5:0.5 6:0.5 5:0.5 3:1 2:1 | "
       "1:0.5 2:0.5 3:0.5 2:0.5 1:0.5 6,:0.5 5,:0.5 6,:0.5 | 6,~:2 1:0.5 6,:0.5 5,:0.5 6,:0.5 | "
       "5,:1 6,:0.5 1:0.5 2:0.5 1:0.5 2:0.5 3:0.5 | 5:0.5 3:0.5 2:0.5 3:0.5 1:0.5 2:0.5 6,:0.5 1:0.5 | "
       "1:0.5 2:0.5 3:0.5 5:0.5 3:0.5 2:0.5 6,:1 | 5,~:3.5 0:0.5 | "
       "3:0.5 5:0.5 6:0.5 1':0.5 6:1 5:0.5 6:0.5 | 5:0.5 3:0.5 2:0.5 3:0.5 5:1 6:0.5 5:0.5 | "
       "6:0.5 1':0.5 6:0.5 5:0.5 3:0.5 2:0.5 3:0.5 5:0.5 | 2~:3.5 0:0.5 | "
       "5,:0.5 6,:0.5 1:0.5 2:0.5 3:0.5 2:0.5 1:0.5 2:0.5 | 3:0.5 5:0.5 6:0.5 5:0.5 3:0.5 2:0.5 1:0.5 2:0.5 | "
       "3:1 2:0.5 1:0.5 6,:0.5 1:0.5 2:0.5 6,:0.5 | 5,~:4")
# 箫的副旋律 (长音, 多与主旋律反向)
COUNTER = ("0:4 | 0:2 1:2 | 3~:4 | 2:2 1:1 2:1 | 5~:4 | 6:2 5:2 | 5:2 3:2 | 1:2 2:2 | "
           "0:2 1':2 | 1':2 6:2 | 1':2 6:2 | 5~:4 | 0:2 3:2 | 6~:4 | 5:2 3:2 | 2~:4")
# C 段后半, 箫用长音托住古筝 / 古琴
C_HOLD = "0:4 | 0:4 | 0:4 | 0:4 | 5:4 | 3:4 | 5:4 | 3~:4 | 1':4 | 6:4 | 5:4 | 6~:4"
O_HARM = "0:2 1':2 | 5:4 | 0:4 | 0:4"   # 51-54: 泛音 G5 → D5, 最后一声 (第 52 小节) 在曲末前约 10 秒

MEL_DYN = curve([(1, .42), (6, .48), (7, .56), (14, .53), (15, .62), (18, .58), (19, .6), (22, .55), (23, .5),
                 (30, .56), (34, .52), (35, .58), (42, .6), (43, .68), (46, .64), (50, .56), (51, .45), (55, .4)])
ACC_DYN = curve([(1, .42), (6, .44), (7, .34), (22, .36), (23, .42), (34, .42), (35, .36), (50, .36), (51, .4), (55, .4)])


def _p(text, bar, shift=0):
    return SCALE.parse(text, bar, shift=shift)


def _zheng_acc(bars, pattern, dyn=ACC_DYN, gain=1.0):
    ev = []
    for b in bars:
        ev += arp(SCALE, T, b, ROOTS[b - 1], pattern, dyn(T.bb(b)) * gain, accent=1.08)
    return ev


def _ending_zheng(v0=0.5):
    ev = [gliss(T, 51, 1, 62, 86, False, 1.6, v0, 0.26)]
    for ri, m in enumerate((38, 45, 50, 57)):
        ev.append(dict(kind="pluck", beat=T.bb(51, 3), midi=m, vel=0.32, roll=ri))
    return ev


def _bells(zhong_bars, ling_bars, vel=0.48):
    ev = [zhong(T, b, ROOTS[b - 1] + 12, vel) for b in zhong_bars]
    ev += [ling(T, b, 0.36) for b in ling_bars]
    return ev


def _chimes(**kw):
    c = dict(calm_s=[(0.0, float(T.beat_to_sec(T.bb(7)))), (float(T.beat_to_sec(T.bb(51))), T.loop_seconds)],
             until_s=T.loop_seconds - 9.0)
    c.update(kw)
    return c


def build(arrangement: str = "full") -> Score:
    S = Score(piece=NAME, title=TITLE, arrangement=arrangement, arrangement_title=ARRANGEMENTS[arrangement],
              scale=SCALE, timing=T, sections=SECTIONS, qin_open=QIN_OPEN)
    A, B, C, B2, O = range(1, 7), range(7, 23), range(23, 35), range(35, 51), range(51, 55)
    o_harm = qin_harmonics(_p(O_HARM, 51), 0.46)
    o_bass = qin_bass(T, ROOTS, [51], 0.4)
    sheng_dyn = lambda b: 0.44 if 23 <= b <= 34 else 0.4

    if arrangement == "full":
        # 古筝奏主题 (B) 与加花 (B'), 箫在 B 吹副旋律、在 C 领奏、在 B' 吹原主题 (支声复调)
        S.zheng = (_zheng_acc(A, PA) + zheng_line(_p(THEME, 7), MEL_DYN) + _zheng_acc(B, P_LH)
                   + _zheng_acc(C, PA) + zheng_line(_p(VAR, 35), MEL_DYN, gain=0.95) + _zheng_acc(B2, P_HALF)
                   + _ending_zheng())
        S.xiao = (xiao_line(_p(A_CALL, 3), MEL_DYN, 0.85) + xiao_line(_p(COUNTER, 7), MEL_DYN, 0.8)
                  + xiao_line(_p(C_MEL, 23), MEL_DYN, 1.0) + xiao_line(_p(THEME, 35), MEL_DYN, 0.82))
        S.qin = qin_bass(T, ROOTS, [1, 3, 5] + list(range(7, 51, 2)), 0.46) + o_harm + o_bass
        S.sheng = sheng_roots(SCALE, T, ROOTS, 7, 50, sheng_dyn) + sheng_roots(SCALE, T, ROOTS, 51, 52, 0.38)
        S.bells = _bells([1, 7, 15, 23, 35, 43, 51], [5, 13, 21, 29, 33, 41, 49])
        S.chimes = _chimes()
        S.mix = {"zheng": -19.5, "xiao": -21.0, "qin": -23.5, "sheng": -29.0}

    elif arrangement == "solo":
        # 古筝独奏: 右手旋律, 左手分解和弦; C 段长音用摇指
        S.zheng = (_zheng_acc(range(1, 3), PA) + zheng_line(_p(A_CALL, 3), MEL_DYN, 0.95, tremolo_from=4)
                   + _zheng_acc(range(3, 7), P_HALF, gain=0.85)
                   + zheng_line(_p(THEME, 7), MEL_DYN) + _zheng_acc(B, P_LH, gain=0.92)
                   + zheng_line(_p(C_MEL, 23), MEL_DYN, tremolo_from=2.5) + _zheng_acc(C, PB, gain=0.82)
                   + zheng_line(_p(VAR, 35), MEL_DYN) + _zheng_acc(B2, P_HALF, gain=0.85)
                   + _ending_zheng(0.55))
        S.chimes = None
        S.mix = {"zheng": -18.0}

    elif arrangement == "duet":
        # 箫与古琴对答: B 箫领奏古琴伴; C 古琴独白, 箫后半句以长音相托; B' 古琴奏主题, 箫吹副旋律
        S.qin = (qin_harmonics(_p(A_CALL, 3), 0.5) + qin_bass(T, ROOTS, [1, 5], 0.42)
                 + qin_bass(T, ROOTS, list(B), 0.44, dur=4.0)
                 + qin_line(_p(C_MEL, 23, -12), MEL_DYN, 0.95)
                 + qin_line(_p(QIN_THEME, 35, -12), MEL_DYN, 0.98) + o_harm + o_bass)
        S.xiao = (xiao_line(_p(THEME, 7), MEL_DYN) + xiao_line(_p(C_HOLD, 23), MEL_DYN, 0.75)
                  + xiao_line(_p(COUNTER, 35), MEL_DYN, 0.85))
        S.bells = _bells([1, 51], [], vel=0.4)
        S.chimes = _chimes(gap=(18, 30))
        S.mix = {"xiao": -19.5, "qin": -20.5, "qin_harm": -24.0}

    elif arrangement == "ambient":
        # 空灵: 笙铺底, 古琴泛音只取主题的长音, 编钟与风铃, 箫在远处
        S.qin = (qin_harmonics(_p(A_CALL, 3), 0.44, shift=12)
                 + qin_harmonics(_p(THEME, 7), 0.5, min_dur=1.5, shift=12)
                 + qin_harmonics(_p(C_MEL, 23), 0.48, min_dur=2.0, shift=12)
                 + qin_harmonics(_p(THEME, 35), 0.5, min_dur=1.5) + o_harm)
        S.sheng = sheng_roots(SCALE, T, ROOTS, 1, 52, lambda b: 0.38 if b < 7 or b > 50 else 0.44)
        S.xiao = xiao_line(_p(COUNTER, 35), MEL_DYN, 0.6)
        S.bells = _bells([1, 3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51], [9, 17, 25, 33, 41], vel=0.44)
        S.zheng = [gliss(T, 6, 3, 62, 86, True, 1.2, 0.18, 0.36), gliss(T, 51, 1, 62, 86, False, 1.6, 0.36, 0.2)]
        S.chimes = _chimes(calm_s=[(0.0, T.loop_seconds)], gap_calm=(5, 9), vel=(0.2, 0.36))
        S.mix = {"sheng": -24.0, "qin_harm": -21.5, "bells": -25.0, "chimes": -28.0, "xiao": -24.0, "zheng": -27.0}
        S.send = {"qin_harm": 0.65, "xiao": 0.6, "sheng": 0.55}

    elif arrangement == "variation":
        # 变奏: B 古琴低八度奏主题 + 古筝切分伴奏 + 箫副旋律; C 古筝摇指奏旋律;
        #       B' 箫吹加花、古筝弹原主题 (角色与合奏版互换)
        S.zheng = (_zheng_acc(A, P_SYNC) + _zheng_acc(B, P_SYNC, gain=0.78)
                   + zheng_line(_p(C_MEL, 23), MEL_DYN, tremolo_from=2.0) + _zheng_acc(C, P_LH, gain=0.9)
                   + zheng_line(_p(THEME, 35), MEL_DYN, 0.92, tremolo_from=3.5) + _zheng_acc(B2, P_HALF, gain=0.85)
                   + _ending_zheng())
        S.qin = (qin_line(_p(QIN_THEME, 7, -12), MEL_DYN) + qin_bass(T, ROOTS, [1, 3, 5] + list(range(23, 51, 2)), 0.44)
                 + o_harm + o_bass)
        S.xiao = (xiao_line(_p(A_CALL, 3), MEL_DYN, 0.85) + xiao_line(_p(COUNTER, 7), MEL_DYN, 0.8)
                  + xiao_line(_p(C_HOLD, 23), MEL_DYN, 0.7) + xiao_line(_p(VAR, 35), MEL_DYN, 0.92))
        S.sheng = sheng_roots(SCALE, T, ROOTS, 23, 50, sheng_dyn)
        S.bells = _bells([1, 7, 23, 35, 51], [11, 19, 27, 39, 47])
        S.chimes = _chimes()
        S.mix = {"zheng": -20.0, "xiao": -20.5, "qin": -21.0, "sheng": -29.5}
    else:
        raise SystemExit(f"《{TITLE}》没有编配 {arrangement!r}, 可选: {', '.join(ARRANGEMENTS)}")
    return S


# ---------------------------------------------------------------------------
# 乐谱文档 / MIDI 用的说明 (python -m music.export_suite qianli)
# ---------------------------------------------------------------------------
PINYIN = "Qianli"
KEY = "1 = G · 徵调式 (以 5 为主音) · 古琴定弦 D E G A B d e"
KEY_MIDI = "G"
SECTION_DESC = {
    "A": ("A Qicheng", "古筝流水般的分解和弦起步, 箫远远一声呼唤"),
    "B": ("B Shanxing", "主题四句 (起承转合), 一路前行"),
    "C": ("C Jiangkuo", "江面开阔, 转羽调色彩, 旋律舒展"),
    "B'": ("B' Qianli", "主题再现, 加花变奏, 第 43 小节最高"),
    "O": ("O Guitu", "下行刮奏, 古琴泛音 1̇ → 5 收束, 余音在曲末前散尽"),
}
ARR_NOTES = {
    "full": "古筝奏主题与加花; 箫在 B 段吹副旋律、C 段领奏、B' 段吹原主题 (与古筝的加花形成支声); 古琴低音, 笙铺底, 编钟、碰铃、风铃",
    "solo": "古筝独奏: 右手旋律, 左手分解和弦; C 段长音用摇指",
    "duet": "箫与古琴对答: B 段箫领奏; C 段古琴独白, 箫以长音相托; B' 段古琴奏主题 (走音、绰), 箫吹副旋律",
    "ambient": "空灵: 笙铺底, 古琴泛音只取主题的长音, 编钟与风铃, 箫在远处",
    "variation": "变奏: B 段古琴低八度奏主题、古筝切分伴奏; C 段古筝摇指; B' 段箫吹加花、古筝弹原主题 (与合奏版角色互换)",
}
SCORE_PARTS = [
    ("A 启程 (1–6 小节)", [("箫 呼唤", A_CALL, 3)]),
    ("B 山行 (7–22 小节) —— 主题", [("主题 (合奏版: 古筝)", THEME, 7), ("箫 副旋律", COUNTER, 7)]),
    ("C 江阔 (23–34 小节)", [("旋律 (合奏版: 箫)", C_MEL, 23), ("箫 长音 (箫与古琴 / 变奏版)", C_HOLD, 23)]),
    ("B' 千里 (35–50 小节)", [("加花变奏", VAR, 35), ("古琴版主题 (低八度, 走音与绰)", QIN_THEME, 35)]),
    ("O 归途 (51–54 小节)", [("古琴泛音", O_HARM, 51)]),
]
