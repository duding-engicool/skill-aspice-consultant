#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ASPICE 评估准备与过程改进报告生成器
读入结构化结果 JSON，生成 MD 文档 + 网页版 HTML（双版）。主色 #C8102E。

用法：
  python build_report.py --input result.json --md-out report.md --html-out report.html
  python build_report.py --demo            # 使用内置小样本，输出 demo_aspice.md / demo_aspice.html

输入 JSON 结构：
{
  "project": "项目名",
  "assessment_type": "客户审核准备（自评）",
  "target_level": "L2",
  "assessor": "评估负责人",
  "summary": "整体结论摘要",
  "processes": [
    {
      "id": "SWE.1",
      "name": "软件需求分析",
      "current_level": "L1",
      "target_level": "L2",
      "attributes": [
        {"pa": "PA 1.1", "rating": "F", "evidence": "需求追溯矩阵、评审记录"},
        {"pa": "PA 2.1", "rating": "P", "evidence": "部分里程碑计划"}
      ],
      "gap": "PA 2.1 执行管理证据不足",
      "improvement": "建立迭代计划与测量记录"
    }
  ],
  "roadmap": [
    {"phase": "第一阶段", "action": "补强 SUP.8 PA2.x", "owner": "待企业补充", "due": "待企业补充"}
  ]
}
"""
import argparse
import json
import sys
import html
from datetime import datetime

PRIMARY = "#C8102E"

# NPLF 评级配色
RATING_COLOR = {
    "N": "#64748b",  # 未达成
    "P": "#ea580c",  # 部分达成
    "L": "#2563eb",  # 大部分达成
    "F": "#16a34a",  # 完全达成
}
RATING_LABEL = {
    "N": "N 未达成",
    "P": "P 部分达成",
    "L": "L 大部分达成",
    "F": "F 完全达成",
}


def esc(s):
    return html.escape(str(s), quote=True)


def load_result(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def build_md(r):
    L = []
    L.append("# ASPICE 评估准备与过程改进报告\n")
    L.append("## 一、评估概述\n")
    L.append(f"- 评估项目：{r.get('project','')}")
    L.append(f"- 评估类型：{r.get('assessment_type','')}")
    L.append(f"- 目标能力等级：{r.get('target_level','')}")
    L.append(f"- 评估负责人：{r.get('assessor','') or '待企业补充'}")
    L.append("")
    L.append("## 二、整体结论\n")
    L.append(r.get("summary", "（待企业补充）"))
    L.append("")
    L.append("## 三、过程域评估明细\n")
    for p in r.get("processes", []) or []:
        L.append(f"### {p.get('id','')} {p.get('name','')}\n")
        L.append(f"- 现状等级：{p.get('current_level','待企业补充')} ｜ 目标等级：{p.get('target_level','待企业补充')}")
        L.append("- 过程属性（PA）达成度：")
        for a in p.get("attributes", []) or []:
            L.append(f"  - {a.get('pa','')}：{RATING_LABEL.get(a.get('rating',''), a.get('rating',''))} 〔证据：{a.get('evidence','待企业补充')}〕")
        L.append(f"- 主要差距：{p.get('gap','待企业补充')}")
        L.append(f"- 改进方向：{p.get('improvement','待企业补充')}")
        L.append("")
    L.append("## 四、过程改进路线\n")
    L.append("| 阶段 | 改进活动 | 责任人 | 计划时间 |")
    L.append("|------|----------|--------|----------|")
    for m in r.get("roadmap", []) or []:
        L.append(f"| {m.get('phase','')} | {m.get('action','')} | {m.get('owner','待企业补充')} | {m.get('due','待企业补充')} |")
    L.append("")
    L.append(f"> 报告生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')} ｜ 主色 {PRIMARY}")
    return "\n".join(L)


CSS = """
:root{--primary:#C8102E;--bg:#f8fafc;--card:#ffffff;--ink:#1e293b;--muted:#64748b;--line:#e2e8f0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,"Segoe UI",Roboto,"PingFang SC","Microsoft YaHei",sans-serif;
  background:var(--bg);color:var(--ink);line-height:1.7;padding:32px}
