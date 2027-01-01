# Amazon Turkey API: 7 endpoints with pricing and code examples

Call 7 Amazon Turkey endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`amazon-com-tr/bestsellers`](../models/amazon-com-tr/bestsellers.md) | Discover popular ASINs and browse-node ids per category. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-tr%2Fbestsellers#inspect) |
| [`amazon-com-tr/product`](../models/amazon-com-tr/product.md) | Exact-ASIN Turkish price, seller and availability. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-tr%2Fproduct#inspect) |
| [`amazon-com-tr/review-summary`](../models/amazon-com-tr/review-summary.md) | Rating and histogram only; there is no public review text on this storefront. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-tr%2Freview-summary#inspect) |
| [`amazon-com-tr/search`](../models/amazon-com-tr/search.md) | Start here to find ASINs by keyword or to list a category (node). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-tr%2Fsearch#inspect) |
| [`amazon-com-tr/seller`](../models/amazon-com-tr/seller.md) | Who sells an ASIN: pass product.seller.id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-tr%2Fseller#inspect) |
| [`amazon-com-tr/specifications`](../models/amazon-com-tr/specifications.md) | Full specifications after product; same page, more fields. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-tr%2Fspecifications#inspect) |
| [`amazon-com-tr/suggestions`](../models/amazon-com-tr/suggestions.md) | Expand or correct a query before search. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amazon-com-tr%2Fsuggestions#inspect) |

## Quick start

[Preview `amazon-com-tr/bestsellers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=amazon-com-tr%2Fbestsellers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-com-tr/bestsellers", "category": "electronics"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
