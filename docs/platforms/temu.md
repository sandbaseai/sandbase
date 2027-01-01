# Temu API: 10 endpoints with pricing and code examples

Call 10 Temu endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`temu/batch-get-products`](../models/temu/batch-get-products.md) | Batch fetch product data for multiple product IDs in one call (up to 40). For each product ID, returns both raw API data and a flat… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=temu%2Fbatch-get-products#inspect) |
| [`temu/batch-get-stores`](../models/temu/batch-get-stores.md) | Batch fetch store products for multiple mall IDs in one call (up to 20). | [$0.03 per call](https://sandbaseai.github.io/cli/?model=temu%2Fbatch-get-stores#inspect) |
| [`temu/continue-batch-store-session`](../models/temu/continue-batch-store-session.md) | Continue paginated store sessions started by batch_get_stores. Accepts an array of opaque session tokens (from previous next_session_token… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=temu%2Fcontinue-batch-store-session#inspect) |
| [`temu/continue-search-session`](../models/temu/continue-search-session.md) | Continue a paginated search session started by start_search_session. | [$0.03 per call](https://sandbaseai.github.io/cli/?model=temu%2Fcontinue-search-session#inspect) |
| [`temu/homepage-featured`](../models/temu/homepage-featured.md) | Retrieve featured/trending products from the Temu homepage. | [$0.03 per call](https://sandbaseai.github.io/cli/?model=temu%2Fhomepage-featured#inspect) |
| [`temu/product-details`](../models/temu/product-details.md) | Retrieve product details for a specific product by its numeric ID, including variant/SKU data. | [$0.03 per call](https://sandbaseai.github.io/cli/?model=temu%2Fproduct-details#inspect) |
| [`temu/product-images`](../models/temu/product-images.md) | Retrieve product image URLs for one or more products by their numeric IDs (up to 40 per request). | [$0.03 per call](https://sandbaseai.github.io/cli/?model=temu%2Fproduct-images#inspect) |
| [`temu/search-products`](../models/temu/search-products.md) | Full-text search over Temu's product catalog by keyword. | [$0.03 per call](https://sandbaseai.github.io/cli/?model=temu%2Fsearch-products#inspect) |
| [`temu/start-search-session`](../models/temu/start-search-session.md) | Start a paginated search session over Temu's product catalog. | [$0.03 per call](https://sandbaseai.github.io/cli/?model=temu%2Fstart-search-session#inspect) |
| [`temu/store-products`](../models/temu/store-products.md) | Retrieve products listed by a specific store/seller on Temu, identified by mall_id. | [$0.03 per call](https://sandbaseai.github.io/cli/?model=temu%2Fstore-products#inspect) |

## Quick start

[Preview `temu/batch-get-products` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=temu%2Fbatch-get-products) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "temu/batch-get-products", "product_ids": "[\"605731197670167\"]"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
