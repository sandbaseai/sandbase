# Dongchedi API: 4 endpoints with pricing and code examples

Call 4 Dongchedi endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dongchedi/new-cars`](../models/dongchedi/new-cars.md) | List newly launched or upcoming car models in China by month, including launch dates, series identifiers, and pricing ranges. | [$0.068042 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dongchedi%2Fnew-cars#inspect) |
| [`dongchedi/series-prices`](../models/dongchedi/series-prices.md) | List trim-level vehicle pricing for a specific car model in a Chinese city, including official guide figures, local dealer quotes, and… | [$0.039521 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dongchedi%2Fseries-prices#inspect) |
| [`dongchedi/video-categories`](../models/dongchedi/video-categories.md) | List the standard video categories on Dongchedi along with their default display ranks. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dongchedi%2Fvideo-categories#inspect) |
| [`dongchedi/videos`](../models/dongchedi/videos.md) | List car videos from Dongchedi filtered by category or vehicle model series ID. Each response returns approximately 24 video records with… | [$0.076312 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dongchedi%2Fvideos#inspect) |

## Quick start

[Preview `dongchedi/new-cars` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dongchedi%2Fnew-cars) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dongchedi/new-cars"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
