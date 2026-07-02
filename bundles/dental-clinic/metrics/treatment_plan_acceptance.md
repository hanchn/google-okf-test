---
type: Metric
title: Treatment Plan Acceptance Rate
description: 患者接受治疗计划的比例，用于评估沟通质量、服务匹配和复诊转化。
resource: urn:dental-kb:metric:treatment-plan-acceptance-rate
tags: [metric, treatment-plan, conversion, operations]
timestamp: 2026-07-02T00:00:00Z
owner: data_ops
clinical_review_required: false
---

# Definition

治疗计划接受率衡量在某个周期内，已提出治疗计划中被患者接受的比例。

# Formula

```text
treatment_plan_acceptance_rate =
  accepted_treatment_plans / proposed_treatment_plans
```

# Grain

| Field | Meaning |
|---|---|
| Time grain | 日、周、月 |
| Entity grain | treatment_plan_id |
| Data source | [Treatment Plan](/data/treatment_plan.md) |

# Inclusion

- `status` 为 `accepted`, `in_progress`, `completed` 的治疗计划计入分子。
- `status` 为 `proposed`, `accepted`, `declined`, `in_progress`, `completed` 的治疗计划计入分母。

# Exclusion

- 未完成检查、尚未形成方案的预约。
- 仅咨询、仅洁牙且无治疗计划的记录。
- 测试患者或内部演示数据。

# Operational Notes

指标下降不一定代表医生沟通问题，也可能来自价格、保险、患者风险偏好、预约供给或病例结构变化。分析时应同时查看 [No Show Rate](/metrics/no_show_rate.md) 和预约来源。
