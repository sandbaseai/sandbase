# OpenTable API: 1 endpoints with pricing and code examples

Call 1 OpenTable endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`opentable/reviews`](../models/opentable/reviews.md) | Get diner reviews for a restaurant on OpenTable by restaurant ID, with overall and sub-ratings, text, date and diner info. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=opentable%2Freviews#inspect) |

## Quick start

[Preview `opentable/reviews` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=opentable%2Freviews) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "opentable/reviews", "rid": "r/central-park-boathouse-new-york-2"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
