# Baidu Maps API: 2 endpoints with pricing and code examples

Call 2 Baidu Maps endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`baidu-maps/place-detail`](../models/baidu-maps/place-detail.md) | Get detailed information about a single place on Baidu Maps using its 24-character identifier or URL. | [$0.014125 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=baidu-maps%2Fplace-detail#inspect) |
| [`baidu-maps/search`](../models/baidu-maps/search.md) | Search Baidu Maps for businesses and locations by city and keyword. Returns names, addresses, phone numbers, categories, opening hours,… | [$0.007209 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=baidu-maps%2Fsearch#inspect) |

## Quick start

[Preview `baidu-maps/place-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=baidu-maps%2Fplace-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "baidu-maps/place-detail", "place_id": "3d23d6ea66a11855c17da23a"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
