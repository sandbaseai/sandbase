# SaferProducts.gov API: 2 endpoints with pricing and code examples

Call 2 SaferProducts.gov endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`saferproducts/recall`](../models/saferproducts/recall.md) | Read the full recall notice once you have its number (from search_recalls or the cpsc.gov notice). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=saferproducts%2Frecall#inspect) |
| [`saferproducts/search-recalls`](../models/saferproducts/search-recalls.md) | Find recalls for a product, brand, retailer or period. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=saferproducts%2Fsearch-recalls#inspect) |

## Quick start

[Preview `saferproducts/recall` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=saferproducts%2Frecall) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "saferproducts/recall", "recall_id": 10880}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
