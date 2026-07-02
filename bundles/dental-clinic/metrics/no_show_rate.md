---
type: Metric
title: No Show Rate
description: 预约爽约率定义，用于评估预约提醒、排班质量和患者体验。
resource: urn:dental-kb:metric:no-show-rate
tags: [metric, appointment, scheduling, operations]
timestamp: 2026-07-02T00:00:00Z
owner: data_ops
clinical_review_required: false
---

# Definition

爽约率衡量患者未提前取消且未按预约到诊的比例。

# Formula

```text
no_show_rate =
  no_show_appointments / scheduled_appointments
```

# Data Source

使用 [Appointment](/data/appointment.md) 中的 `appointment_status` 字段。

# Recommended Breakdowns

| Breakdown | Why |
|---|---|
| source_channel | 判断不同获客渠道的预约质量。 |
| service_requested | 判断服务类型是否影响爽约。 |
| day_of_week | 调整排班和提醒策略。 |
| first_visit_vs_returning | 新患者和老患者通常行为不同。 |

# Operational Actions

- 对高风险时段增加提醒频率。
- 对新患者发送到院准备信息，链接 [New Patient Triage](/pathways/new_patient_triage.md)。
- 对急症预约保留更灵活的候补机制，链接 [Dental Emergency](/pathways/dental_emergency.md)。
