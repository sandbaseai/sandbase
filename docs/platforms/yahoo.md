# Yahoo API: 4 endpoints with pricing and code examples

Call 4 Yahoo endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`yahoo/images`](../models/yahoo/images.md) | Yahoo Images results for a keyword: image URLs, thumbnails, sizes and source pages. | [$0.015 per call](https://sandbaseai.github.io/cli/?model=yahoo%2Fimages#inspect) |
| [`yahoo/search`](../models/yahoo/search.md) | Get Yahoo web results for a query with organic results, related searches and pagination, localized by domain and language. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=yahoo%2Fsearch#inspect) |
| [`yahoo/trends`](../models/yahoo/trends.md) | List trending searches on Yahoo right now, with topic, related links and videos. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=yahoo%2Ftrends#inspect) |
| [`yahoo/videos`](../models/yahoo/videos.md) | Yahoo Videos results for a keyword: titles, thumbnails, durations and source sites. | [$0.015 per call](https://sandbaseai.github.io/cli/?model=yahoo%2Fvideos#inspect) |

## Quick start

[Preview `yahoo/images` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=yahoo%2Fimages) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yahoo/images", "p": "coffee"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
