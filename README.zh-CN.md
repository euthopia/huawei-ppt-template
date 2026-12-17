# 华为PPT生成器 (Huawei PPT Builder)

[English](README.md) · **中文**

**用 AI Agent 制作可编辑的华为风格 PowerPoint，支持中文和英文。** 适用于产品介绍、方案总览、汇报与专项页、一页纸和客户方案。

![模板页：封面、章节页、内容页和致谢页](docs/template-preview.jpg)

## 能做什么

- **原生可编辑的 .pptx**：真实的文本框、形状和图表，套用华为母版，保留原版封面、章节页、页脚、页码、Logo 和致谢页。
- **高密度评审表**：`d.review(...)` 把逐条证据生成原生可编辑的表格，带结论行和决策栏。行高按内容测量，内容较多时自动续页并重复表头。
- **60 个版式和 20 多个自动排版方法**：方案总览、行列矩阵、中心辐射、半圆、战略屋、阶梯、世界地图、时间线、流程、指标、卡片、表格和原生图表。每段文字都会测量尺寸，不会溢出或重叠。
- **中英文都排得好**：中文用微软雅黑，标签不会把一个词拆到两行，避免孤字，标题可用红色加粗前缀（`专项名：结论`），全角标点。
- **质量检查**：对保存后的文件做审查（文本框和表格单元格是否放得下、重叠、页脚区、越界、措辞，以及**留白检查**：卡片或面板内部的大块空白、页面内容在页脚之上过早结束、内容块之间的空白带；以及**内容充实度**：内容单薄的页面和卡片、重复的句子，并要求先检索可靠信息再补充），以及 **unslop** 检查，找出“AI 味”的设计和文案：空洞的夸张词、表情符号、占位数字、无来源的数据、红色过多、字号不统一。
- **图标**：171 个华为图标（行业、产品、芯片、国旗，使用 `hw:` 前缀），另有 172 个线性图标和 75 个圆形国旗。
- **适用于各种 Agent**：一个文件夹，包含 `SKILL.md`、Python 脚本和素材，可用于 Claude Code、Claude 应用、Codex、CodeArts Agent、Cursor、Copilot、Gemini CLI 等。

## 安装

### 下载发布版本（最快）

