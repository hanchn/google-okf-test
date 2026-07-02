---
type: Data Model
title: SKU
description: 跨境泳装 SKU 数据模型，连接商品、尺码、颜色、面料、合规和库存。
resource: urn:swimwear-kb:data:sku
tags: [data, sku, product, inventory]
timestamp: 2026-07-02T00:00:00Z
owner: data_ops
compliance_review_required: true
---

# Schema

| Field | Type | Description |
|---|---|---|
| sku_id | STRING | 内部 SKU ID。 |
| parent_style_id | STRING | 款式 ID。 |
| product_line | STRING | 关联 [Products](/products/)。 |
| color | STRING | 颜色名和色号。 |
| size | STRING | 销售尺码。 |
| body_measurement_profile | STRING | 关联 [Size Fit System](/materials/size_fit_system.md)。 |
| fiber_content | STRING | 标签和 Listing 使用的纤维成分。 |
| country_of_origin | STRING | 原产地字段，需合规审核。 |
| compliance_status | STRING | draft, pending_review, approved, blocked。 |

# Privacy Boundary

SKU 数据不包含消费者个人信息。