.wrap{max-width:1080px;margin:0 auto}
header{text-align:center;padding:28px 0 18px;border-bottom:3px solid var(--primary);margin-bottom:28px}
header h1{font-size:28px;letter-spacing:1px;color:var(--primary)}
header .meta{color:var(--muted);font-size:14px;margin-top:10px}
.sec{background:var(--card);border-radius:14px;padding:24px;box-shadow:0 4px 16px rgba(0,0,0,.06);margin-bottom:28px}
.sec h2{font-size:21px;margin-bottom:16px;border-left:5px solid var(--primary);padding-left:12px}
.pcard{border:1px solid var(--line);border-radius:10px;padding:16px;margin-bottom:16px}
.pcard h3{font-size:17px;margin-bottom:8px;color:var(--primary)}
.lv{font-size:13px;color:var(--muted);margin-bottom:10px}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{border:1px solid var(--line);padding:8px 10px;text-align:left}
th{background:#fef2f2;color:var(--primary)}
.badge{display:inline-block;color:#fff;border-radius:6px;padding:1px 8px;font-size:12px;font-weight:700}
.roadmap{width:100%;border-collapse:collapse;font-size:14px}
.roadmap th{background:var(--primary);color:#fff}
footer{text-align:center;color:var(--muted);font-size:12px;margin-top:20px}
"""


def build_html(r):
    procs = r.get("processes", []) or []
    cards = []
    for p in procs:
        rows = []
        for a in p.get("attributes", []) or []:
            rt = a.get("rating", "")
            color = RATING_COLOR.get(rt, "#64748b")
            badge = f'<span class="badge" style="background:{color}">{esc(RATING_LABEL.get(rt, rt))}</span>'
            rows.append(f"<tr><td>{esc(a.get('pa',''))}</td><td>{badge}</td><td>{esc(a.get('evidence','待企业补充'))}</td></tr>")
        if not rows:
            rows.append('<tr><td colspan="3" style="color:#64748b">（无属性数据，待企业补充）</td></tr>')
        attr_html = ("<table><tr><th>过程属性</th><th>评级</th><th>客观证据</th></tr>"
                     + "".join(rows) + "</table>")
        cards.append(
            f'<div class="pcard"><h3>{esc(p.get("id",""))} {esc(p.get("name",""))}</h3>'
            f'<div class="lv">现状等级：{esc(p.get("current_level","待企业补充"))} ｜ '
            f'目标等级：{esc(p.get("target_level","待企业补充"))}</div>'
            f'{attr_html}'
            f'<p style="margin-top:10px"><b>差距：</b>{esc(p.get("gap","待企业补充"))}</p>'
            f'<p><b>改进方向：</b>{esc(p.get("improvement","待企业补充"))}</p></div>'
        )
    procs_html = "".join(cards) if cards else '<p style="color:#64748b">（暂无过程域数据，待企业补充）</p>'

    roadmap = r.get("roadmap", []) or []
    rrows = []
    for m in roadmap:
        rrows.append(f"<tr><td>{esc(m.get('phase',''))}</td><td>{esc(m.get('action',''))}</td>"
                     f"<td>{esc(m.get('owner','待企业补充'))}</td><td>{esc(m.get('due','待企业补充'))}</td></tr>")
    if not rrows:
        rrows.append('<tr><td colspan="4" style="color:#64748b">（暂无改进路线，待企业补充）</td></tr>')
    roadmap_html = ("<table class='roadmap'><tr><th>阶段</th><th>改进活动</th><th>责任人</th><th>计划时间</th></tr>"
                    + "".join(rrows) + "</table>")

    assessor = esc(r.get("assessor", "") or "待企业补充")
    return (
        "<!DOCTYPE html><html lang='zh-CN'><head><meta charset='utf-8'>"
        "<meta name='viewport' content='width=device-width,initial-scale=1'>"
        f"<title>ASPICE 评估报告 · {esc(r.get('project',''))}</title>"
        f"<style>{CSS}</style></head><body><div class='wrap'>"
        "<header><h1>ASPICE 评估准备与过程改进报告</h1>"
        f"<div class='meta'>项目：{esc(r.get('project',''))} ｜ 类型：{esc(r.get('assessment_type',''))} ｜ "
        f"目标等级：{esc(r.get('target_level',''))} ｜ 负责人：{assessor}</div></header>"
        "<section class='sec'><h2>整体结论</h2>"
        f"<p>{esc(r.get('summary','（待企业补充）'))}</p></section>"
        "<section class='sec'><h2>过程域评估明细</h2>" + procs_html + "</section>"
        "<section class='sec'><h2>过程改进路线</h2>" + roadmap_html + "</section>"
        f"<footer>本报告由 ASPICE 评估准备与过程改进顾问生成 · {datetime.now().strftime('%Y-%m-%d %H:%M')} · 主色 {PRIMARY}</footer>"
        "</div></body></html>"
    )


# 内置小样本（演示用，不替代企业真实评估）
SAMPLE = {
    "project": "示例项目：车载域控制器基础软件（演示样本）",
    "assessment_type": "客户审核准备（自评）",
    "target_level": "L2",
    "assessor": "待企业补充",
    "summary": "整体处于 L1~L2 之间：SWE 软件工程链较完整，SUP 支持过程与 MAN 管理过程偏弱，需补强 PA 2.x 执行管理与工作产品管理证据。",
    "processes": [
        {
            "id": "SWE.1", "name": "软件需求分析", "current_level": "L1", "target_level": "L2",
            "attributes": [
                {"pa": "PA 1.1", "rating": "F", "evidence": "需求追溯矩阵、需求评审记录"},
                {"pa": "PA 2.1", "rating": "P", "evidence": "部分迭代计划，缺系统测量记录"},
                {"pa": "PA 2.2", "rating": "L", "evidence": "需求规格已基线化管理"}
            ],
            "gap": "PA 2.1 执行管理证据不足，迭代测量记录缺失",
            "improvement": "建立迭代计划与过程测量记录模板"
        },
        {
            "id": "SWE.3", "name": "软件详细设计与单元实现", "current_level": "L1", "target_level": "L2",
            "attributes": [
                {"pa": "PA 1.1", "rating": "L", "evidence": "详细设计文档存在，单元实现完整"},
                {"pa": "PA 2.2", "rating": "P", "evidence": "部分工作产品版本管理不规范"}
            ],
            "gap": "PA 2.2 工作产品管理一致性不足",
            "improvement": "统一详细设计工作产品模板与版本规则"
        },
        {
            "id": "SUP.8", "name": "配置管理", "current_level": "L1", "target_level": "L2",
            "attributes": [
                {"pa": "PA 1.1", "rating": "L", "evidence": "使用版本库，但分支策略不统一"},
                {"pa": "PA 2.1", "rating": "N", "evidence": "无配置审计记录"}
            ],
            "gap": "PA 2.1 配置审计与发布管理缺失",
            "improvement": "建立配置审计与发布基线流程"
        },
        {
            "id": "MAN.1", "name": "项目管理", "current_level": "L1", "target_level": "L2",
            "attributes": [
                {"pa": "PA 1.1", "rating": "L", "evidence": "有项目计划与周报"},
                {"pa": "PA 2.1", "rating": "P", "evidence": "风险与里程碑测量不完整"}
            ],
            "gap": "PA 2.1 项目测量与风险监控不完整",
            "improvement": "补充里程碑测量与风险登记跟踪"
        }
    ],
    "roadmap": [
        {"phase": "第一阶段（1-2月）", "action": "补强 SUP.8 配置审计与发布基线", "owner": "待企业补充", "due": "待企业补充"},
        {"phase": "第二阶段（3-4月）", "action": "SWE.1/SWE.3 补 PA2.2 工作产品管理", "owner": "待企业补充", "due": "待企业补充"},
        {"phase": "第三阶段（5-6月）", "action": "MAN.1 建立项目测量与风险监控", "owner": "待企业补充", "due": "待企业补充"}
    ]
}


def main():
    ap = argparse.ArgumentParser(description="ASPICE 评估报告生成器")
    ap.add_argument("--input", help="结构化结果 JSON 路径")
    ap.add_argument("--md-out", default="demo_aspice.md", help="输出 MD 路径")
    ap.add_argument("--html-out", default="demo_aspice.html", help="输出 HTML 路径")
    ap.add_argument("--demo", action="store_true", help="使用内置小样本生成演示报告")
    args = ap.parse_args()

    if args.demo:
        r = SAMPLE
    elif args.input:
        try:
            r = load_result(args.input)
        except Exception as e:
            sys.stderr.write(f"读取输入失败：{e}\n")
            sys.exit(1)
    else:
        sys.stderr.write("请使用 --input <json> 或 --demo。\n")
        sys.exit(1)

    with open(args.md_out, "w", encoding="utf-8") as f:
        f.write(build_md(r))
    sys.stderr.write(f"MD 已生成：{args.md_out}\n")
    with open(args.html_out, "w", encoding="utf-8") as f:
        f.write(build_html(r))
    sys.stderr.write(f"HTML 已生成：{args.html_out}\n")


if __name__ == "__main__":
    main()
