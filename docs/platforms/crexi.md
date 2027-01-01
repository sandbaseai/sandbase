# Crexi API: 2 endpoints with pricing and code examples

Call 2 Crexi endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`crexi/property-detail`](../models/crexi/property-detail.md) | Retrieve comprehensive listing details, pricing, location data, and property attributes for a specific commercial listing on Crexi using… | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=crexi%2Fproperty-detail#inspect) |
| [`crexi/search`](../models/crexi/search.md) | Search Crexi commercial real estate listings by location, keyword, property type, or price range. Returns property details including… | [$0.002084–$0.01042 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=crexi%2Fsearch#inspect) |

## Quick start

[Preview `crexi/property-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=crexi%2Fproperty-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crexi/property-detail", "url": "https://www.crexi.com/properties/2592583"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
