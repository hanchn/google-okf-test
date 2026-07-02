---
type: Metric
title: Conversion Rate
description: Listing 转化率定义，用于评估商品、价格、图片、评价和流量匹配度。
resource: urn:swimwear-kb:metric:conversion-rate
tags: [metric, conversion, listing, ecommerce]
timestamp: 2026-07-02T00:00:00Z
owner: data_ops
compliance_review_required: false
---

# Formula

```text
conversion_rate = orders / sessions
```

# Dimensions

| Dimension | Why |
|---|---|
| marketplace | 市场差异。 |
| product_line | 款式差异。 |
| traffic_source | 广告、自然、站外。 |
| size | 判断断码或尺码信心问题。 |
| image_version | 评估图片改版效果。 |

# Related Concepts

- [Product Detail Page](/listing/product_detail_page.md)
- [Image Asset Brief](/listing/image_asset_brief.md)
- [Listing](/data/listing.md)
