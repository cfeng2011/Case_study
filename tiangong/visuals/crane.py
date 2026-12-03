"""仙鹤 (丹顶鹤) 飞行剪影: 侧上方视角, 双翼按投影几何扇动.

翼展投影: 摄像机略微俯视 (phi), 翅膀绕身体纵轴转动角 theta.
  近侧翼  屏幕竖向分量 = sin(phi - theta)
  远侧翼  屏幕竖向分量 = -sin(theta + phi)
"""
from __future__ import annotations

import numpy as np
from PIL import Image, ImageDraw

PHI = np.deg2rad(22)
WHITE = (246, 244, 238)
SHADE = (196, 200, 204)
BLACK = (28, 28, 30)
RED = (196, 30, 40)
BEAK = (150, 146, 120)

# 翼的平面轮廓 (u: 沿身体方向, 正为前; v: 0 翼根 -> 1 翼尖)
_LEAD = [(0.16, 0.0), (0.24, 0.22), (0.24, 0.45), (0.14, 0.6), (0.02, 0.8), (-0.1, 0.94), (-0.16, 1.0)]
_TRAIL = [(-0.24, 0.99), (-0.22, 0.92), (-0.32, 0.95), (-0.32, 0.86), (-0.42, 0.88), (-0.42, 0.78), (-0.5, 0.72), (-0.52, 0.5), (-0.5, 0.3), (-0.44, 0.12), (-0.32, 0.0)]
_BLACK_EDGE = [(-0.52, 0.55), (-0.5, 0.3), (-0.44, 0.12), (-0.32, 0.0), (-0.18, 0.0), (-0.3, 0.14), (-0.36, 0.32), (-0.38, 0.56)]


def wing_angle(t_local: float, pattern_seed: float) -> float:
    """扇动-滑翔交替: 返回翼的仰角 (弧度)."""
    cyc = 9.0
    ph = (t_local + pattern_seed * cyc) % cyc
    flap_len = 6.0
    if ph < flap_len:
        w = np.sin(np.pi * ph / flap_len) ** 0.3  # 进入/退出扇动的过渡
        return np.deg2rad(12 + 48 * w * np.sin(2 * np.pi * 0.95 * (t_local + pattern_seed)))
    return np.deg2rad(14 + 4 * np.sin(2 * np.pi * 0.3 * t_local))


def draw_crane(size_px: float, theta: float, facing: int = 1, light: float = 1.0, ss: int = 3, phi: float = -0.45):
    """返回 (预乘 RGBA float32 小图, 锚点 x, 锚点 y). size_px = 身体到喙的长度 (屏幕像素)."""
    S = size_px * ss
    w = int(S * 3.2)
    h = int(S * 2.8)
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx, cy = w * 0.45, h * 0.5
    span = 1.5 * S
    chord = 0.8 * S
    shoulder = (cx + 0.05 * S, cy - 0.06 * S)

    def wing_pts(pts, near):
        k = np.sin(phi - theta) if near else -np.sin(theta + phi)
        return [(shoulder[0] + u * chord, shoulder[1] + v * span * k) for u, v in pts]

    def col(c, f=1.0):
        return tuple(int(min(255, x * light * f)) for x in c) + (255,)

    # 远侧翼 (在身体后面, 稍暗)
    d.polygon(wing_pts(_LEAD + _TRAIL, False), fill=col(SHADE, 0.92))
    d.polygon(wing_pts(_BLACK_EDGE, False), fill=col(BLACK))
    # 腿 (向后伸直)
    d.line([(cx - 0.35 * S, cy + 0.05 * S), (cx - 1.15 * S, cy + 0.13 * S)], fill=col(BLACK), width=max(1, int(0.035 * S)))
    # 身体
    d.ellipse([cx - 0.5 * S, cy - 0.14 * S, cx + 0.45 * S, cy + 0.14 * S], fill=col(WHITE))
    d.polygon([(cx - 0.45 * S, cy - 0.06 * S), (cx - 0.72 * S, cy + 0.02 * S), (cx - 0.45 * S, cy + 0.1 * S)], fill=col(BLACK))
    # 颈 (黑), 头 (白 + 丹顶), 喙
    neck = [(cx + 0.38 * S, cy - 0.04 * S), (cx + 0.75 * S, cy - 0.1 * S), (cx + 1.1 * S, cy - 0.12 * S)]
    d.line(neck, fill=col(BLACK), width=max(2, int(0.075 * S)), joint="curve")
    hx, hy = cx + 1.16 * S, cy - 0.125 * S
    r = 0.065 * S
    d.ellipse([hx - r, hy - r * 0.9, hx + r * 1.1, hy + r * 0.9], fill=col(WHITE, 0.95))
    d.ellipse([hx - r * 0.5, hy - r * 1.0, hx + r * 0.5, hy - r * 0.2], fill=col(RED))
    d.polygon([(hx + r * 0.9, hy - r * 0.35), (hx + r * 0.9 + 0.3 * S, hy + r * 0.05), (hx + r * 0.9, hy + r * 0.35)], fill=col(BEAK))
    # 近侧翼 (在身体前面)
    d.polygon(wing_pts(_LEAD + _TRAIL, True), fill=col(WHITE))
    d.polygon(wing_pts(_BLACK_EDGE, True), fill=col(BLACK))

    if facing < 0:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
        cx = w - cx
    small = img.resize((max(2, w // ss), max(2, h // ss)), Image.LANCZOS)
    a = np.asarray(small, dtype=np.float32) / 255.0
    pre = a.copy()
    pre[..., :3] *= a[..., 3:4]
    return pre, cx / ss, cy / ss
