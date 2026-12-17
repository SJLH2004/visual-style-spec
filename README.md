# visual-style-spec

[![CI](https://github.com/SJLH2004/visual-style-spec/actions/workflows/ci.yml/badge.svg)](https://github.com/SJLH2004/visual-style-spec/actions/workflows/ci.yml)
![CI coverage](https://img.shields.io/badge/CI-Linux%20%2B%20Windows-informational)
![License](https://img.shields.io/badge/license-MIT-green)

**一份可执行的视觉审美规范：三类画面风格 + 调色倾向 + 配色规则 + 载体偏好 + 避坑清单。**

### English overview

An executable visual style guide: three picture styles (anti-polish realism / Rembrandt
lighting / pure-black single-line blueprint), colour-grading instincts, palette rules,
ticket/stamp poster conventions, and an explicit avoid-list.

不是灵感板，是**判断题标准**——每次只选一种风格，说清为什么选它，然后执行。
写给中文海报 / 修图 / 动态视觉 / 文创设计的工作流，可当 agent skill 用，也可当评审清单。

完整规范（含标注约定与参数推导）见 [`SKILL.md`](SKILL.md)。

---

## 三类画面风格（择一，不要混搭）

| 风格 | 目标 | 关键做法 |
|---|---|---|
| **反精致真实感** | 像 iPhone 随手拍的自然瑕疵，不要影楼感、不要 AI 塑料感 | 保留轻微噪点、手抖、运动模糊、非对称构图、自然光不均；避免过度锐化 / 磨皮 / HDR / 完美对称 |
| **伦勃朗光影 / 电影级质感** | 单侧主光、明暗对比强、有体积感 | 主光约 45° 侧上方，暗部补反射光；色温偏暖、高光克制、景深浅、背景压暗；避免平光 |
| **纯黑单线工艺蓝图** | 白底、纯黑单线、透视精准，像工程制图 | 线宽统一（1–2px @1080p），不用灰线不用渐变；结构线 / 隐藏线 / 标注线分层；严格一点或两点透视 |

## 调色与修图倾向

冷白皮 · 去阴影 · 提清晰度 · 扫描件质感 · 透明背景矢量

- **冷白皮**：降黄、提蓝通道、提亮但压住高光，肤色留一点青
- **去阴影**：局部提亮暗部，不做全局 HDR
- **扫描件风格**：轻微纸纹 + 边缘暗角 + 微旋转 + 降对比，保留一点印刷网点感
- **透明矢量**：纯色块、无羽化、无阴影，边缘干净；导出 PNG-24 带 alpha 或 SVG

## 配色

- **党建 / 政务类**：红 + 暗金。红色要正（不要橙红 / 玫红），金色压暗（不要亮黄），留白要足，不做满版红。
- **其余题材**：低饱和为主，一个主色 + 一个中性色 + 极小面积强调色；避免三种以上高饱和色打架。

## 创意载体偏好

偏爱**车票、邮票**等实体票证形式的创意海报。做这类时把「票证的真实细节」做足：
票号、日期、站点 / 面值、齿孔 / 打孔、印刷网点、钢印 / 水印——细节不足会像贴图。

## 明确要避免

- 同质化模板感（一眼能认出是哪个模板改的）
- AI 味：光滑皮肤、完美构图、无意义光斑、塑料质感
- 装饰性堆砌（无信息量的线条、粒子、光效）
- 与党建题材不符的花哨特效

## 使用方式

先问清：题材、用途、尺寸、是否需要印刷（CMYK）、有没有参考图。
再选定上面**一种**风格，说明为什么选它，然后执行。
**不要一次给多个风格让用户挑**——除非用户明确要求对比。

## 自测

```bash
python selftest.py
```

检查 frontmatter、必备章节、README 链接、以及是否混入个人路径/身份信息。

## 许可

MIT —— 见 [LICENSE](LICENSE)。