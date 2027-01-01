# Huya API: 1 endpoints with pricing and code examples

Call 1 Huya endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`huya/profile`](../models/huya/profile.md) | Look up profile information and live streaming status for a Huya streamer using their room ID or room link. | [$0.001249 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=huya%2Fprofile#inspect) |

## Quick start

[Preview `huya/profile` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=huya%2Fprofile) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "huya/profile", "room_id": "660000"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
