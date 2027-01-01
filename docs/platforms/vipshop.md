# Vipshop API: 1 endpoints with pricing and code examples

Call 1 Vipshop endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`vipshop/product-detail`](../models/vipshop/product-detail.md) | Retrieve detailed product specifications, catalog attributes, and listing metadata from Vipshop using a unique product ID. | [$0.042857 per call](https://sandbaseai.github.io/cli/?model=vipshop%2Fproduct-detail#inspect) |

## Quick start

[Preview `vipshop/product-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=vipshop%2Fproduct-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vipshop/product-detail", "productId": "6919806548436862541"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
