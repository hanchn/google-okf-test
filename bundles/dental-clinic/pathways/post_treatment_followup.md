---
type: Patient Pathway
title: Post Treatment Followup
description: 治疗后随访知识卡，规范复诊提醒、异常提示和患者交接字段。
resource: urn:dental-kb:pathway:post-treatment-followup
tags: [pathway, followup, aftercare, patient-ops]
timestamp: 2026-07-02T00:00:00Z
owner: patient_ops
clinical_review_required: true
---

# Goal

把治疗后的注意事项、复诊提醒和异常反馈转成可追踪的患者路径。具体医嘱以接诊牙医给出的书面或口头说明为准。

# Followup Triggers

| Trigger | Related Concept |
|---|---|
| 补牙后持续疼痛或咬合不适 | [Restorative Filling](/services/restorative_filling.md) |
| 根管治疗阶段性复诊 | [Root Canal](/services/root_canal.md) |
| 牙周治疗后维护复查 | [Periodontal Therapy](/services/periodontal_therapy.md) |
| 出现肿胀、发热、无法控制出血 | [Dental Emergency](/pathways/dental_emergency.md) |

# Handoff Fields

| Field | Description |
|---|---|
| treatment_type | 补牙、根管、洁治、牙周治疗等 |
| treatment_date | 实际治疗日期 |
| clinician | 负责医生或团队 |
| expected_followup | 建议复诊时间 |
| patient_report | 疼痛、肿胀、出血、咬合不适等 |
| escalation_needed | 是否需要临床团队回电或急诊 |
