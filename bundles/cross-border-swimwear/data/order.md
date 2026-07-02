---
type: Data Model
title: Order
description: 订单和退货分析数据模型，用于转化、退货、尺码换货和毛利指标。
resource: urn:swimwear-kb:data:order
tags: [data, order, returns, revenue]
timestamp: 2026-07-02T00:00:00Z
owner: data_ops
compliance_review_required: false
---

# Schema

| Field | Type | Description |
|---|---|---|
| order_id | STRING | 订单 ID。 |
| ordered_at | DATETIME | 下单时间。 |
| marketplace | STRING | 销售市场。 |
| sku_id | STRING | 关联 [SKU](/data/sku.md)。 |
| quantity | INTEGER | 件数。 |
| gross_sales | NUMERIC | 商品销售额。 |
| discount | NUMERIC | 折扣。 |
| return_status | STRING | none, requested, received, refunded, exchanged。 |
| return_reason | STRING | 尺码、质量、颜色、描述不符等。 |

# Metric Links

- [Conversion Rate](/metrics/conversion_rate.md)
- [Return Rate](/metrics/return_rate.md)
- [Size Exchange Rate](/metrics/size_exchange_rate.md)
- [Gross Margin](/metrics/gross_margin.md)
