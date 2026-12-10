"""曲目登记表. 每个曲目模块提供 NAME / TITLE / ARRANGEMENTS (编配 id -> 中文名) / build(arrangement) -> Score."""
from __future__ import annotations

from importlib import import_module

PIECES = {
    "yunque": "music.pieces.yunque",      # 《云阙》 主片 (2.5D 天宫)
    "qianli": "music.pieces.qianli",      # 《千里》 青绿山水长卷
    "moyun": "music.pieces.moyun",        # 《墨韵》 水墨
    "dengying": "music.pieces.dengying",  # 《灯影》 纸雕灯
}


def load(name: str):
    if name not in PIECES:
        raise SystemExit(f"未知曲目 {name!r}, 可选: {', '.join(PIECES)}")
    return import_module(PIECES[name])
