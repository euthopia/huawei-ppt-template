# Huawei PPT Template

[English](README.md) · **中文**

**用 AI Agent 制作可编辑的华为风格 PowerPoint，支持中文和英文。** 适用于产品介绍、方案总览、汇报与专项页、一页纸和客户方案。

![模板页：封面、章节页、内容页和致谢页](docs/template-preview.jpg)

## 能做什么

- **原生可编辑的 .pptx**：真实的文本框、形状和图表，套用华为母版，保留原版封面、章节页、页脚、页码、Logo 和致谢页。
- **高密度评审表**：`d.review(...)` 把逐条证据生成原生可编辑的表格，带结论行和决策栏。行高按内容测量，内容较多时自动续页并重复表头。
- **60 个版式和 20 多个自动排版方法**：方案总览、行列矩阵、中心辐射、半圆、战略屋、阶梯、世界地图、时间线、流程、指标、卡片、表格和原生图表。每段文字都会测量尺寸，不会溢出或重叠。
- **中英文都排得好**：中文用微软雅黑，标签不会把一个词拆到两行，避免孤字，标题可用红色加粗前缀（`专项名：结论`），全角标点。
- **质量检查**：对保存后的文件做审查（文本框和表格单元格是否放得下、重叠、页脚区、越界、措辞），以及 **unslop** 检查，找出“AI 味”的设计和文案：空洞的夸张词、表情符号、占位数字、无来源的数据、红色过多、字号不统一。
- **图标**：171 个华为图标（行业、产品、芯片、国旗，使用 `hw:` 前缀），另有 172 个线性图标和 75 个圆形国旗。
- **适用于各种 Agent**：一个文件夹，包含 `SKILL.md`、Python 脚本和素材，可用于 Claude Code、Claude 应用、Codex、CodeArts Agent、Cursor、Copilot、Gemini CLI 等。

## 安装

