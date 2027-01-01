# Juejin API: 4 endpoints with pricing and code examples

Call 4 Juejin endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`juejin/article-detail`](../models/juejin/article-detail.md) | Get full article content, metadata, and author information from Juejin using an article URL or ID. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=juejin%2Farticle-detail#inspect) |
| [`juejin/articles`](../models/juejin/articles.md) | List recommended articles from Juejin's main feed with rank, engagement metrics, and author details using cursor-based pagination. | [$0.021584 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=juejin%2Farticles#inspect) |
| [`juejin/comments`](../models/juejin/comments.md) | List comments from a Juejin article by providing the article URL or article ID. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=juejin%2Fcomments#inspect) |
| [`juejin/search`](../models/juejin/search.md) | Search Juejin articles by keyword with rankings, engagement metrics, and tag metadata. Supports sorting by relevance, latest, or popular. | [$0.024 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=juejin%2Fsearch#inspect) |

## Quick start

[Preview `juejin/article-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=juejin%2Farticle-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "juejin/article-detail", "url": "https://juejin.cn/post/7714118505072017408"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
