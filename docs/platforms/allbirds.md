# Allbirds API: 4 endpoints with pricing and code examples

Call 4 Allbirds endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`allbirds/collections`](../models/allbirds/collections.md) | List curated collection links from the Allbirds US homepage. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=allbirds%2Fcollections#inspect) |
| [`allbirds/details`](../models/allbirds/details.md) | Read substantive product design, materials, sustainability and care sections. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=allbirds%2Fdetails#inspect) |
| [`allbirds/product`](../models/allbirds/product.md) | Read the canonical product profile and source-labelled offer currency; stock is a source snapshot. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=allbirds%2Fproduct#inspect) |
| [`allbirds/variants`](../models/allbirds/variants.md) | Compare published sizes, SKUs, color labels and size-level prices and stock for one product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=allbirds%2Fvariants#inspect) |

## Quick start

[Preview `allbirds/collections` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=allbirds%2Fcollections) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "allbirds/collections"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
