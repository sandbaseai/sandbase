# Fanqie Novel API: 3 endpoints with pricing and code examples

Call 3 Fanqie Novel endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fanqie/book-detail`](../models/fanqie/book-detail.md) | Get detailed metadata for a Fanqie Novel book using its book identifier or page link. Returns author information, chapter counts, reading… | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=fanqie%2Fbook-detail#inspect) |
| [`fanqie/categories`](../models/fanqie/categories.md) | List ranking categories on Fanqie Novel along with their category identifiers and target reader demographics. Accepts an optional limit… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=fanqie%2Fcategories#inspect) |
| [`fanqie/ranking`](../models/fanqie/ranking.md) | List top-ranked novels across Fanqie categories, segmented by reader audience and chart type. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=fanqie%2Franking#inspect) |

## Quick start

[Preview `fanqie/book-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fanqie%2Fbook-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fanqie/book-detail", "book_id": "7654593151348247614"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
