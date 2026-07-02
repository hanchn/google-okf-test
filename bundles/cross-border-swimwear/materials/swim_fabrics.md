---
type: Material Concept
title: Swim Fabrics
description: 泳装面料知识卡，覆盖纤维、克重、弹性、内衬和宣称证据。
resource: urn:swimwear-kb:materials:swim-fabrics
tags: [materials, fabric, nylon, polyester, spandex]
timestamp: 2026-07-02T00:00:00Z
owner: product_development
compliance_review_required: true
---

# Common Compositions

| Composition | Typical Use | Notes |
|---|---|---|
| Nylon + Spandex | 女士泳衣、比基尼 | 手感柔软、弹性好，需关注色牢度和耐氯。 |
| Polyester + Spandex | 运动泳装、男士泳裤 | 耐用和印花稳定性较好，手感取决于组织和后整理。 |
| Polyester Woven | 男士泳裤、沙滩裤 | 快干和印花表达常见，需关注内衬和排水设计。 |
| Mesh / Crochet / Chiffon | Cover-up | 多为度假外搭，不宜默认宣传可下水。 |

# Data Fields

| Field | Example |
|---|---|
| fiber_content | 82% nylon, 18% spandex |
| fabric_weight_gsm | 180 |
| lining | fully lined, front lined, unlined |
| stretch_direction | 2-way, 4-way |
| test_reports | colorfastness, pilling, dimensional change, UPF if claimed |

# Claim Dependency

任何 quick-dry、chlorine-resistant、UPF、recycled、eco-friendly、shaping 等表达，都需要读取 [Claims Review](/compliance/claims_review.md) 并绑定测试报告或供应商证据。
