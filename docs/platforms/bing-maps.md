# Bing Maps API: 1 endpoints with pricing and code examples

Call 1 Bing Maps endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[View 1 endpoint with a shared daily allowance](../browse/free-quota.md#quota-bing-maps) · [Check remaining calls](https://sandbaseai.github.io/cli/api-quota/)

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bing-maps/maps`](../models/bing-maps/maps.md) | Search Bing Maps listings around a map center, or look up one entity by id. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=bing-maps%2Fmaps#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=bing-maps%2Fmaps) |

## Quick start

[Preview `bing-maps/maps` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bing-maps%2Fmaps) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bing-maps/maps", "q": "coffee", "cp": "47.6062~-122.3321"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
