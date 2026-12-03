"""渲染天宫画面 (192 秒无缝循环, 1080p30), 并与《云阙》合成视频.

用法:
    python -m visuals.render --preview 0,30,60,120        # 渲染几帧 PNG 预览 (秒)
    python -m visuals.render                              # 渲染完整循环 -> output/tiangong_loop_silent.mp4
    python -m visuals.render --frames 0:900               # 只渲染一段 (帧号区间), 调试用
"""
from __future__ import annotations

import argparse
import json
import multiprocessing as mp
import subprocess
import time
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates

from .common import (FPS, H, LOOP_SECONDS, N_FRAMES, W, add_light, add_sprite, comp_alpha_rows, comp_premul,
                     comp_premul_wrapx, finalize, mix, rgb, smoothstep)
from .crane import draw_crane, wing_angle
from .scene import HAZE, LIGHT_WARM, SUN, Scene

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"
TWO_PI = 2 * np.pi
WATER_SPEED = 68 * 512 / LOOP_SECONDS   # 每圈正好滚动整数个纹理高度
WATER_SPEED2 = 41 * 512 / LOOP_SECONDS


def _bell_times():
    p = OUT / "yunque_events.json"
    if p.exists():
        return [e[0] for e in json.loads(p.read_text())["events"]["bianzhong"]]
    return [0.13, 16.06, 32.15, 64.09, 80.07, 96.15, 112.07, 128.13, 144.06, 160.08, 176.16]


