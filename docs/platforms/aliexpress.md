# AliExpress API: 5 endpoints with pricing and code examples

Call 5 AliExpress endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`aliexpress/ratings`](../models/aliexpress/ratings.md) | Retrieve aggregate star ratings, score counts, and positive feedback percentages for an AliExpress item using its product URL. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=aliexpress%2Fratings#inspect) |
| [`aliexpress/reviews`](../models/aliexpress/reviews.md) | Get one page of buyer reviews for an AliExpress product by id, with rating, text, buyer country, date, bought variant and photos for each… | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=aliexpress%2Freviews#inspect) |
| [`aliexpress/search/products`](../models/aliexpress/search/products.md) | Search AliExpress products by keyword with sort, category, brand, price, locale, region and currency filters. | [$0.014286 per call](https://sandbaseai.github.io/cli/?model=aliexpress%2Fsearch%2Fproducts#inspect) |
| [`aliexpress/shop-info`](../models/aliexpress/shop-info.md) | Look up store profile metadata, merchant identifiers, and performance ratings using an AliExpress store ID or store URL. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=aliexpress%2Fshop-info#inspect) |
| [`aliexpress/variants`](../models/aliexpress/variants.md) | Look up SKU-level variant options, pricing, and inventory levels for an AliExpress item using its product URL or ID. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=aliexpress%2Fvariants#inspect) |

## Quick start

[Preview `aliexpress/ratings` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=aliexpress%2Fratings) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "aliexpress/ratings", "url": "https://www.aliexpress.com/item/3256806025886958.html"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
