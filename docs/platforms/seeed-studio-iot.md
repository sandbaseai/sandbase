# Seeed Studio IoT & API: 3 endpoints with pricing and code examples

Call 3 Seeed Studio IoT & endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`seeedstudio/get-category-products`](../models/seeedstudio/get-category-products.md) | Listing all Grove sensors (2421), XIAO boards (2428), or other products in a known Seeed Studio category. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=seeedstudio%2Fget-category-products#inspect) |
| [`seeedstudio/list-categories`](../models/seeedstudio/list-categories.md) | Discovering Seeed Studio category IDs and product counts for IoT modules, Grove sensors, SBCs, and edge-AI lines. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=seeedstudio%2Flist-categories#inspect) |
| [`seeedstudio/search-products`](../models/seeedstudio/search-products.md) | Finding XIAO boards, Grove sensors, reComputer Jetson edge-AI devices, LoRaWAN gateways, or IoT modules on seeedstudio.com. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=seeedstudio%2Fsearch-products#inspect) |

## Quick start

[Preview `seeedstudio/get-category-products` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=seeedstudio%2Fget-category-products) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "seeedstudio/get-category-products", "category_id": "2421"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
