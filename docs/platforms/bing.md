# Bing API: 8 endpoints with pricing and code examples

Call 8 Bing endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bing/copilot`](../models/bing/copilot.md) | Bing Copilot's conversational answer to a prompt, with the text blocks and cited references. | [$0.015 per call](https://sandbaseai.github.io/cli/?model=bing%2Fcopilot#inspect) |
| [`bing/images`](../models/bing/images.md) | Bing Images results for a keyword: image URLs, thumbnails, titles, sizes and source pages. | [$0.015 per call](https://sandbaseai.github.io/cli/?model=bing%2Fimages#inspect) |
| [`bing/maps-place-detail`](../models/bing/maps-place-detail.md) | Get location profiles, contact details, operating hours, and third-party ratings from Bing Maps using a business place ID or URL. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=bing%2Fmaps-place-detail#inspect) |
| [`bing/maps-search`](../models/bing/maps-search.md) | Search for local businesses and venues on Bing Maps using a query keyword and optional coordinates. Returns location details including… | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=bing%2Fmaps-search#inspect) |
| [`bing/news`](../models/bing/news.md) | Search Bing News by keyword and get headlines with source, date, snippet and thumbnail, filtered by freshness and market. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=bing%2Fnews#inspect) |
| [`bing/reverse-image`](../models/bing/reverse-image.md) | Search Bing Visual Search with an image URL and get visually similar images, pages that contain the image and related searches. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=bing%2Freverse-image#inspect) |
| [`bing/search`](../models/bing/search.md) | Get Bing web results for a query with organic results, answer boxes, related searches and pagination, localized by market and country. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=bing%2Fsearch#inspect) |
| [`bing/videos`](../models/bing/videos.md) | Bing Videos results for a keyword: titles, thumbnails, durations, views and source sites. | [$0.015 per call](https://sandbaseai.github.io/cli/?model=bing%2Fvideos#inspect) |

## Quick start

[Preview `bing/copilot` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bing%2Fcopilot) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bing/copilot", "q": "what is the capital of france"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
