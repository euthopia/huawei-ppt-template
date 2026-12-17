"""Chinese example: two dense 专项 slides (solution overview + matrix) inside a short deck.

    python examples/demo_chinese.py [out.pptx]

Shows the Chinese conventions: red bold title prefix (专项名：结论), keyword lead-ins
(关键词：说明), labels that never split a Chinese word, and the matrix recipe.
All companies, products and figures are fictional (星海云, 客户甲/乙/丙).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from hwppt import Deck  # noqa: E402

out = sys.argv[1] if len(sys.argv) > 1 else "demo_chinese.pptx"
d = Deck()

s = d.add("cover")
s.set("title", "区域云迁移与智算专项汇报")
s.subtitle("星海云 · 区域业务部 · 2027 年 1 月")

s = d.blank("议程")
s.agenda([
    {"title": "迁移上云专项", "body": "三家客户平稳、合规、成本可控地迁移"},
    {"title": "智算专项", "body": "三条路径突破高价值算力场景"},
    {"title": "下一步计划", "body": "资源、节奏与决策事项"},
])

# 1 Migration: solution overview --------------------------------------------------
s = d.blank("依托本地主权云，助力客户甲、乙、丙平稳合规上云", prefix="迁移上云专项")
s.solution_overview(
    scenarios=[
        {"title": "客户共性痛点", "lines": ["成本不可控：价格随汇率波动，出口流量费高",
                                      "数据主权：由境外厂商运营，数据管辖权存在顾虑",
                                      "平台绑定：数据库、容器、身份服务依赖重"]},
        {"title": "本地主权云优势", "lines": ["主权云：本地运营，数据处理与治理均在境内",
                                       "成本优势：本币计价，且免出口流量费",
                                       "全栈服务：80+ 云服务覆盖 IaaS / PaaS"]},
    ],
    banner="迁移场景 · 能力 · 工具",
    flow=["主机平迁", "数据无损", "应用平滑迁移", "业务不中断"],
    capabilities=[
        {"title": "主机迁移", "subtitle": "迁至云主机",
         "bullets": ["块级 / 文件级迁移，源端业务不停机", "增量同步，缩短割接时间"], "tiles": ["主机迁移服务", "迁移中心"]},
        {"title": "数据库迁移", "subtitle": "迁至云数据库",
         "bullets": ["全量 + 增量实时同步", "迁移后数据一致性校验"], "tiles": ["数据复制服务", "语法转换"]},
        {"title": "容器迁移", "subtitle": "迁至容器引擎",
         "bullets": ["源集群资源采集与评估", "镜像、配置、存储卷整体迁移"], "tiles": ["容器引擎", "镜像仓库"]},
        {"title": "存储与保障", "subtitle": "海量对象迁移",
         "bullets": ["海量对象数据在线迁移", "双云并行运行与回退预案"], "tiles": ["对象迁移", "数据集成"]},
    ],
    base="星海云区域底座：本地主权云（3 个可用区）",
    highlights=[
        {"heading": "平台解耦难", "sub": "数据库、容器需映射",
         "body": ["评估并转换 SQL 语法", "输出服务对标清单", "[[先迁无状态应用，再迁数据库]]"]},
        {"heading": "割接窗口短", "sub": "核心业务停机容忍度低",
         "body": ["增量同步缩短割接", "割接前完成数据一致性校验", "[[每个系统都有回退预案]]"]},
        {"heading": "合同周期不一", "sub": "原有订阅到期不同",
         "body": ["按合同到期节奏分批迁移", "优先迁移即将续约的订阅", "并行期控制在一个账期内"]},
        {"heading": "运维技能转换", "sub": "团队熟悉原平台运维",
         "body": ["本地联合培训", "迁移期驻场技术支持", "[[运维手册新旧对照]]"]},
    ],
    highlights_title="迁移困难与应对")
s.source("来源：示例数据，公司与产品均为虚构")

# 2 AI compute: matrix -----------------------------------------------------------------
s = d.blank("沿着三条路径突破，探索算力与 Tokens 高价值消耗场景", prefix="智算专项")
s.matrix(
    rows_=["场景", "目标客户", {"label": "突破路径", "numbered": True}, "竞争力"],
    columns_=[
        {"title": "场景一：智能体", "tag": "AI 工厂", "step": "AI 应用落地", "cells": [
            ["以 AI 工厂形态，为政府部门及企业提供 AI 应用与算力租赁", "典型应用：政务问答、公文与知识检索"],
            {"lead": "客户甲 · 客户乙", "body": "延伸：中央部门、地方政府及国企"},
            ["以客户甲为标杆率先落地", "选 1–2 个高频政务场景做 PoC", "应用 + 算力打包按年租赁并复制"],
            ["企业级智能体平台，覆盖开发、部署到运营", "100+ 第三方大模型已完成适配"]]},
        {"title": "场景二：MaaS", "tag": "运营商合作", "step": "Tokens 规模消耗", "cells": [
            ["运营商自用，同时面向政企销售算力及 AI 云服务", "按 Tokens 计费，首推智能问答、AI 编码"],
            {"lead": "客户丙", "body": "延伸：经运营商渠道覆盖政企与中小企业"},
            ["运营商内部场景先用，形成样板", "联合推出 Tokens 套餐", "借助渠道规模转售"],
            ["基于超节点集群的 Token 服务", "依托本地主权云交付"]]},
        {"title": "场景三：弹性算力", "tag": "互联网 + 金融", "step": "闲时算力变现", "cells": [
            ["面向互联网与金融科技，消耗夜间闲时算力", "代码扫描、单元测试、错峰内容生成"],
            {"lead": "互联网平台 · 中小企业", "body": "延伸：金融科技企业"},
            ["梳理可离线、可批量的 AI 任务", "以夜间错峰价格方案切入", "扩展到在线推理与模型训练"],
            ["支持“日推夜训”，训推算力灵活分配", "按需弹性，适合离线批量任务"]]},
    ],
    base="星海云 AI 全栈底座：超节点集群 · 模型开发平台 · MaaS")
s.source("来源：示例数据，客户与路径均为虚构")

d.add("closing").set("title", "谢谢").subtitle("下一步：两周内确认三家客户的迁移批次")
for n, p, m in d.check():
    print(f"slide {n} [{p}] {m}")
d.save(out)
print("saved", out)
