"""导出《云阙》的时间轴 (每个音在音频中的秒数), 供画面做音画同步.

    python -m music.export_events      # -> output/yunque_events.json
"""
from __future__ import annotations

import json
from pathlib import Path


OUT = Path(__file__).resolve().parents[1] / "output"


def r(x, nd=3):
    return round(float(x), nd)


def build_from_score(S, as_json: bool = False):
    """任意曲目/编配的 Score -> 时间轴 (每个音在音频里的秒数)."""
    s = S.sec
    T = S.timing
    ev = {"guzheng": [], "guzheng_gliss": [], "guqin": [], "guqin_harmonic": [], "xiao": [], "sheng": [],
          "bianzhong": [], "pengling": []}
    for e in S.zheng:
        if e["kind"] == "gliss":
            ev["guzheng_gliss"].append([r(s(e["beat"])), e["dur"], e["lo"], e["hi"], "up" if e["up"] else "down"])
        else:
            t = s(e["beat"]) + e.get("roll", 0) * 0.048
            ev["guzheng"].append([r(t), int(e["midi"]), r(e["vel"], 2), e.get("orn", "")])
    for e in S.qin:
        if e["kind"] == "harmonic":
            ev["guqin_harmonic"].append([r(s(e["beat"])), int(e["midi"]), r(e["vel"], 2)])
        else:
            ev["guqin"].append([r(s(e["beat"])), int(e["midi"]), r(e["vel"], 2),
                                r(s(e["beat"] + e.get("dur", 1)) - s(e["beat"]), 2)])
    for n in S.xiao:
        ev["xiao"].append([r(s(n.beat)), r(s(n.beat + n.dur)), int(n.midi), r(n.vel, 2)])
    for e in S.sheng:
        ev["sheng"].append([r(s(e["beat0"])), r(s(e["beat1"])), e["notes"], e["vel"]])
    for e in S.bells:
        key = "bianzhong" if e["kind"] == "zhong" else "pengling"
        ev[key].append([r(s(e["beat"])), int(e["midi"]), r(e["vel"], 2)])
    for k in ev:
        ev[k].sort(key=lambda x: x[0])
    n_bars = T.n_bars
    data = {
        "title": S.title,
        "loop_seconds": S.loop_seconds,
        "bpm": T.bpm,
        "sections": [{"name": n, "start": r(s(T.bb(a))), "end": r(s(T.bb(b + 1)) if b < n_bars else S.loop_seconds)}
                     for n, a, b in S.sections],
        "bar_starts": [r(s(T.bb(b))) for b in range(1, n_bars + 1)],
        "format": {
            "guzheng": "[t, midi, vel, 技法: ~颤音 y摇指 r回滑 b按滑 f花指]",
            "guzheng_gliss": "[t, dur, lo_midi, hi_midi, up|down]  刮奏",
            "guqin": "[t, midi, vel, dur_s]",
            "guqin_harmonic": "[t, midi, vel]  古琴泛音",
            "xiao": "[t_start, t_end, midi, vel]  箫",
            "sheng": "[t_start, t_end, [midi...], vel]  笙和弦",
            "bianzhong": "[t, midi, vel]  编钟",
            "pengling": "[t, 0, vel]  碰铃",
        },
        "events": ev,
    }
    if S.piece != "yunque":
        data = {"piece": S.piece, "arrangement": S.arrangement, "arrangement_title": S.arrangement_title,
                "beats_per_bar": T.beats_per_bar, **data}
    if as_json:
        return json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return data


def build() -> dict:
    from .pieces import yunque
    return build_from_score(yunque.build("full"))


def main():
    OUT.mkdir(exist_ok=True)
    data = build()
    p = OUT / "yunque_events.json"
    p.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    print(p, p.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
