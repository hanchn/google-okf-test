---
type: Data Model
title: Listing
description: 商品上架记录数据模型，连接 SKU、平台、文案、图片、合规和状态。
resource: urn:swimwear-kb:data:listing
tags: [data, listing, marketplace, ecommerce]
timestamp: 2026-07-02T00:00:00Z
owner: data_ops
compliance_review_required: true
---

# Schema

| Field | Type | Description |
|---|---|---|
| listing_id | STRING | 平台或内部 Listing ID。 |
| platform | STRING | Amazon, Shopify, TikTok Shop, Walmart 等。 |
| marketplace | STRING | US, DE, FR, UK 等。 |
| sku_ids | ARRAY | 关联 [SKU](/data/sku.md)。 |
| title | STRING | 当前标题。 |
| bullet_hash | STRING | Bullet 版本 hash。 |
| image_set_id | STRING | 关联 [Image Asset Brief](/listing/image_asset_brief.md)。 |
| compliance_status | STRING | pending, approved, rejected。 |
| published_at | DATETIME | 发布时间。 |

# Related Playbooks

- [Product Detail Page](/listing/product_detail_page.md)
- [SEO Keyword Map](/listing/seo_keyword_map.md)
- [Localization](/listing/localization.md)
