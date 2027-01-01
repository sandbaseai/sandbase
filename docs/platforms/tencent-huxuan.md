# Tencent Huxuan API: 9 endpoints with pricing and code examples

Call 9 Tencent Huxuan endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tencent-huxuan/finder-publisher-detail`](../models/tencent-huxuan/finder-publisher-detail.md) | Look up account metrics and profile information for a Tencent Video Account creator using their unique app ID. | [$0.071429 per call](https://sandbaseai.github.io/cli/?model=tencent-huxuan%2Ffinder-publisher-detail#inspect) |
| [`tencent-huxuan/finder-publisher-rank-finder-content`](../models/tencent-huxuan/finder-publisher-rank-finder-content.md) | List QQ Huxuan hot Video Account content by month and creator category, with six descending sort metrics and page-number pagination. Use… | [$0.042857 per call](https://sandbaseai.github.io/cli/?model=tencent-huxuan%2Ffinder-publisher-rank-finder-content#inspect) |
| [`tencent-huxuan/finder-publisher-search`](../models/tencent-huxuan/finder-publisher-search.md) | Search or browses QQ Huxuan Video Account creators by optional nickname keyword with page-number pagination. Use it to discover and… | [$0.071429 per call](https://sandbaseai.github.io/cli/?model=tencent-huxuan%2Ffinder-publisher-search#inspect) |
| [`tencent-huxuan/finder-publisher-videos`](../models/tencent-huxuan/finder-publisher-videos.md) | List recent videos from a Tencent Huxuan Video Account creator across a selected date range and content category. | [$0.071429 per call](https://sandbaseai.github.io/cli/?model=tencent-huxuan%2Ffinder-publisher-videos#inspect) |
| [`tencent-huxuan/finder-video-detail`](../models/tencent-huxuan/finder-video-detail.md) | Get performance metrics for an individual QQ Huxuan video using its export identifier. | [$0.071429 per call](https://sandbaseai.github.io/cli/?model=tencent-huxuan%2Ffinder-video-detail#inspect) |
| [`tencent-huxuan/mp-article-detail`](../models/tencent-huxuan/mp-article-detail.md) | Get detailed content and metadata for a single QQ Huxuan official account article using its unique article identifier. | [$0.071429 per call](https://sandbaseai.github.io/cli/?model=tencent-huxuan%2Fmp-article-detail#inspect) |
| [`tencent-huxuan/mp-publisher-articles`](../models/tencent-huxuan/mp-publisher-articles.md) | List articles associated with a Tencent Huxuan Official Account creator across a specified date range. Filter results using title keywords… | [$0.071429 per call](https://sandbaseai.github.io/cli/?model=tencent-huxuan%2Fmp-publisher-articles#inspect) |
| [`tencent-huxuan/mp-publisher-detail`](../models/tencent-huxuan/mp-publisher-detail.md) | Look up profile metrics and account information for a Tencent Huxuan Official Account using its unique app ID. | [$0.071429 per call](https://sandbaseai.github.io/cli/?model=tencent-huxuan%2Fmp-publisher-detail#inspect) |
| [`tencent-huxuan/mp-publisher-search`](../models/tencent-huxuan/mp-publisher-search.md) | Search or browses QQ Huxuan Official Account creators by optional nickname or account keyword with page-number pagination. Use it to… | [$0.071429 per call](https://sandbaseai.github.io/cli/?model=tencent-huxuan%2Fmp-publisher-search#inspect) |

## Quick start

[Preview `tencent-huxuan/finder-publisher-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tencent-huxuan%2Ffinder-publisher-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent-huxuan/finder-publisher-detail", "appId": "sphubNYn8stSgto"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
