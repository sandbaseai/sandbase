# Thorlabs API: 3 endpoints with pricing and code examples

Call 3 Thorlabs endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`thorlabs/categories`](../models/thorlabs/categories.md) | Start here to discover the catalogue structure; feed child slugs of kind 'category' back into categories and slugs of kind 'family' into… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=thorlabs%2Fcategories#inspect) |
| [`thorlabs/family`](../models/thorlabs/family.md) | After categories returns a child of kind 'family', or for any pasted thorlabs.com family page URL such as… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=thorlabs%2Ffamily#inspect) |
| [`thorlabs/product`](../models/thorlabs/product.md) | Get Thorlabs product specifications, regional warehouse inventory, CAD files, and compliance data using a part number or product page URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=thorlabs%2Fproduct#inspect) |

## Quick start

[Preview `thorlabs/categories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=thorlabs%2Fcategories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "thorlabs/categories"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
