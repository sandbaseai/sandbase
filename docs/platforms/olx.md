# OLX API: 1 endpoints with pricing and code examples

Call 1 OLX endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`olx/product-detail`](../models/olx/product-detail.md) | Retrieve product attributes and availability status for a specific OLX Brazil classified listing using its page URL. | [$0.001791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=olx%2Fproduct-detail#inspect) |

## Quick start

[Preview `olx/product-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=olx%2Fproduct-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "olx/product-detail", "url": "https://go.olx.com.br/grande-goiania-e-anapolis/celulares/iphone-15-pro-max-white-titanium-1331424006"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
