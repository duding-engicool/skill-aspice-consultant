# ASPICE 评估准备与过程改进顾问（aspice-consultant）

> 面向汽车软件质量 / 过程改进工程师的顾问式技能。辅助 ASPICE 评估准备与过程改进，覆盖 SWE / SUP / SYS / MAN 等过程域与能力等级 L0–L3，基于用户客观证据做差距分析与改进路线，输出**纯文字版(.txt) + Markdown(.md)** 报告（不含网页）。

## 适用角色

- 汽车软件质量工程师、过程改进工程师（Process Engineer / SPICE Coordinator）
- 研发质量经理、项目质量负责人

## 核心能力

1. 梳理评估范围：目标过程域集合与期望能力等级（L0–L3），并强制确认 ASPICE 版本（3.1/4.0）。
2. 按过程属性（PA）逐项做 NPLF 评级并归集客观证据（证据由用户提供，不代判）。
3. 识别差距与风险，制定过程改进路线（活动 / 责任人 / 里程碑 / 证据）。
4. 一键产出报告：`ASPICE评估准备报告_YYYYMMDD.txt` 与 `.md`。

## 目录结构

```
aspice-consultant/
├── SKILL.md                # 技能定义（10 节规范）
├── README.md               # 本文件
├── references/             # 防幻觉知识骨架（过程域 BP/WP、PA/NPLF、评估流程、版本差异）
│   ├── aspice_process_landscape.md
│   ├── aspice_pa_nplf.md
│   ├── aspice_assessment_flow.md
│   └── aspice_3_1_vs_4_0.md
└── scripts/
    └── build_report.py     # txt+md 报告生成器（含内置小样本）
```

## 快速使用

```bash
# 1) 用内置演示样本生成 txt+md 报告
python scripts/build_report.py --demo --out-dir ./out

# 2) 用企业真实数据生成（将结果保存为 result.json）
python scripts/build_report.py --input result.json --out-dir ./out

# 3) 仅生成 Markdown
python scripts/build_report.py --demo --format md --out-dir ./out
```

## 输入 JSON 关键字段

| 字段 | 说明 |
|------|------|
| `project` | 评估项目名称 |
| `aspice_version` | 采用的 ASPICE 版本（3.1 / 4.0 / 其他） |
| `assessment_type` | 自评 / 客户审核准备 / 第三方准备 |
| `target_level` | 目标能力等级（如 L2） |
| `processes[]` | 各过程域的 PA 评级与证据 |
| `roadmap[]` | 过程改进路线（阶段 / 活动 / 责任人 / 时间） |

## 防幻觉声明（重要）

- 所有 ASPICE 过程域 BP/WP、PA 定义、NPLF 尺度均以 `references/` 下**公开整理的速查骨架**为锚点，**非官方文档**，不替代 intacs/VDA 官方 PAM。
- 正式评估须以企业持有的官方 PAM 版本为准；如与官方冲突，以官方为准。
- 不编造评级结论；所有能力等级判定须基于用户提供的客观证据，缺失标注「待企业补充」。
- 本技能不代判任何 PA 评级，不输出官方认证结论。

## 配套 / 区别

- 关联：`apqp-project-manager`（项目阶段锚点）、`auditor-qualification`（评估员能力）。
- 区别：本技能做"过程能力评估与改进"，不做测量系统分析（见 `measurement-uncertainty`、MSA 分析）。
