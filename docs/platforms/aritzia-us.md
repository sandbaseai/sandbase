# Aritzia US API: 4 endpoints with pricing and code examples

Call 4 Aritzia US endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`aritzia/product`](../models/aritzia/product.md) | Get Aritzia product specifications, fit details, media assets, colorways, and variant availability by submitting a product URL or master… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aritzia%2Fproduct#inspect) |
| [`aritzia/search`](../models/aritzia/search.md) | Search Aritzia US products and facets by query, category, brand, size, or color. Get color-level records with in-stock sizes, pricing, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aritzia%2Fsearch#inspect) |
| [`aritzia/stores`](../models/aritzia/stores.md) | Find boutiques and their hours near a US location. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aritzia%2Fstores#inspect) |
| [`aritzia/suggest`](../models/aritzia/suggest.md) | Before search when the wording is uncertain, or to discover category ids for a term. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aritzia%2Fsuggest#inspect) |

## Quick start

[Preview `aritzia/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=aritzia%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "aritzia/product", "master_id": "131184"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
