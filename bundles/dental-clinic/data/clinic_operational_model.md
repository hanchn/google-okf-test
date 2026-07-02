---
type: Data Model
title: Clinic Operational Model
description: 牙科诊所运营数据的概念模型，用于连接患者、预约、治疗计划和指标。
resource: urn:dental-kb:data:clinic-operational-model
tags: [data-model, clinic-ops, metrics]
timestamp: 2026-07-02T00:00:00Z
owner: data_ops
clinical_review_required: false
---

# Entities

| Entity | Concept | Notes |
|---|---|---|
| Patient | [Patient Profile](/data/patient_profile.md) | 不在 OKF 中存储真实个人身份信息。 |
| Appointment | [Appointment](/data/appointment.md) | 用于统计到诊、爽约、取消和复诊。 |
| TreatmentPlan | [Treatment Plan](/data/treatment_plan.md) | 用于统计方案接受率和完成率。 |
| Service | [Services](/services/) | 示例服务目录，不等同于真实收费目录。 |

# Privacy Boundary

OKF 知识库只保存概念模型和字段定义，不保存真实患者姓名、电话、证件号、病历号、影像或医疗记录。

# Metric Links

- [Treatment Plan Acceptance Rate](/metrics/treatment_plan_acceptance.md)
- [No Show Rate](/metrics/no_show_rate.md)
