---
type: Data Model
title: Patient Profile
description: 患者档案的示例字段定义，用于分诊和运营分析的概念层。
resource: urn:dental-kb:data:patient-profile
tags: [data-model, patient, intake, privacy]
timestamp: 2026-07-02T00:00:00Z
owner: data_ops
clinical_review_required: false
---

# Schema

| Field | Type | Description |
|---|---|---|
| patient_id | STRING | 系统内部匿名 ID 或伪匿名 ID。 |
| age_band | STRING | 年龄段，不存储完整生日。 |
| risk_flags | ARRAY | 例如妊娠、糖尿病、抗凝用药等就诊提醒。 |
| consent_status | STRING | 隐私和营销触达授权状态。 |
| preferred_contact | STRING | 电话、短信、邮件或平台消息。 |
| last_visit_date | DATE | 最近一次到诊日期。 |

# Related Concepts

- [New Patient Triage](/pathways/new_patient_triage.md)
- [Medical Safety Boundary](/policies/medical_safety_boundary.md)
