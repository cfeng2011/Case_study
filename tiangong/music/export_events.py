"""导出《云阙》的时间轴 (每个音在音频中的秒数), 供画面做音画同步.

    python -m music.export_events      # -> output/yunque_events.json
"""
from __future__ import annotations

import json
from pathlib import Path

from . import score

OUT = Path(__file__).resolve().parents[1] / "output"


def r(x, nd=3):
    return round(float(x), nd)


def build() -> dict:
    s = score.beat_to_sec
    ev = {"guzheng": [], "guzheng_gliss": [], "guqin": [], "guqin_harmonic": [], "xiao": [], "sheng": [],
          "bianzhong": [], "pengling": []}
    for e in score.guzheng_events():
        if e["kind"] == "gliss":
            ev["guzheng_gliss"].append([r(s(e["beat"])), e["dur"], e["lo"], e["hi"], "up" if e["up"] else "down"])
        else:
            t = s(e["beat"]) + e.get("roll", 0) * 0.048
            ev["guzheng"].append([r(t), int(e["midi"]), r(e["vel"], 2), e.get("orn", "")])
    for e in score.guqin_events():
        if e["kind"] == "harmonic":
            ev["guqin_harmonic"].append([r(s(e["beat"])), int(e["midi"]), r(e["vel"], 2)])
        else:
            ev["guqin"].append([r(s(e["beat"])), int(e["midi"]), r(e["vel"], 2),
                                r(s(e["beat"] + e.get("dur", 1)) - s(e["beat"]), 2)])
    for n in score.xiao_notes():
        ev["xiao"].append([r(s(n.beat)), r(s(n.beat + n.dur)), int(n.midi), r(n.vel, 2)])
    for e in score.sheng_events():
        ev["sheng"].append([r(s(e["beat0"])), r(s(e["beat1"])), e["notes"], e["vel"]])
    for e in score.bell_events():
        key = "bianzhong" if e["kind"] == "zhong" else "pengling"
        ev[key].append([r(s(e["beat"])), int(e["midi"]), r(e["vel"], 2)])
    for k in ev:
        ev[k].sort(key=lambda x: x[0])
    return {
        "title": "云阙",
        "loop_seconds": score.LOOP_SECONDS,
        "bpm": score.BPM,
        "sections": [{"name": n, "start": r(s(score.bb(a))), "end": r(s(score.bb(b + 1)) if b < 48 else score.LOOP_SECONDS)}
                     for n, a, b in score.SECTIONS],
        "bar_starts": [r(s(score.bb(b))) for b in range(1, score.N_BARS + 1)],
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


def main():
    OUT.mkdir(exist_ok=True)
    data = build()
    p = OUT / "yunque_events.json"
    p.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    print(p, p.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
