#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ASPICE 评估准备与过程改进报告生成器
读入结构化结果 JSON，生成 纯文字版(.txt) + Markdown(.md) 双件（无网页版）。

用法：
  python build_report.py --input result.json --out-dir ./out
  python build_report.py --demo --out-dir ./out            # 使用内置小样本
  python build_report.py --demo --format md                # 仅生成 md

输入 JSON 结构：
{
  "project": "项目名",
  "assessment_type": "客户审核准备（自评）",
  "aspice_version": "3.1",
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
import os
import sys
from datetime import datetime

RATING_LABEL = {
    "N": "N 未达成",
    "P": "P 部分达成",
    "L": "L 大部分达成",
    "F": "F 完全达成",
}


def load_result(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _rating(rating):
    return RATING_LABEL.get(rating, rating or "待企业补充")


def build_md(r):
    L = []
    L.append("# ASPICE 评估准备与过程改进报告\n")
    L.append("## 一、评估概述\n")
    L.append(f"- 评估项目：{r.get('project','')}")
    L.append(f"- 采用 ASPICE 版本：{r.get('aspice_version','待企业补充')}")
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
            L.append(f"  - {a.get('pa','')}：{_rating(a.get('rating',''))} 〔证据：{a.get('evidence','待企业补充')}〕")
        L.append(f"- 主要差距：{p.get('gap','待企业补充')}")
        L.append(f"- 改进方向：{p.get('improvement','待企业补充')}")
        L.append("")
    L.append("## 四、过程改进路线\n")
    L.append("| 阶段 | 改进活动 | 责任人 | 计划时间 |")
    L.append("|------|----------|--------|----------|")
    for m in r.get("roadmap", []) or []:
        L.append(f"| {m.get('phase','')} | {m.get('action','')} | {m.get('owner','待企业补充')} | {m.get('due','待企业补充')} |")
    L.append("")
    L.append("> 本报告为评估准备/自评用途，非官方认证结论；所有评级基于企业自述证据，缺失项标注「待企业补充」。生成时间：" + datetime.now().strftime('%Y-%m-%d %H:%M'))
    return "\n".join(L)


def build_txt(r):
    """纯文字版：用 = / - 分隔线对齐 MD 结构，便于打印与递交。"""
    lines = []
    A = lines.append
    A("=" * 64)
    A("ASPICE 评估准备与过程改进报告")
    A("=" * 64)
    A("")
    A("一、评估概述")
    A("-" * 64)
    A(f"评估项目：{r.get('project','')}")
    A(f"采用 ASPICE 版本：{r.get('aspice_version','待企业补充')}")
    A(f"评估类型：{r.get('assessment_type','')}")
    A(f"目标能力等级：{r.get('target_level','')}")
    A(f"评估负责人：{r.get('assessor','') or '待企业补充'}")
    A("")
    A("二、整体结论")
    A("-" * 64)
    A(r.get("summary", "（待企业补充）"))
    A("")
    A("三、过程域评估明细")
    A("-" * 64)
    for p in r.get("processes", []) or []:
        A(f"[{p.get('id','')}] {p.get('name','')}")
        A(f"  现状等级：{p.get('current_level','待企业补充')} ｜ 目标等级：{p.get('target_level','待企业补充')}")
        A("  过程属性（PA）达成度：")
        for a in p.get("attributes", []) or []:
            A(f"    - {a.get('pa','')}：{_rating(a.get('rating',''))} 〔证据：{a.get('evidence','待企业补充')}〕")
        A(f"  主要差距：{p.get('gap','待企业补充')}")
        A(f"  改进方向：{p.get('improvement','待企业补充')}")
        A("")
    A("四、过程改进路线")
    A("-" * 64)
    for m in r.get("roadmap", []) or []:
        A(f"  · 阶段：{m.get('phase','')}")
        A(f"    活动：{m.get('action','')}")
        A(f"    责任人：{m.get('owner','待企业补充')} ｜ 计划时间：{m.get('due','待企业补充')}")
    A("")
    A("-" * 64)
    A("说明：本报告为评估准备/自评用途，非官方认证结论；所有评级基于企业自述证据，缺失项标注「待企业补充」。")
    A(f"生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}")
    return "\n".join(lines)


# 内置小样本（演示用，不替代企业真实评估）
SAMPLE = {
    "project": "示例项目：车载域控制器基础软件（演示样本）",
    "aspice_version": "3.1",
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
    ap = argparse.ArgumentParser(description="ASPICE 评估准备报告生成器（txt+md）")
    ap.add_argument("--input", help="结构化结果 JSON 路径")
    ap.add_argument("--out-dir", default=os.getcwd(), help="输出目录（默认当前工作目录）")
    ap.add_argument("--format", choices=["txt", "md", "all"], default="all", help="输出格式，默认 all（txt+md）")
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

    out_dir = args.out_dir
    os.makedirs(out_dir, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d")
    base = f"ASPICE评估准备报告_{stamp}"

    if args.format in ("md", "all"):
        md_path = os.path.join(out_dir, base + ".md")
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(build_md(r))
        sys.stderr.write(f"MD 已生成：{md_path}\n")

    if args.format in ("txt", "all"):
        txt_path = os.path.join(out_dir, base + ".txt")
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write(build_txt(r))
        sys.stderr.write(f"TXT 已生成：{txt_path}\n")


if __name__ == "__main__":
    main()