**最快的方式：**从[最新发布版本](https://github.com/euthopia/huawei-ppt-template/releases/latest)下载：`huawei-ppt-template.zip`（适用于各类 AI 助手，见 [START-HERE.md](START-HERE.md)）、`huawei-ppt-template.skill`（Claude 应用）或 `SKILL.md`。

需要 **Python 3.9+** 和三个包：

```bash
pip install python-pptx lxml pillow
```

LibreOffice 和 poppler 为可选项，安装后 Agent 可以渲染预览图并逐页检查。

| 工具 | 安装方法 |
|---|---|
| **Claude Code** | `git clone https://github.com/euthopia/huawei-ppt-template ~/.claude/skills/huawei-ppt-template` |
| **Claude 应用**（桌面版 / claude.ai） | 运行 `python tools/package_skill.py --claude`，在 **Settings → Capabilities → Skills** 上传 `dist/huawei-ppt-template.skill`。（Claude 应用的技能最多 200 个文件且不能包含 .zip，此命令会把图标打包成拼图图片。） |
| **Codex** | `git clone https://github.com/euthopia/huawei-ppt-template ~/.agents/skills/huawei-ppt-template`，重启 Codex 后输入 `$huawei-ppt-template` |
| **CodeArts Agent** | `git clone https://github.com/euthopia/huawei-ppt-template ~/.codeartsdoer/skills/huawei-ppt-template`，或 `npx skills add euthopia/huawei-ppt-template -a codearts-agent` |
| **Cursor / Copilot / Gemini CLI 等** | 克隆到项目中（例如 `.agents/skills/huawei-ppt-template`），在规则文件、`AGENTS.md` 或 `GEMINI.md` 中加一句：*“制作幻灯片时，按照 .agents/skills/huawei-ppt-template/SKILL.md 执行。”* |

## 怎么用效果最好

告诉 Agent 受众、内容、语言和形式。

> 用 huawei-ppt-template 技能做一页中文专项汇报：「智算专项：沿着三条路径突破」。用矩阵版式，行为场景 / 目标客户 / 突破路径 / 竞争力，三列场景。内容如下：……

> 用 huawei-ppt-template 技能为银行 CIO 做 12 页中文汇报：「18 个月完成信用卡系统上云」。结构：为什么现在做 → 平台方案 → 实施路径 → 下一步。用方案总览页、AI Agent 的中心辐射图、带指标的时间线。数据见下方备注。渲染后修正所有警告。

建议：

1. **一页一个观点。** 标题写结论（`智算专项：沿着三条路径突破`），不要只写主题。
2. **知道版式就直接说**：矩阵、中心辐射、阶梯、世界地图、方案总览。[内容指南](references/content-guide.md)列出了内容和版式的对应关系。
3. **给真实数据，或让 Agent 先查证**。来源写在演讲者备注里，不显示在页面上。
4. **进展、交付或对比类内容，可以要求做成评审表**：“做成评审表，底部写明需要的决策。”
5. **先看渲染图再改**，按页码提修改意见：“第 6 页拆成两页。”
6. **任何一份 PPT 都可以去 AI 味**：说“对这份 PPT 做 unslop”，Agent 会检查并修改。
7. **保留构建脚本。** Agent 会为每份 PPT 写一个简短的 Python 文件，改文字后重新生成即可。

## 在 Python 中使用

```python
import sys; sys.path.insert(0, "huawei-ppt-template/scripts")
from hwppt import Deck

d = Deck()
s = d.add("cover"); s.set("title", "区域云迁移与智算专项汇报"); s.subtitle("区域业务部 · 2027 年 1 月")
d.add("divider").title("迁移上云专项")
s = d.blank("沿着三条路径突破，探索算力高价值场景", prefix="智算专项")
s.matrix(rows_=["场景", "目标客户", {"label": "突破路径", "numbered": True}, "竞争力"],
         columns_=[{"title": "场景一：智能体", "cells": [["……"], {"lead": "客户甲", "body": "……"}, ["……"], ["……"]]}])
s.source("来源：……")                               # 写入演讲者备注，不显示在页面上
d.add("closing")
d.save("deck.pptx")
```

如果不需要华为 Logo 和图片，可以使用中性模板：`Deck(library="huawei-ppt-template/assets")`。页脚为 "Huawei Confidential"，可用 `d.set_footer("Internal use only")` 修改。

更多示例见 [`examples/`](examples)。其他有用的文件：
- [`SKILL.md`](SKILL.md)：完整流程、所有排版方法和语言规则。
- [`assets/library/patterns.md`](assets/library/patterns.md)：60 个版式及各自的适用场景。
- [`scripts/build.py`](scripts/build.py)：用 JSON 描述 PPT 内容，代替写 Python。

| 命令 | 作用 |
|---|---|
| `python scripts/render.py deck.pptx` | 生成逐页预览图和总览图 |
| `python scripts/audit.py deck.pptx --strict` | 审查保存后的文件：文字是否放得下、重叠、页脚区、措辞和设计 |
| `python scripts/build.py examples/review.json review.pptx` | 用 JSON 生成评审表 |
| `python scripts/powerpoint_qa.py deck.pptx preview` | 仅 Windows：在 PowerPoint 中渲染并检查文字 |
| `python scripts/inspect_pattern.py [id]` | 列出版式，或查看某个版式的文字位 |
| `python scripts/import_library.py ...` | 把其他模板转换成版式库 |

## 目录结构

```
SKILL.md          技能说明（Agent 读这个文件）
AGENTS.md         给编程 Agent 的简要说明
assets/library/   华为母版、封面、章节页、致谢页、60 个版式、图标
assets/           中性模板、线性图标、国旗、世界地图
scripts/          引擎（hwppt.py）、构建、渲染、检查、导入
references/       设计规范、内容指南、版式、文字位、unslop
examples/         一份英文 PPT 和一组中文专项页
docs/             README 预览图
tools/            生成中性模板、图标、地图和技能 ZIP 的脚本
```

## 许可与致谢

代码采用 [MIT 许可证](LICENSE)。线性图标来自 [Lucide](https://lucide.dev)（ISC），国旗来自 [flag-icons](https://github.com/lipis/flag-icons)（MIT），地图数据来自 [Natural Earth](https://www.naturalearthdata.com)。unslop 方法改编自 Damir Sokolovsky（[@heydamir](https://x.com/heydamir)）的 **unslop**，CC BY 4.0。详见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
