---
type: Market Concept
title: Target Markets
description: 跨境泳装业务的目标市场拆分，默认美国优先并兼顾欧盟准备。
resource: urn:swimwear-kb:market:target-markets
tags: [market, us, eu, localization, ecommerce]
timestamp: 2026-07-02T00:00:00Z
owner: strategy
compliance_review_required: true
---

# Market Model

默认市场策略是 US-first、EU-ready：

- 美国: 优先建立标签、原产地、CPSC、退货和平台上架规则。
- 欧盟: 提前准备纤维成分标签、GPSR 产品安全信息、经济运营者信息和多语言本地化。
- 其他市场: 作为扩展目录，不在初始 bundle 中作最终判断。

# Market Requirements Map

| Market | Knowledge Needed | Source Cards |
|---|---|---|
| United States | 纤维成分、原产地、责任方/RN、洗护、进口标识、儿童产品安全 | [FTC Textile Labeling](/references/ftc_textile_labeling.md), [FTC Care Labeling](/references/ftc_care_labeling.md), [CBP Textile Import](/references/cbp_textile_import.md), [CPSC Apparel](/references/cpsc_apparel.md) |
| European Union | 纤维成分标签、一般产品安全、线上销售信息、召回和追踪 | [EU Textile Labeling](/references/eu_textile_labeling.md), [EU GPSR](/references/eu_gpsr.md) |

# Localization Implications

不同市场的尺码、图片风格、模特体型、季节节奏和退货预期不同。Listing agent 在生成内容前必须读取 [Size Fit System](/materials/size_fit_system.md)、[Product Detail Page](/listing/product_detail_page.md) 和目标市场合规页。
