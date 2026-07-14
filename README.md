# ASPICE 评估准备与过程改进顾问（aspice-consultant）

> 面向汽车软件质量 / 过程改进工程师的混合式双版技能。辅助 ASPICE 评估准备与过程改进，覆盖 SWE / SUP / SYS / MAN 等过程域与能力等级 L0–L3，输出评估报告与改进路线（Markdown + HTML 双版）。

## 适用角色

- 汽车软件质量工程师、过程改进工程师（Process Engineer / SPICE Coordinator）
- 研发质量经理、项目质量负责人

## 核心能力

1. 梳理评估范围：目标过程域集合与期望能力等级（L0–L3）。
2. 按过程属性（PA）逐项做 NPLF 评级并归集客观证据。
3. 识别差距与风险，制定过程改进路线（活动 / 责任人 / 里程碑 / 证据）。
4. 一键产出双版本报告：`ASPICE评估报告.md` 与 `ASPICE评估报告.html`（主色 #C8102E）。

## 目录结构

```
aspice-consultant/
├── SKILL.md                # 技能定义（10 节规范）
├── README.md               # 本文件
├── references/             # 领域知识补充（待企业补充）
└── scripts/
    └── build_report.py     # 双版报告生成器（含内置小样本）
```

## 快速使用

```bash
# 1) 用内置演示样本生成双版报告
python scripts/build_report.py --demo

# 2) 用企业真实数据生成（将结果保存为 result.json）
python scripts/build_report.py --input result.json \
    --md-out ASPICE评估报告.md --html-out ASPICE评估报告.html
```

## 输入 JSON 关键字段

| 字段 | 说明 |
|------|------|
| `project` | 评估项目名称 |
| `assessment_type` | 自评 / 客户审核准备 / 第三方准备 |
| `target_level` | 目标能力等级（如 L2） |
| `processes[]` | 各过程域的 PA 评级与证据 |
| `roadmap[]` | 过程改进路线（阶段 / 活动 / 责任人 / 时间） |

## 防幻觉声明

- 不编造评级结论；所有能力等级判定须基于用户提供的客观证据，缺失标注「待企业补充」。
- 过程域编号与 PA 映射以 ASPICE 3.1 主流版本为准；若企业采用 4.0，请以企业版 PRM/PAM 为准。

## 配套 / 区别

- 关联：`apqp-project-manager`（项目阶段锚点）、`auditor-qualification`（评估员能力）。
- 区别：本技能做"过程能力评估与改进"，不做测量系统分析（见 `measurement-uncertainty`、MSA 分析）。
