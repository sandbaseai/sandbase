# Megekko API: 2 endpoints with pricing and code examples

Call 2 Megekko endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`megekko-nl/product`](../models/megekko-nl/product.md) | Reading one Megekko product after search, or from a pasted megekko.nl/product/ URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=megekko-nl%2Fproduct#inspect) |
| [`megekko-nl/search`](../models/megekko-nl/search.md) | Search the Megekko catalog by keyword and page number. Get matching products with names, identifiers, category paths, and stock… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=megekko-nl%2Fsearch#inspect) |

## Quick start

[Preview `megekko-nl/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=megekko-nl%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "megekko-nl/product", "product_id": "293095"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
