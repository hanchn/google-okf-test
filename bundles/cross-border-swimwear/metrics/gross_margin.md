---
type: Metric
title: Gross Margin
description: 跨境泳装毛利率口径，覆盖商品成本、运费、平台费、广告和退货影响。
resource: urn:swimwear-kb:metric:gross-margin
tags: [metric, margin, finance, ecommerce]
timestamp: 2026-07-02T00:00:00Z
owner: finance_ops
compliance_review_required: false
---

# Formula

```text
gross_margin =
  (net_sales - product_cost - freight_in - platform_fees - payment_fees - return_costs)
  / net_sales
```

# Cost Components

| Component | Notes |
|---|---|
| product_cost | 大货成本、包装、吊牌、检测摊销。 |
| freight_in | 头程、清关、入仓。 |
| platform_fees | 佣金、仓储、履约和其他平台费用。 |
| advertising | 可单独做 contribution margin，不一定放入 gross margin。 |
| return_costs | 退款、逆向物流、报废和二次销售折损。 |

# Related Concepts

- [Shipping Terms](/logistics/shipping_terms.md)
- [Returns Hygiene](/logistics/returns_hygiene.md)
- [Order](/data/order.md)
