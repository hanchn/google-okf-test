---
type: Patient Pathway
title: New Patient Triage
description: 新患者进入诊所时的知识库检索路径和信息收集清单。
resource: urn:dental-kb:pathway:new-patient-triage
tags: [pathway, triage, appointment, patient-intake]
timestamp: 2026-07-02T00:00:00Z
owner: patient_ops
clinical_review_required: true
---

# Goal

把新患者的问题转成安全、可预约、可交接给临床团队的信息。

# Flow

1. 判断是常规咨询还是急症。急症读取 [Dental Emergency](/pathways/dental_emergency.md)。
2. 收集主诉：疼痛、出血、敏感、肿胀、美观、复查或咨询。
3. 收集安全信息：过敏、用药、妊娠状态、慢病、近期手术或感染。
4. 匹配知识页：例如 [牙痛](/symptoms/toothache.md)、[牙龈出血](/symptoms/gum_bleeding.md)、[预防性检查](/services/preventive_visit.md)。
5. 输出预约建议：不做诊断，说明到院后由牙医检查并制定方案。

# Handoff Fields

| Field | Example |
|---|---|
| chief_complaint | 右下后牙咬东西痛 3 天 |
| onset | 2026-07-01 |
| severity | 0-10 自评 |
| red_flags | 面部肿胀、发热、吞咽困难等 |
| medical_notes | 用药、过敏、慢病、妊娠状态 |
| requested_service | 检查、洁牙、补牙、根管咨询等 |

# Related Data

- [Patient Profile](/data/patient_profile.md)
- [Appointment](/data/appointment.md)
