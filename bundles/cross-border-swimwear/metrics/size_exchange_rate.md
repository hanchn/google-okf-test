---
type: Metric
title: Size Exchange Rate
description: 尺码换货率定义，用于反馈尺码表、版型和 Listing 尺码说明。
resource: urn:swimwear-kb:metric:size-exchange-rate
tags: [metric, size, fit, returns]
timestamp: 2026-07-02T00:00:00Z
owner: data_ops
compliance_review_required: false
---

# Formula

```text
size_exchange_rate =
  size_exchange_units / shipped_units
```

# Required Dimensions

| Dimension | Reason |
|---|---|
| product_line | 比基尼、连体、童装尺码问题不同。 |
| size | 找出高风险尺码。 |
| body_measurement_profile | 判断尺码表是否需要调整。 |
| marketplace | 不同市场体型和尺码预期不同。 |
| return_reason_text | 保留客户原话用于归因。 |

# Related Concepts

- [Size Fit System](/materials/size_fit_system.md)
- [Womens Bikini Set](/products/womens_bikini_set.md)
- [Kids Swimwear](/products/kids_swimwear.md)