打开[最新发布版本](https://github.com/euthopia/huawei-ppt-template/releases/latest)，下载适合你工具的文件。文件名中的数字就是版本号。

| 文件 | 用途 |
|---|---|
| `huawei-ppt-builder-vX.Y.Z.zip` | 适用于各类 AI 助手（ChatGPT、Gemini、Copilot、Codex、Cursor、Trae、CodeArts Agent、Claude Code）。可直接上传到技能或对话页面（`SKILL.md` 位于压缩包根目录），也可以在工具的技能目录中新建 `huawei-ppt-builder` 文件夹并解压到其中。步骤和第一句提示词见 [START-HERE.md](START-HERE.md)。 |
| `huawei-ppt-builder-vX.Y.Z.skill` | Claude 应用。在 **Settings → Capabilities → Skills** 上传。 |
| `SKILL.md` | 只有说明文字，可粘贴到 Custom GPT、Gem 或 Project 的指令框。没有模板和脚本，能用 zip 时请用 zip。 |

旧版本保留在[发布页面](https://github.com/euthopia/huawei-ppt-template/releases)。想知道已安装的版本，打开技能目录中的 `VERSION` 文件即可。

### 或从源码安装

需要 **Python 3.9+** 和三个包。下面一条命令会检查环境并安装缺少的包（引擎首次使用时也会自动安装）：

```bash
python scripts/setup_check.py            # 或：pip install python-pptx lxml pillow
python scripts/setup_check.py --render   # 可选：安装 LibreOffice + poppler 用于预览
```

LibreOffice 和 poppler 为可选项，安装后 Agent 可以渲染预览图并逐页检查。没有它们时，构建检查和 `audit.py` 仍会检查溢出、重叠、留白和内容是否单薄。

| 工具 | 安装方法 |
|---|---|
| **Claude Code** | `git clone https://github.com/euthopia/huawei-ppt-template ~/.claude/skills/huawei-ppt-builder` |
| **Claude 应用**（桌面版 / claude.ai） | 从[最新发布版本](https://github.com/euthopia/huawei-ppt-template/releases/latest)下载 `huawei-ppt-builder-vX.Y.Z.skill`，或运行 `python tools/package_skill.py --claude` 使用 `dist/` 中的文件，然后在 **Settings → Capabilities → Skills** 上传。（Claude 应用的技能最多 200 个文件且不能包含 .zip，此命令会把图标打包成拼图图片。） |
| **Codex** | `git clone https://github.com/euthopia/huawei-ppt-template ~/.agents/skills/huawei-ppt-builder`，重启 Codex 后输入 `$huawei-ppt-builder` |
| **CodeArts Agent** | `git clone https://github.com/euthopia/huawei-ppt-template ~/.codeartsdoer/skills/huawei-ppt-builder`，或 `npx skills add euthopia/huawei-ppt-template -a codearts-agent` |
| **Cursor / Copilot / Gemini CLI 等** | 克隆到项目中（例如 `.agents/skills/huawei-ppt-builder`），在规则文件、`AGENTS.md` 或 `GEMINI.md` 中加一句：*“制作幻灯片时，按照 .agents/skills/huawei-ppt-builder/SKILL.md 执行。”* |

## 怎么用效果最好

告诉 Agent 受众、内容、语言和形式。

> 用 huawei-ppt-builder 技能做一页中文专项汇报：「智算专项：沿着三条路径突破」。用矩阵版式，行为场景 / 目标客户 / 突破路径 / 竞争力，三列场景。内容如下：……

> 用 huawei-ppt-builder 技能为银行 CIO 做 12 页中文汇报：「18 个月完成信用卡系统上云」。结构：为什么现在做 → 平台方案 → 实施路径 → 下一步。用方案总览页、AI Agent 的中心辐射图、带指标的时间线。数据见下方备注。渲染后修正所有警告。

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
import sys; sys.path.insert(0, "huawei-ppt-builder/scripts")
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

如果不需要华为 Logo 和图片，可以使用中性模板：`Deck(library="huawei-ppt-builder/assets")`。页脚为 "Huawei Confidential"，可用 `d.set_footer("Internal use only")` 修改。

更多示例见 [`examples/`](examples)。其他有用的文件：
- [`SKILL.md`](SKILL.md)：完整流程、所有排版方法和语言规则。
- [`assets/library/patterns.md`](assets/library/patterns.md)：60 个版式及各自的适用场景。
- [`scripts/build.py`](scripts/build.py)：用 JSON 描述 PPT 内容，代替写 Python。

| 命令 | 作用 |
|---|---|
| `python scripts/render.py deck.pptx` | 生成逐页预览图和总览图 |
| `python scripts/audit.py deck.pptx --strict` | 审查保存后的文件：文字是否放得下、重叠、页脚区、留白、措辞和设计 |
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

## 版本与更新

版本号采用 **主版本.次版本.修订号**（[语义化版本](https://semver.org/lang/zh-CN/)）。每次改动都记录在 [CHANGELOG.md](CHANGELOG.md)。

| 部分 | 何时变化 | 已有脚本 |
|---|---|---|
| **主版本**（2.0.0） | 函数、配方或槽位被改名或删除 | 可能需要修改，请先看更新日志 |
| **次版本**（1.1.0） | 新增配方、版式、图标或检查项 | 继续可用 |
| **修订号**（1.0.1） | 修复排版、文字适配或措辞 | 继续可用 |

**如何更新：**

- **用 `git clone` 安装的：**在技能目录运行 `git pull`。
- **用 zip 安装的：**下载新的 zip，清空旧的 `huawei-ppt-builder` 文件夹，再把新版本解压到其中。
- **Claude 应用：**下载新的 `.skill` 文件重新上传，会替换旧版本。

想收到新版本通知，可在 GitHub 页面顶部点击 **Watch → Custom → Releases**。

### 发布新版本（维护者）

1. 修改 `VERSION` 和 `SKILL.md` 中的 `metadata.version`（例如改为 `1.2.0`），并在 `CHANGELOG.md` 顶部新增一节。
2. 提交并推送到 `main`。
3. 在 GitHub 打开 **Releases → Draft a new release**，新建标签 `v1.2.0`（字母 v 加上与 `VERSION` 相同的数字），把更新日志粘贴为说明，点击 **Publish release**。

随后 **Release downloads** 工作流会自动构建 `huawei-ppt-builder-v1.2.0.zip`、`.skill` 文件和 `SKILL.md`，测试通过后在几分钟内附加到该版本。如果 `VERSION` 与标签不一致，工作流会停止并提示。要为已有版本重新生成文件，可在 **Actions → Release downloads → Run workflow** 中输入标签手动运行。

