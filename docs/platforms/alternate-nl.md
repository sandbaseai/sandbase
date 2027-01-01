# Alternate NL API: 2 endpoints with pricing and code examples

Call 2 Alternate NL endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`alternate-nl/product`](../models/alternate-nl/product.md) | Details, specs or identifiers (EAN, manufacturer part number) of one product found with search or pasted as an alternate.nl link. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=alternate-nl%2Fproduct#inspect) |
| [`alternate-nl/search`](../models/alternate-nl/search.md) | Finding products, prices and stock at the Dutch Alternate webshop from a keyword, brand, model, EAN or part number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=alternate-nl%2Fsearch#inspect) |

## Quick start

[Preview `alternate-nl/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=alternate-nl%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alternate-nl/product", "article_number": "100070710"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
