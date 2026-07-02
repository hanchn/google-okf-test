---
type: Metric
title: Return Rate
description: 退货率定义，用于识别尺码、质量、描述、颜色和售后策略问题。
resource: urn:swimwear-kb:metric:return-rate
tags: [metric, returns, quality, customer-ops]
timestamp: 2026-07-02T00:00:00Z
owner: data_ops
compliance_review_required: false
---

# Formula

```text
return_rate = returned_units / shipped_units
```

# Reason Mapping

| Return Reason | Primary Knowledge Link |
|---|---|
| too_small / too_large | [Size Fit System](/materials/size_fit_system.md) |
| color_not_as_expected | [Image Asset Brief](/listing/image_asset_brief.md) |
| quality_issue | [QC Inspection](/supply_chain/qc_inspection.md) |
| not_as_described | [Product Detail Page](/listing/product_detail_page.md) |
| hygiene_or_used | [Returns Hygiene](/logistics/returns_hygiene.md) |

# Analysis Note

退货率不能只看总数。泳装必须拆到款式、颜色、尺码、批次、图片版本和流量来源，否则容易误判。
