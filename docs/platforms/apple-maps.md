# Apple Maps API: 3 endpoints with pricing and code examples

Call 3 Apple Maps endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`apple-maps/place`](../models/apple-maps/place.md) | Get an Apple Maps place by MUID with name, category, rating, address, phone, website, hours and coordinates. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=apple-maps%2Fplace#inspect) |
| [`apple-maps/search`](../models/apple-maps/search.md) | Search places on Apple Maps by keyword and location, with name, category, rating, address, phone, hours and coordinates. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=apple-maps%2Fsearch#inspect) |
| [`apple-maps/search-suggest`](../models/apple-maps/search-suggest.md) | Look up query completions and place recommendations for search terms on Apple Maps. | [$0.0015 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=apple-maps%2Fsearch-suggest#inspect) |

## Quick start

[Preview `apple-maps/place` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=apple-maps%2Fplace) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "apple-maps/place", "muid": "<muid>"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
