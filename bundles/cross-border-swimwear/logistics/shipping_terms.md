---
type: Logistics Playbook
title: Shipping Terms
description: 跨境泳装运输、贸易条款、入仓和库存交接知识卡。
resource: urn:swimwear-kb:logistics:shipping-terms
tags: [logistics, shipping, incoterms, inventory]
timestamp: 2026-07-02T00:00:00Z
owner: logistics
compliance_review_required: true
---

# Scope

泳装通常轻小但 SKU 多、尺码颜色组合复杂。物流知识库重点关注箱规、条码、平台入仓规则、旺季补货和退货处理。

# Handoff Fields

| Field | Description |
|---|---|
| sku_id | 关联 [SKU](/data/sku.md)。 |
| carton_qty | 每箱件数。 |
| carton_weight | 毛重和体积重。 |
| ship_mode | air, sea, truck, parcel。 |
| incoterm | EXW, FOB, CIF, DDP 等需业务确认。 |
| destination | 3PL, FBA, own warehouse, marketplace warehouse。 |
| customs_docs | invoice, packing list, HTS, origin, certificates。 |

# Compliance Link

进口文件、原产地和分类问题必须读取 [US Import Origin](/compliance/us_import_origin.md) 或目标市场对应合规页。
