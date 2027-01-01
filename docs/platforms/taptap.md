# TapTap API: 3 endpoints with pricing and code examples

Call 3 TapTap endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`taptap/app-detail`](../models/taptap/app-detail.md) | Look up comprehensive metadata for a specific TapTap game listing using its numeric ID or page link. | [$0.002313 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=taptap%2Fapp-detail#inspect) |
| [`taptap/reviews`](../models/taptap/reviews.md) | Get player reviews for a TapTap game by providing a game ID or page link. Returns review text, scores, playtime, device details, and… | [$0.022563 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=taptap%2Freviews#inspect) |
| [`taptap/top-chart`](../models/taptap/top-chart.md) | List top-ranking games from TapTap charts based on hot downloads, pre-registrations, player count, or new releases. | [$0.012063 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=taptap%2Ftop-chart#inspect) |

## Quick start

[Preview `taptap/app-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=taptap%2Fapp-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "taptap/app-detail", "app_id": "168332"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
