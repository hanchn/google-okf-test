---
type: Data Model
title: Inventory
description: 跨境泳装库存数据模型，覆盖批次、仓库、可售状态和召回追踪。
resource: urn:swimwear-kb:data:inventory
tags: [data, inventory, warehouse, batch]
timestamp: 2026-07-02T00:00:00Z
owner: data_ops
compliance_review_required: true
---

# Schema

| Field | Type | Description |
|---|---|---|
| inventory_id | STRING | 库存记录 ID。 |
| sku_id | STRING | 关联 [SKU](/data/sku.md)。 |
| batch_id | STRING | 生产批次或入库批次。 |
| warehouse | STRING | 仓库或平台仓。 |
| quantity_on_hand | INTEGER | 当前库存。 |
| quantity_available | INTEGER | 可售库存。 |
| condition | STRING | new, return_inspection, resellable, damaged, blocked。 |
| compliance_hold | BOOLEAN | 是否因合规或召回锁定。 |

# Related Concepts

- [EU GPSR](/compliance/eu_gpsr.md)
- [Returns Hygiene](/logistics/returns_hygiene.md)
