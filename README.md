# Cross-Border Swimwear OKF Knowledge Base

这个仓库示范如何用 Google Open Knowledge Format (OKF) 搭建面向 AI agent 和业务团队的知识库。目前保留两套 bundle：

- [cross-border-swimwear](/Users/yuanjing/Desktop/google-okf-test/bundles/cross-border-swimwear/index.md) - 当前主线，跨境泳装业务知识库。
- [dental-clinic](/Users/yuanjing/Desktop/google-okf-test/bundles/dental-clinic/index.md) - 可复用的牙科行业示例知识库。

OKF 的核心很轻：一个知识库 bundle 是一棵 Markdown 文件目录树；每个概念是一份 `.md` 文件，文件顶部放 YAML frontmatter，正文用普通 Markdown 写清上下文、结构化表格、示例和引用。这里的示例 bundle 位于 [bundles/cross-border-swimwear](/Users/yuanjing/Desktop/google-okf-test/bundles/cross-border-swimwear/index.md)。

## 目录

- [bundles/cross-border-swimwear/index.md](/Users/yuanjing/Desktop/google-okf-test/bundles/cross-border-swimwear/index.md) - 跨境泳装知识库入口索引。
- [bundles/cross-border-swimwear/market/](/Users/yuanjing/Desktop/google-okf-test/bundles/cross-border-swimwear/market/index.md) - 市场、品类范围和客群。
- [bundles/cross-border-swimwear/products/](/Users/yuanjing/Desktop/google-okf-test/bundles/cross-border-swimwear/products/index.md) - 女装、男装、童装和罩衫等商品线。
- [bundles/cross-border-swimwear/materials/](/Users/yuanjing/Desktop/google-okf-test/bundles/cross-border-swimwear/materials/index.md) - 面料、尺码、洗护和色牢度。
- [bundles/cross-border-swimwear/compliance/](/Users/yuanjing/Desktop/google-okf-test/bundles/cross-border-swimwear/compliance/index.md) - 美国和欧盟标签、安全、进口和宣称审查。
- [bundles/cross-border-swimwear/listing/](/Users/yuanjing/Desktop/google-okf-test/bundles/cross-border-swimwear/listing/index.md) - 商品详情页、关键词、图片和本地化。
- [bundles/cross-border-swimwear/supply_chain/](/Users/yuanjing/Desktop/google-okf-test/bundles/cross-border-swimwear/supply_chain/index.md) - 供应商、质检和包装。
- [bundles/cross-border-swimwear/logistics/](/Users/yuanjing/Desktop/google-okf-test/bundles/cross-border-swimwear/logistics/index.md) - 跨境运输、退货和卫生策略。
- [bundles/cross-border-swimwear/data/](/Users/yuanjing/Desktop/google-okf-test/bundles/cross-border-swimwear/data/index.md) - SKU、Listing、订单和库存数据模型。
- [bundles/cross-border-swimwear/metrics/](/Users/yuanjing/Desktop/google-okf-test/bundles/cross-border-swimwear/metrics/index.md) - 转化、退货、尺码换货和毛利指标。
- [bundles/cross-border-swimwear/agents/](/Users/yuanjing/Desktop/google-okf-test/bundles/cross-border-swimwear/agents/index.md) - Agent 检索和生成规则。
- [bundles/cross-border-swimwear/references/](/Users/yuanjing/Desktop/google-okf-test/bundles/cross-border-swimwear/references/index.md) - Google OKF 和官方合规资料来源卡。

## 维护方式

1. 新增知识时，在合适目录创建一个概念文件，例如 `products/rash_guard.md`。
2. 文件顶部必须有 frontmatter，并且至少包含 `type`。
3. 正文里用普通 Markdown 链接关联其他概念，例如 `[尺码体系](/materials/size_fit_system.md)`。
4. 更新同级 `index.md`，并在根级 [log.md](/Users/yuanjing/Desktop/google-okf-test/bundles/cross-border-swimwear/log.md) 记录变更。
5. 运行校验：

```bash
python3 tools/validate_okf.py bundles/cross-border-swimwear
```

## 合规边界

本知识库是 OKF 结构示例，不是法律、海关、税务或产品安全意见。真实跨境销售前，应由合规、法务、报关、检测和平台运营负责人按目标市场审核。

## 参考

- Google Cloud: Introducing the Open Knowledge Format
- GoogleCloudPlatform/knowledge-catalog: `okf/SPEC.md`
