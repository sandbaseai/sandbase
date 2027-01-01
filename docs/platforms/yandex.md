# Yandex API: 6 endpoints with pricing and code examples

Call 6 Yandex endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`yandex/images`](../models/yandex/images.md) | Yandex Images results for a keyword: image URLs, thumbnails, sizes and source pages. | [$0.015 per call](https://sandbaseai.github.io/cli/?model=yandex%2Fimages#inspect) |
| [`yandex/market`](../models/yandex/market.md) | Search e-commerce product listings on Yandex Market using keywords, price thresholds, and location parameters. Returns item titles,… | [$0.033584–$0.16792 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=yandex%2Fmarket#inspect) |
| [`yandex/reverse-image`](../models/yandex/reverse-image.md) | Search Yandex with an image link to retrieve web pages containing the picture, alternative resolutions, and visually similar results. | [variable (reference: $0.0014)](https://sandbaseai.github.io/cli/?model=yandex%2Freverse-image#inspect) |
| [`yandex/reviews`](../models/yandex/reviews.md) | List customer reviews, star ratings, and author details for locations on Yandex Maps using a place URL or business ID. | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=yandex%2Freviews#inspect) |
| [`yandex/search`](../models/yandex/search.md) | Get Yandex web results for a query with organic results and pagination, localized by Yandex domain, region and language. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=yandex%2Fsearch#inspect) |
| [`yandex/videos`](../models/yandex/videos.md) | Yandex Videos results for a keyword: titles, thumbnails, durations and source sites. | [$0.015 per call](https://sandbaseai.github.io/cli/?model=yandex%2Fvideos#inspect) |

## Quick start

[Preview `yandex/images` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=yandex%2Fimages) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yandex/images", "text": "coffee"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