class Renderer:
    def __init__(self, scene: Scene):
        self.sc = scene
        self.buf = np.empty((H, W, 3), np.float32)
        self.out = np.empty((H, W, 3), np.uint8)
        self.bells = np.array(_bell_times())
        # 雾层定义: (瓦片, 上沿, 下沿, 最大不透明度, 缩放, 每圈平移瓦片数, 扭曲幅度, 阈值, 顶色, 底色)
        warm = mix(HAZE, rgb("#fffaf2"), 0.6)
        self.mists = [
            dict(k=0, y0=420, y1=720, amax=0.55, scale=0.55, tiles=1, warp=34, lo=-0.2, hi=1.5,
                 c0=mix(HAZE, rgb("#ffffff"), 0.3), c1=warm),
            dict(k=1, y0=540, y1=900, amax=0.62, scale=0.75, tiles=-2, warp=48, lo=-0.2, hi=1.8,
                 c0=rgb("#fffdf8"), c1=mix(warm, rgb("#dfe4e8"), 0.3)),
            dict(k=2, y0=0, y1=H, amax=0.16, scale=0.35, tiles=1, warp=60, lo=0.0, hi=2.0,
                 c0=rgb("#fffaf0"), c1=rgb("#fffaf0")),
        ]
        for m in self.mists:
            h4 = (m["y1"] - m["y0"]) // 4
            gy, gx = np.mgrid[0:h4, 0:W // 4].astype(np.float32)
            m["gy"], m["gx"] = gy, gx
            yy = gy / max(h4 - 1, 1)
            if m["k"] == 2:
                m["band"] = (0.4 + 0.6 * smoothstep(0.2, 1.0, yy)).astype(np.float32)
            else:
                m["band"] = (smoothstep(0.0, 0.35, yy) * (1 - smoothstep(0.75, 1.0, yy))).astype(np.float32)
            rows = np.linspace(0, 1, m["y1"] - m["y0"], dtype=np.float32)[:, None]
            m["rowcol"] = mix(m["c0"], m["c1"], rows).astype(np.float32)
        yl = np.arange(H // 4, dtype=np.float32)[:, None] * 4
        self.ray_vmask = (1 - smoothstep(380, 640, yl)).astype(np.float32)
        # 云海上被阳光照亮的一片
        ys0, xs0 = np.mgrid[0:H, 0:W].astype(np.float32)
        self.cloud_sun = (np.exp(-(((xs0 - SUN[0]) / 460) ** 2 + ((ys0 - 790) / 120) ** 2)) * smoothstep(700, 780, ys0)).astype(np.float32)
        # 钟声时宫阙的暖光脉冲
        ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
        self.palace_glow = (np.exp(-(((xs - 1120) / 230) ** 2 + ((ys - 360) / 120) ** 2))).astype(np.float32)

    # -- 元素 --------------------------------------------------------------
    def _mist(self, m, t):
        sc = self.sc
        ph = TWO_PI * t / LOOP_SECONDS
        k = m["k"]
        gy, gx = m["gy"], m["gx"]
        R = 26.0
        wt0, wt1 = sc.warp_tiles
        wx = map_coordinates(wt0, [gy * 0.5 + R * np.sin(ph + k), gx * 0.5 + R * np.cos(ph + k)], order=1, mode="grid-wrap")
        wy = map_coordinates(wt1, [gy * 0.5 + R * np.cos(ph + 2 * k), gx * 0.5 + R * np.sin(ph + 2 * k)], order=1, mode="grid-wrap")
        u = gx * m["scale"] + m["tiles"] * 512.0 * t / LOOP_SECONDS + m["warp"] * wx
        v = gy * m["scale"] * 1.2 + m["warp"] * 0.6 * wy + 40 * k
        dens = map_coordinates(sc.mist_tiles[k], [v, u], order=1, mode="grid-wrap")
        a = smoothstep(m["lo"], m["hi"], dens) * m["band"] * m["amax"]
        full = np.asarray(Image.fromarray(a.astype(np.float32), "F").resize((W, m["y1"] - m["y0"]), Image.BICUBIC))
        comp_alpha_rows(self.buf, np.clip(full, 0, 1).astype(np.float32), m["rowcol"], m["y0"])

    def _water(self, wf, t, ox, oy, opacity=1.0):
        tex = self.sc.water_tex
        rows = np.arange(wf.shape[0])[:, None]
        s1 = int(WATER_SPEED * t) % 512
        s2 = int(WATER_SPEED2 * t) % 512
        t1 = tex[(rows - s1) % 512, wf.tex_cols]
        t2 = tex[(rows - s2 + 200) % 512, (wf.tex_cols + 57) % 128]
        v = 0.6 * t1 + 0.4 * t2
        lum = 0.8 + 0.3 * v ** 1.6 - 0.14 * np.abs(wf.u)
        col = np.empty(wf.shape + (3,), np.float32)
        base = np.array([0.9, 0.94, 0.96], np.float32)
        col[:] = base * lum[..., None]
        side = np.clip(-wf.u if SUN[0] < wf.x0 else wf.u, 0, 1)
        col += (0.12 * side * (1 - wf.f))[..., None] * LIGHT_WARM
        a = wf.mask * (0.38 + 0.62 * smoothstep(0.25, 0.8, v)) * opacity
        pre = np.empty(wf.shape + (4,), np.float32)
        pre[..., :3] = col * a[..., None]
        pre[..., 3] = a
        comp_premul(self.buf, pre, wf.x0 + ox, wf.y0 + oy, 1.0)

    def _crane(self, spec, t, cam_x, cam_y):
        start, dur, p0, p1, size, sway, par, seed, light = spec
        tau = (t - start) % LOOP_SECONDS
        if tau >= dur:
            return
        f = tau / dur
        x = p0[0] + (p1[0] - p0[0]) * f
        y = p0[1] + (p1[1] - p0[1]) * f + sway * np.sin(TWO_PI * tau / 15.0 + seed * 6.0)
        theta = wing_angle(tau, seed)
        y -= 0.06 * size * np.sin(theta)  # 扇翅时身体轻微起伏
        facing = 1 if p1[0] > p0[0] else -1
        pre, ax, ay = draw_crane(size, theta, facing=facing, light=light, phi=-0.45 if y < 560 else 0.25)
        comp_premul(self.buf, pre, x - ax - par * cam_x, y - ay - par * cam_y, 1.0)

    def _rays(self, t):
        sc = self.sc
        ph = TWO_PI * t / LOOP_SECONDS
        th = sc.ray_theta + 0.03 * np.sin(ph)
        n = sc.ray_profile.size
        idx = (th + np.pi) / TWO_PI * n
        i0 = np.floor(idx).astype(np.int64) % n
        fr = idx - np.floor(idx)
        prof = sc.ray_profile[i0] * (1 - fr) + sc.ray_profile[(i0 + 1) % n] * fr
        r = sc.ray_r
        rays = smoothstep(-0.2, 2.2, prof) * np.exp(-r / 520.0) * smoothstep(40, 220, r)
        rays *= (0.1 + 0.03 * np.sin(2 * ph + 0.5)) * (1 - 0.7 * sc.mid_alpha_small) * self.ray_vmask
        full = np.asarray(Image.fromarray(rays.astype(np.float32), "F").resize((W, H), Image.BILINEAR))
        add_light(self.buf, full.astype(np.float32), LIGHT_WARM, 0)

    def _particles(self, t):
        p = self.sc.particles
        ph = TWO_PI * t / LOOP_SECONDS
        xs = (p["x0"] + p["vx"] * t) % W
        ys = p["y0"] + p["bob_amp"] * np.sin(p["bob_k"] * ph + p["bob_ph"])
        tw = 0.5 + 0.5 * np.sin(p["tw_k"] * ph + p["tw_ph"])
        col = np.array([1.0, 0.9, 0.7], np.float32)
        for i in range(xs.size):
            g = p["gain"][i] * tw[i] ** 2
            if g < 0.02:
                continue
            add_sprite(self.buf, self.sc.sprites[p["size"][i]], xs[i], ys[i], g * 0.6, col)

    # -- 一帧 --------------------------------------------------------------
    def frame(self, i: int) -> np.ndarray:
        sc = self.sc
        t = (i % N_FRAMES) / FPS
        ph = TWO_PI * t / LOOP_SECONDS
        cam_x = 34.0 * np.sin(ph)
        cam_y = 6.0 * np.sin(2 * ph + 1.0)
        dst = self.buf
        dst[:] = sc.sky

        def layer(name, par, dy=0.0, opacity=1.0):
            lay, x0, y0 = sc.layers[name]
            comp_premul(dst, lay, x0 - par * cam_x, y0 - par * cam_y + dy, opacity)

        layer("far1", 0.12)
        layer("far2", 0.22)
        comp_premul_wrapx(dst, sc.cloud_far, -(t / LOOP_SECONDS) * sc.cloud_far.shape[1] - 0.3 * cam_x,
                          sc.cloud_far_y - 0.3 * cam_y + 3.0 * np.sin(2 * ph), 1.0)
        for c in sc.cranes:
            if c[6] < 0.45:
                self._crane(c, t, cam_x, cam_y)
        self._mist(self.mists[0], t)
        layer("mid", 0.5)
        for wf in sc.waterfalls:
            self._water(wf, t, -0.5 * cam_x, -0.5 * cam_y)
        bob = 7.0 * np.sin(2 * ph + 0.3)
        layer("island", 0.62, dy=bob)
        for wf in sc.island_falls:
            self._water(wf, t, -0.62 * cam_x, -0.62 * cam_y + bob)
        for c in sc.cranes:
            if 0.45 <= c[6] < 0.8:
                self._crane(c, t, cam_x, cam_y)
        self._mist(self.mists[1], t)
        comp_premul_wrapx(dst, sc.cloud_wisp, -2 * (t / LOOP_SECONDS) * sc.cloud_wisp.shape[1] - 0.72 * cam_x,
                          sc.cloud_wisp_y - 0.72 * cam_y + 4.0 * np.sin(2 * ph + 1.7), 1.0)
        comp_premul_wrapx(dst, sc.cloud_near, -(t / LOOP_SECONDS) * sc.cloud_near.shape[1] - 0.85 * cam_x,
                          sc.cloud_near_y - 0.85 * cam_y + 5.0 * np.sin(2 * ph + 2.4), 1.0)
        add_light(dst, self.cloud_sun, LIGHT_WARM * 0.09, 0)
        for c in sc.cranes:
            if c[6] >= 0.8:
                self._crane(c, t, cam_x, cam_y)
        layer("branch", 1.25, dy=2.0 * np.sin(4 * ph))
        self._mist(self.mists[2], t)
        self._rays(t)
        # 钟声: 宫阙暖光轻轻一亮
        # 起亮用高斯型缓入 (~0.3s), 避免钟响那一帧整片宫阙突然跳亮
        dt = (t - self.bells) % LOOP_SECONDS
        env = (1.0 - np.exp(-(dt / 0.3) ** 2)) * np.exp(-dt / 1.8) * (dt < 9.0)
        pulse = float(np.sum(env))
        if pulse > 0.01:
            add_light(dst, self.palace_glow, LIGHT_WARM * (0.085 * min(pulse, 1.5)), 0)
        self._particles(t)
        return finalize(dst, sc.vignette, sc.grain[i % len(sc.grain)], self.out)


# ---------------------------------------------------------------------------
_R: Renderer | None = None


def _init_worker():
    pass


def _work(i):
    return _R.frame(i).tobytes()


def main():
    global _R
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", default=None, help="逗号分隔的秒数, 输出 PNG")
    ap.add_argument("--frames", default=None, help="帧区间 a:b")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--crf", type=int, default=19)
    ap.add_argument("--out", default=str(OUT / "tiangong_loop_silent.mp4"))
    args = ap.parse_args()

    t0 = time.time()
    scene = Scene()
    _R = Renderer(scene)
    print(f"场景就绪 {time.time() - t0:.1f}s")
    _R.frame(0)  # 预热 numba

    if args.preview:
        prev = OUT / "preview"
        prev.mkdir(parents=True, exist_ok=True)
        for s in args.preview.split(","):
            fi = int(round(float(s) * FPS))
            t1 = time.time()
            img = _R.frame(fi)
            print(f"  帧 {fi} ({float(s):.1f}s): {time.time() - t1:.2f}s")
            Image.fromarray(img).save(prev / f"frame_{float(s):06.1f}.png")
        return

    a, b = 0, N_FRAMES
    if args.frames:
        a, b = map(int, args.frames.split(":"))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", str(args.crf),
           "-pix_fmt", "yuv420p", "-g", str(FPS * 4), "-movflags", "+faststart", args.out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    ctx = mp.get_context("fork")
    t1 = time.time()
    with ctx.Pool(args.workers, initializer=_init_worker) as pool:
        for k, data in enumerate(pool.imap(_work, range(a, b), chunksize=4)):
            ff.stdin.write(data)
            if k % 300 == 0:
                el = time.time() - t1
                print(f"  {k}/{b - a} 帧, {el:.0f}s, 预计剩余 {el / max(k, 1) * (b - a - k):.0f}s", flush=True)
    ff.stdin.close()
    ff.wait()
    print(f"完成 {args.out}  ({time.time() - t0:.0f}s)")


if __name__ == "__main__":
    main()
