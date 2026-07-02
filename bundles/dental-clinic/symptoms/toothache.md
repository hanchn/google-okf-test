---
type: Symptom
title: Toothache
description: 牙痛主诉知识卡，帮助 agent 询问关键信息并识别需要尽快就医的情况。
resource: urn:dental-kb:symptom:toothache
tags: [symptom, toothache, triage, emergency]
timestamp: 2026-07-02T00:00:00Z
owner: clinical_content
clinical_review_required: true
---

# Safety First

牙痛可能来自龋齿、牙髓问题、牙周问题、咬合创伤、智齿、外伤或非牙源性原因。Agent 不应远程诊断。

# Ask

| Question | Why |
|---|---|
| 疼痛开始时间、持续时间和变化 | 帮助判断是否需要更快预约。 |
| 是否自发痛、夜间痛、冷热刺激痛、咬合痛 | 关联 [龋齿](/domain/caries.md)、[补牙](/services/restorative_filling.md)、[根管治疗](/services/root_canal.md)。 |
| 是否面部肿胀、发热、吞咽或呼吸困难 | 读取 [急症流程](/pathways/dental_emergency.md)。 |
| 是否近期外伤或治疗后疼痛 | 可能需要复诊或急诊评估。 |

# Red Flags

出现面部或颌下明显肿胀、发热、张口受限、吞咽困难、呼吸困难、外伤后牙齿移位或不可控制出血时，应建议尽快联系牙科急诊或当地急救服务。

# Related Services

- [补牙](/services/restorative_filling.md)
- [根管治疗](/services/root_canal.md)
- [影像检查](/domain/radiographic_imaging.md)

# Citations

[1] [NIDCR Tooth Decay](https://www.nidcr.nih.gov/health-info/tooth-decay)

[2] [CDC Oral Health Tips for Adults](https://www.cdc.gov/oral-health/prevention/oral-health-tips-for-adults.html)
