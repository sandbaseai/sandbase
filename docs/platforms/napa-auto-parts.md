# NAPA Auto Parts API: 1 endpoints with pricing and code examples

Call 1 NAPA Auto Parts endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`napa/product`](../models/napa/product.md) | Look up full product specifications, regional pricing, store availability, warranty links, and customer reviews from NAPA Auto Parts using… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=napa%2Fproduct#inspect) |

## Quick start

[Preview `napa/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=napa%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "napa/product", "product_id": "CRC05050"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
