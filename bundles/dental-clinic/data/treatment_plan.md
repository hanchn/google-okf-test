---
type: Data Model
title: Treatment Plan
description: 治疗计划的示例字段定义，用于方案接受率、完成率和复诊追踪。
resource: urn:dental-kb:data:treatment-plan
tags: [data-model, treatment-plan, conversion, operations]
timestamp: 2026-07-02T00:00:00Z
owner: data_ops
clinical_review_required: true
---

# Schema

| Field | Type | Description |
|---|---|---|
| plan_id | STRING | 治疗计划唯一 ID。 |
| patient_id | STRING | 关联 [Patient Profile](/data/patient_profile.md)。 |
| created_at | DATETIME | 方案创建时间。 |
| primary_service | STRING | 主要服务类别，例如补牙、根管、牙周治疗。 |
| estimated_visits | INTEGER | 预计就诊次数。 |
| status | STRING | proposed, accepted, declined, in_progress, completed。 |
| accepted_at | DATETIME | 患者接受方案的时间。 |

# Related Metrics

- [Treatment Plan Acceptance Rate](/metrics/treatment_plan_acceptance.md)

# Safety Boundary

该模型只定义运营字段，不包含诊断细节、处方、影像或完整病历。
