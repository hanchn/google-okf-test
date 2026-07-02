---
type: Data Model
title: Appointment
description: 牙科预约记录的示例字段定义，用于到诊、爽约、取消和复诊统计。
resource: urn:dental-kb:data:appointment
tags: [data-model, appointment, scheduling, operations]
timestamp: 2026-07-02T00:00:00Z
owner: data_ops
clinical_review_required: false
---

# Schema

| Field | Type | Description |
|---|---|---|
| appointment_id | STRING | 预约唯一 ID。 |
| patient_id | STRING | 关联 [Patient Profile](/data/patient_profile.md)。 |
| scheduled_start | DATETIME | 预约开始时间。 |
| service_requested | STRING | 患者预约时选择或前台登记的服务。 |
| appointment_status | STRING | scheduled, completed, cancelled, no_show。 |
| cancellation_reason | STRING | 患者取消或诊所改约原因。 |
| source_channel | STRING | 官网、电话、广告、转介绍等。 |

# Metric Links

- [No Show Rate](/metrics/no_show_rate.md)
