# Daihuo Video Kit

面向中文电商创作者的 AI 带货短视频工具包：把产品信息变成可直接使用的口播脚本、分镜和视频生成提示词，并提供发布前的连续性检查清单。

An open-source toolkit for Chinese e-commerce creators that turns product details into a spoken script, storyboard, and video-generation prompts, with a continuity QA checklist before publishing.

## Why

AI 生成带货视频时，最常见的问题不是“生成不出来”，而是：

- 前 3 秒没有钩子，用户直接划走；
- 人物、服装、产品瓶身在分段之间变化（穿帮）；
- 只展示产品，不展示使用前后的效果；
- 配音情绪、语速和字幕对不上；
- 每条视频都从零写提示词，质量不稳定。

Daihuo Video Kit 把一套可复用的制作流程固化成模板和一个零依赖命令行工具，让创作者先把脚本和分镜定对，再去生成画面。

## Features

- **脚本生成**：输入产品名、卖点、场景和目标人群，生成 15 / 30 / 45 秒口播脚本结构（钩子 → 痛点 → 演示 → 效果 → 行动号召）。
- **分镜拆分**：按每段约 10 秒拆分生成段落，标注每段的画面、动作和台词，适配主流 AI 视频生成工具的单段时长限制。
- **提示词模板**：真实场景、真实人物、自然表情的产品演示提示词模板，含负面提示词（避免变形手、瓶身变形、文字乱码等）。
- **连续性检查清单**：发布前逐帧核对人物、服装、产品形状与标签、污渍/场景一致性。
- **零依赖**：纯 Python 标准库，Python 3.9+ 即可运行。

## Quick start

```bash
git clone https://github.com/qq24160760-ux/daihuo-video-kit.git
cd daihuo-video-kit

python3 -m daihuo_video_kit \
  --product "厨房油污净" \
  --points "一喷一擦,免拆洗,不伤手" \
  --scene "家庭厨房灶台前" \
  --audience "经常做饭的家庭主妇" \
  --seconds 30
```

输出一份 Markdown 制作单：口播脚本、逐段分镜、每段的视频生成提示词和检查清单。加 `--format json` 可输出 JSON，方便接入其他自动化流程。

## Example output

见 [examples/kitchen-degreaser.md](examples/kitchen-degreaser.md)。

## Templates

- [templates/prompt-templates.md](templates/prompt-templates.md) — 视频生成提示词模板（产品特写钩子、演示、效果对比、结尾号召）
- [templates/continuity-qa.md](templates/continuity-qa.md) — 发布前连续性检查清单
- [docs/workflow.md](docs/workflow.md) — 从选题到发布的完整制作流程
- [docs/open-source-tools.md](docs/open-source-tools.md) — 配套使用的开源工具清单（附官方链接与许可证说明）

## Roadmap

- [ ] 更多品类模板（美妆、家居、食品、服饰护理）
- [ ] 字幕文件（SRT）导出
- [ ] 多平台标题与封面文案生成（视频号 / 快手 / 抖音 / 小红书）
- [ ] 分镜尾帧接力的工作流说明与示例

## Contributing

欢迎提交 Issue 和 Pull Request：新品类模板、提示词改进、真实使用反馈都可以。请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。

## License

[MIT](LICENSE)
