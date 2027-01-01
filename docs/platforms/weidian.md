# Weidian API: 4 endpoints with pricing and code examples

Call 4 Weidian endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`weidian/product-detail`](../models/weidian/product-detail.md) | Retrieve comprehensive product information from Weidian, including inventory, price ranges, variant specifications, and images, using an… | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=weidian%2Fproduct-detail#inspect) |
| [`weidian/reviews`](../models/weidian/reviews.md) | List customer reviews for a specific Weidian item using its product ID or product URL. Returns review text, star ratings, user photos,… | [$0.029646 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=weidian%2Freviews#inspect) |
| [`weidian/shop-info`](../models/weidian/shop-info.md) | Get public profile details for a Weidian shop using its numeric shop ID or store URL, including store metadata, notices, and buyer tags. | [$0.009 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=weidian%2Fshop-info#inspect) |
| [`weidian/shop-products`](../models/weidian/shop-products.md) | List items available in a specific Weidian storefront using a shop ID or store URL. | [$0.012063 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=weidian%2Fshop-products#inspect) |

## Quick start

[Preview `weidian/product-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=weidian%2Fproduct-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weidian/product-detail", "item_id": "2586205997"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
