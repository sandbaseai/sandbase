# Segari API: 1 endpoints with pricing and code examples

Call 1 Segari endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`segari/scrape/product`](../models/segari/scrape/product.md) | Extract structured data from a Segari product page URL: price, availability and product details. | [$0.024 per call](https://sandbaseai.github.io/cli/?model=segari%2Fscrape%2Fproduct#inspect) |

## Quick start

[Preview `segari/scrape/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=segari%2Fscrape%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "segari/scrape/product", "url": "https://segari.id/p/telur-ayam-kampung-curah"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
