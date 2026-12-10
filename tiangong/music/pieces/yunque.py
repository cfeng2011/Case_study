"""《云阙》: 把原有的 music/score.py 包装成通用的 Score, 渲染结果与改造前一致."""
from __future__ import annotations

from .. import score
from ..jianpu import Scale
from .base import Score, Timing

NAME = "yunque"
TITLE = "云阙"
ARRANGEMENTS = {"full": "合奏"}


class _YunqueTiming(Timing):
    def beat_to_sec(self, beat):  # 沿用 score.py 自己的弹性速度
        return score.beat_to_sec(beat)


def build(arrangement: str = "full") -> Score:
    T = _YunqueTiming(bpm=score.BPM, n_bars=score.N_BARS, beats_per_bar=score.BEATS_PER_BAR)
    return Score(
        piece=NAME, title=TITLE, arrangement="full", arrangement_title="合奏",
        scale=Scale(62), timing=T, sections=list(score.SECTIONS),
        xiao=score.xiao_notes(), zheng=score.guzheng_events(), qin=score.guqin_events(),
        sheng=score.sheng_events(), bells=score.bell_events(),
        chimes=dict(calm_s=[(0.0, float(score.beat_to_sec(score.bb(9)))),
                            (float(score.beat_to_sec(score.bb(45))), score.LOOP_SECONDS)],
                    until_s=score.LOOP_SECONDS - 1),
    )
