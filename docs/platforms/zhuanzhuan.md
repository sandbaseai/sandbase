# Zhuanzhuan API: 21 endpoints with pricing and code examples

Call 21 Zhuanzhuan endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Zhuanzhuan in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Zhuanzhuan%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`zhuanzhuan/bestsellers`](../models/zhuanzhuan/bestsellers.md) | Retrieve the top-selling product models over the trailing 30 days across categories on Zhuanzhuan, along with sub-rank identifiers and… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fbestsellers#inspect) |
| [`zhuanzhuan/categories`](../models/zhuanzhuan/categories.md) | List categories, brands, or device models across the Zhuanzhuan catalog based on the selected hierarchy level. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fcategories#inspect) |
| [`zhuanzhuan/gold-price`](../models/zhuanzhuan/gold-price.md) | Get the current gold trade-in valuation and approximately 30 days of daily historical rates from Zhuanzhuan. This endpoint requires no… | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fgold-price#inspect) |
| [`zhuanzhuan/item-detail`](../models/zhuanzhuan/item-detail.md) | Look up complete product specifications, pricing, seller statistics, and quality inspection reports for a Zhuanzhuan listing using an item… | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fitem-detail#inspect) |
| [`zhuanzhuan/market-price`](../models/zhuanzhuan/market-price.md) | Look up second-hand market valuations, active listing ranges, and weekly pricing trends for a specific product model ID. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fmarket-price#inspect) |
| [`zhuanzhuan/model-deals`](../models/zhuanzhuan/model-deals.md) | List recent completed buyer transactions for a specific device model using its model identifier. Returns transaction amounts, hardware… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fmodel-deals#inspect) |
| [`zhuanzhuan/model-reviews`](../models/zhuanzhuan/model-reviews.md) | Get buyer reviews and satisfaction ratings for a specific product model on Zhuanzhuan by model ID. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fmodel-reviews#inspect) |
| [`zhuanzhuan/new-arrivals`](../models/zhuanzhuan/new-arrivals.md) | List newly listed secondhand merchandise across Zhuanzhuan or within a specific category, returning item details, condition ratings, and… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fnew-arrivals#inspect) |
| [`zhuanzhuan/product-offers`](../models/zhuanzhuan/product-offers.md) | Look up and compare active listings of the same model on Zhuanzhuan using an item identifier or link. Returns up to ten comparable items… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fproduct-offers#inspect) |
| [`zhuanzhuan/qc-records`](../models/zhuanzhuan/qc-records.md) | List recent quality check records and inspection outcomes for a specific device model using its model ID. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fqc-records#inspect) |
| [`zhuanzhuan/recycle-deals`](../models/zhuanzhuan/recycle-deals.md) | List recent trade-in transactions and seller reviews across Zhuanzhuan using pagination tokens. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Frecycle-deals#inspect) |
| [`zhuanzhuan/recycle-market`](../models/zhuanzhuan/recycle-market.md) | List trade-in market valuations and demand metrics for device models ordered by popularity. Filter listings by category and brand… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Frecycle-market#inspect) |
| [`zhuanzhuan/recycle-models`](../models/zhuanzhuan/recycle-models.md) | Search Zhuanzhuan's trade-in device catalog by keyword to retrieve matching device models, identifiers, and maximum trade-in quotes. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Frecycle-models#inspect) |
| [`zhuanzhuan/recycle-price-table`](../models/zhuanzhuan/recycle-price-table.md) | List trade-in valuation records for device models within a Zhuanzhuan product category. Filter by category ID or brand ID to inspect model… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Frecycle-price-table#inspect) |
| [`zhuanzhuan/recycle-quote`](../models/zhuanzhuan/recycle-quote.md) | Look up trade-in valuation, price trends, configuration options, and recent completed transactions for a specific device model on… | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Frecycle-quote#inspect) |
| [`zhuanzhuan/recycle-rankings`](../models/zhuanzhuan/recycle-rankings.md) | List popular trade-in device models and price-reducing defect rankings on Zhuanzhuan by board category. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Frecycle-rankings#inspect) |
| [`zhuanzhuan/reviews`](../models/zhuanzhuan/reviews.md) | List buyer reviews for a specific Zhuanzhuan item listing using an item URL or ID. Includes review text, ratings, tags, condition grades,… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Freviews#inspect) |
| [`zhuanzhuan/search`](../models/zhuanzhuan/search.md) | Search Zhuanzhuan's officially inspected listings by keyword, category, price range, and item condition. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fsearch#inspect) |
| [`zhuanzhuan/seller-info`](../models/zhuanzhuan/seller-info.md) | Look up public profile metrics and account metadata for a Zhuanzhuan seller using a numeric seller ID or profile URL. Returns verification… | [$0.009 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fseller-info#inspect) |
| [`zhuanzhuan/seller-items`](../models/zhuanzhuan/seller-items.md) | List inspected items currently listed for sale by a specific Zhuanzhuan seller. Accepts a seller ID or profile URL with optional price… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fseller-items#inspect) |
| [`zhuanzhuan/trending-searches`](../models/zhuanzhuan/trending-searches.md) | List ranked search box keywords and suggested terms for a specific Zhuanzhuan category. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Ftrending-searches#inspect) |

## Quick start

[Preview `zhuanzhuan/bestsellers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=zhuanzhuan%2Fbestsellers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/bestsellers"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
