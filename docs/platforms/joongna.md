# Joongna API: 3 endpoints with pricing and code examples

Call 3 Joongna endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`web-joongna/categories`](../models/web-joongna/categories.md) | Finding the category_id for search. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=web-joongna%2Fcategories#inspect) |
| [`web-joongna/listing`](../models/web-joongna/listing.md) | Checking whether one listing is still for sale, and its condition, configuration, shipping and photos. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=web-joongna%2Flisting#inspect) |
| [`web-joongna/search`](../models/web-joongna/search.md) | Finding used goods for sale in Korea, or asking prices of a model including listings marked sold. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=web-joongna%2Fsearch#inspect) |

## Quick start

[Preview `web-joongna/categories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=web-joongna%2Fcategories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "web-joongna/categories"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
