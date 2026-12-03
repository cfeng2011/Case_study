# 天宫 · 古风纯音乐长视频 (进行中)

原创古风曲《云阙》+ 天宫画面 (云雾、瀑布、仙鹤、亭台楼阁), 用作可循环播放的背景音乐长视频.
所有声音和画面都由本目录里的代码生成, 不使用任何第三方素材.

## 配乐《云阙》

- 1 = D (D 宫五声音阶), 4/4, ♩ = 60, 48 小节 = **192 秒**, 首尾无缝循环
- 乐器 (全部代码合成): 古筝、古琴 (含泛音)、箫、笙、编钟、碰铃、风铃
- 段落: A 云起 (1-8) / B 仙阙 (9-24, 箫主题) / C 云深 (25-32, 古筝主奏) / B' 鹤归 (33-44, 古琴主题) / O 归云 (45-48)
- 成品: `output/yunque_loop.mp3` (可直接循环)

```bash
pip install -r requirements.txt
python -m music.render            # -> output/yunque_loop.wav / .mp3 (约 4 分钟)
python -m music.render --stems    # 同时导出分轨 output/stems/*.wav
```

代码结构:

| 文件 | 内容 |
|---|---|
| `music/score.py` | 乐谱与编配 (简谱记法), 速度弹性, 力度曲线; `beat_to_sec()` 把拍子换算成秒 |
| `music/jianpu.py` | 简谱解析器 |
| `music/instruments.py` | 各乐器的物理建模/加性合成 |
| `music/dsp.py` | 混响、均衡、压缩、限幅、响度, 以及循环折叠 |
| `music/render.py` | 渲染总线与母带 |

音画同步: `music/score.py` 里的 `xiao_notes()`, `guzheng_events()`, `guqin_events()`, `bell_events()`,
`sheng_events()` 给出每个音的拍位置, 用 `beat_to_sec(beat)` 即可得到它在音频里的准确时间 (渲染时只有 ±6ms 的人性化抖动).
