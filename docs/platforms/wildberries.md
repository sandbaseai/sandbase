# Wildberries API: 4 endpoints with pricing and code examples

Call 4 Wildberries endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`wildberries/product-detail`](../models/wildberries/product-detail.md) | Look up listing information, specifications, image URLs, and sizing tables for a Wildberries product using its numeric identifier or link. | [$0.001249 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=wildberries%2Fproduct-detail#inspect) |
| [`wildberries/questions`](../models/wildberries/questions.md) | List customer questions and seller answers for a specific Wildberries item using its product ID or URL. | [$0.007249 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=wildberries%2Fquestions#inspect) |
| [`wildberries/reviews`](../models/wildberries/reviews.md) | List customer reviews for a Wildberries item using its product identifier or URL. Returns review scores, text feedback, pros and cons,… | [$0.007249 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=wildberries%2Freviews#inspect) |
| [`wildberries/seller-info`](../models/wildberries/seller-info.md) | Look up a Wildberries merchant's legal name, trademark, and store link using their seller ID or storefront URL. | [$0.00275 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=wildberries%2Fseller-info#inspect) |

## Quick start

[Preview `wildberries/product-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=wildberries%2Fproduct-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wildberries/product-detail", "product_id": "146972802"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
