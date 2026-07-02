---
type: Agent Playbook
title: Listing Ops Agent
description: 跨境泳装 Listing 生成和审核 agent 的输入、输出、证据绑定和禁止项。
resource: urn:swimwear-kb:agent:listing-ops
tags: [agent, listing, copywriting, compliance]
timestamp: 2026-07-02T00:00:00Z
owner: ai_ops
compliance_review_required: true
---

# Required Inputs

| Input | Source |
|---|---|
| SKU attributes | [SKU](/data/sku.md) |
| Product line | [Products](/products/) |
| Fabric and care | [Materials](/materials/) |
| Target market | [Target Markets](/market/target_markets.md) |
| Compliance status | [Compliance](/compliance/) |
| Images | [Image Asset Brief](/listing/image_asset_brief.md) |

# Output Format

1. Title candidates.
2. Five bullet points.
3. Short description.
4. Backend keyword suggestions.
5. Image shot list.
6. Compliance flags requiring human approval.

# Hard Stops

- 缺少纤维成分时，不生成最终标签或 Listing。
- 缺少目标市场时，不生成合规信息。
- 缺少测试证据时，不生成 UPF、recycled、eco-friendly、antibacterial、chlorine-resistant 等宣称。
- 儿童款缺少安全审核状态时，只输出审核清单，不输出发布文案。
