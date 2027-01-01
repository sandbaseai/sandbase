# Tradera API: 3 endpoints with pricing and code examples

Call 3 Tradera endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tradera/categories`](../models/tradera/categories.md) | Before search, to get category_id. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=tradera%2Fcategories#inspect) |
| [`tradera/listing`](../models/tradera/listing.md) | Checking one listing found with search or pasted as a tradera.com link: auction status, what it costs in total, and what shipping to one… | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=tradera%2Flisting#inspect) |
| [`tradera/search`](../models/tradera/search.md) | Finding items on Tradera, or comparing what similar items sold for: set status to sold, which reaches back about four months. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=tradera%2Fsearch#inspect) |

## Quick start

[Preview `tradera/categories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tradera%2Fcategories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tradera/categories", "query": "laptop"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
