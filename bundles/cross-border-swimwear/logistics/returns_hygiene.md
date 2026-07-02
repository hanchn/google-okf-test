---
type: Logistics Playbook
title: Returns Hygiene
description: 泳装退货卫生、可售性判断、换货策略和售后内容知识卡。
resource: urn:swimwear-kb:logistics:returns-hygiene
tags: [logistics, returns, hygiene, resale]
timestamp: 2026-07-02T00:00:00Z
owner: customer_ops
compliance_review_required: true
---

# Principle

泳装贴身属性强，退货处理需要兼顾消费者体验、卫生、安全和平台政策。知识库不直接定义最终平台政策，但提供内部判断字段。

# Return Disposition

| Status | Meaning |
|---|---|
| unopened_resellable | 包装完整、卫生贴完整、标签齐全，可进入复检。 |
| opened_inspection_needed | 打开包装但未明显使用，需要人工检查。 |
| hygiene_risk | 卫生贴缺失、异味、污渍、明显穿着痕迹，不建议二次销售。 |
| damaged | 破损、线迹开裂、配件缺失，进入质量分析。 |

# Data Links

- [Order](/data/order.md)
- [Inventory](/data/inventory.md)
- [Return Rate](/metrics/return_rate.md)
- [Size Exchange Rate](/metrics/size_exchange_rate.md)
