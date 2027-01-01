# Homes.com API: 1 endpoints with pricing and code examples

Call 1 Homes.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`homes-com/search`](../models/homes-com/search.md) | Get Homes.com listings from a search results URL with address, price, beds, baths, size and listing link. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=homes-com%2Fsearch#inspect) |

## Quick start

[Preview `homes-com/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=homes-com%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "homes-com/search", "url": "https://www.homes.com/austin-tx/"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
