"""片头标题: 竖排《云阙》+ 副题 + 朱红"原创"印章, 输出 1920x1080 透明 PNG (直通 alpha, 供 ffmpeg overlay).

位置在左上方天空留白处 (松枝之下、远山之上), 不遮挡宫阙与右上方鹤群.
用法: python -m visuals.title [--out output/title_overlay.png] [--preview 背景帧.png]
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .common import W, H

FONT_DIR = Path("/usr/share/fonts/opentype/noto")
SC_INDEX = 2  # NotoSerifCJK*.ttc 中简体中文 (SC) 字面的序号

INK = (43, 39, 36)
INK_SOFT = (70, 64, 58)
SEAL_RED = (178, 38, 36)
HALO = (246, 242, 234)


def _font(bold: bool, size: int) -> ImageFont.FreeTypeFont:
    name = "NotoSerifCJK-Bold.ttc" if bold else "NotoSerifCJK-Regular.ttc"
    return ImageFont.truetype(str(FONT_DIR / name), size, index=SC_INDEX)


def _vertical(d: ImageDraw.ImageDraw, text: str, cx: float, top: float, font, fill, spacing: float = 1.15):
    """逐字竖排: 每个字在 size*spacing 的格子里水平居中. 返回底边 y."""
    size = font.size
    y = top
    for ch in text:
        if ch != " ":
            l, t, r, b = d.textbbox((0, 0), ch, font=font)
            d.text((cx - (l + r) / 2, y + (size - (t + b)) / 2), ch, font=font, fill=fill)
        y += size * spacing
    return y


def _seal(chars: str, cell: int, rng: np.random.Generator) -> Image.Image:
    """朱文/白文竖长印: 红底白字, 边缘与印面带随机残缺, 像真实钤印."""
    ss = 3
    pad = int(cell * 0.16)
    w = (cell + 2 * pad) * ss
    h = (cell * len(chars) + 2 * pad) * ss
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    r = int(0.08 * cell * ss)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=r, fill=255)
    f = _font(True, int(cell * 0.86 * ss))
    for i, ch in enumerate(chars):
        cy = (pad + cell * i + cell / 2) * ss
        l, t, rr, b = d.textbbox((0, 0), ch, font=f)
        d.text((w / 2 - (l + rr) / 2, cy - (t + b) / 2), ch, font=f, fill=0)
    a = np.asarray(m, np.float32) / 255.0
    # 印泥不均: 低频噪声做阈值侵蚀 + 边缘轻微啃缺
    from scipy.ndimage import gaussian_filter
    n1 = gaussian_filter(rng.standard_normal(a.shape), 2.2 * ss)
    n1 /= n1.std() + 1e-9
    n2 = gaussian_filter(rng.standard_normal(a.shape), 0.8 * ss)
    n2 /= n2.std() + 1e-9
    yy, xx = np.mgrid[0:h, 0:w]
    edge = np.minimum.reduce([xx, yy, w - 1 - xx, h - 1 - yy]).astype(np.float32) / (pad * ss)
    erode = (n1 * 0.75 + n2 * 0.25) - 2.1 + 1.4 * np.clip(1 - edge, 0, 1) ** 2
    a = a * (erode < 0.0)
    a = gaussian_filter(a, 0.6 * ss)
    a = np.clip((a - 0.25) / 0.5, 0, 1) * 0.93
    img = Image.new("RGBA", (w, h), SEAL_RED + (0,))
    img.putalpha(Image.fromarray((a * 255).astype(np.uint8)))
    return img.resize((w // ss, h // ss), Image.LANCZOS)


def make_title(seed: int = 7) -> Image.Image:
    rng = np.random.default_rng(seed)
    ss = 2
    big = Image.new("L", (W * ss, H * ss), 0)  # 文字 alpha (墨色统一着色)
    soft = Image.new("L", (W * ss, H * ss), 0)  # 副题 alpha (淡墨)
    db, ds = ImageDraw.Draw(big), ImageDraw.Draw(soft)

    # 竖排从右往左: 主标题列 -> 副题列 -> 乐器列
    title_cx, title_top, title_size = 236, 168, 118
    bottom = _vertical(db, "云阙", title_cx * ss, title_top * ss, _font(True, title_size * ss), 255, 1.1)
    sub_cx, sub_top = 150, 212
    _vertical(ds, "古风纯音乐", sub_cx * ss, sub_top * ss, _font(False, 33 * ss), 255, 1.32)
    _vertical(ds, "箫·筝·琴·笙", 103 * ss, (sub_top + 24) * ss, _font(False, 25 * ss), 190, 1.3)

    big = big.resize((W, H), Image.LANCZOS)
    soft = soft.resize((W, H), Image.LANCZOS)
    a_big = np.asarray(big, np.float32) / 255.0 * 0.92
    a_soft = np.asarray(soft, np.float32) / 255.0 * 0.85

    # 柔光衬底: 让墨字在明暗不一的天空上都清晰
    halo_src = Image.fromarray((np.maximum(a_big, a_soft) * 255).astype(np.uint8))
    halo = np.asarray(halo_src.filter(ImageFilter.GaussianBlur(16)), np.float32) / 255.0
    halo = np.clip(halo * 2.4, 0, 1) * 0.30

    rgb = np.zeros((H, W, 3), np.float32)
    alpha = np.zeros((H, W), np.float32)

    def over(col, a):
        nonlocal rgb, alpha
        col = np.asarray(col, np.float32) / 255.0
        rgb = rgb * (1 - a[..., None]) + col * a[..., None]
        alpha = alpha * (1 - a) + a

    # 在预乘空间叠加, 最后再除回直通 alpha
    over(HALO, halo)
    over(INK, a_big)
    over(INK_SOFT, a_soft)

    out = np.zeros((H, W, 4), np.float32)
    out[..., :3] = np.where(alpha[..., None] > 1e-6, rgb / np.maximum(alpha[..., None], 1e-6), 0)
    out[..., 3] = alpha
    img = Image.fromarray((np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8), "RGBA")

    seal = _seal("原创", 40, rng)
    img.alpha_composite(seal, (int(title_cx - seal.width / 2 + 2), int(bottom / ss + 22)))
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="output/title_overlay.png")
    ap.add_argument("--preview", default=None, help="把标题叠到这张背景帧上看效果")
    args = ap.parse_args()
    img = make_title()
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    img.save(args.out)
    print("标题 ->", args.out)
    if args.preview:
        bg = Image.open(args.preview).convert("RGBA")
        bg.alpha_composite(img)
        p = Path(args.out).with_name("title_preview.png")
        bg.convert("RGB").save(p)
        print("预览 ->", p)


if __name__ == "__main__":
    main()
