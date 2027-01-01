# MediaMarkt Netherlands API: 2 endpoints with pricing and code examples

Call 2 MediaMarkt Netherlands endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mediamarkt-nl/product`](../models/mediamarkt-nl/product.md) | Details, specs and EAN for an article number from `search` or a pasted mediamarkt.nl product URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mediamarkt-nl%2Fproduct#inspect) |
| [`mediamarkt-nl/search`](../models/mediamarkt-nl/search.md) | Finding Dutch MediaMarkt products, prices and availability by keyword, or looking one product up by EAN/GTIN (exact hit or empty page);… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mediamarkt-nl%2Fsearch#inspect) |

## Quick start

[Preview `mediamarkt-nl/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mediamarkt-nl%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mediamarkt-nl/product", "product_id": "1751313"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
