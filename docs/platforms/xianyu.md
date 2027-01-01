# Xianyu API: 9 endpoints with pricing and code examples

Call 9 Xianyu endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`xianyu/channel-feed`](../models/xianyu/channel-feed.md) | List items featured in specific Xianyu home-page category channels such as digital goods, fashion, or anime collectibles. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=xianyu%2Fchannel-feed#inspect) |
| [`xianyu/home-feed`](../models/xianyu/home-feed.md) | List current recommended items from the Xianyu home feed, with an optional count limit. | [$0.002979 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=xianyu%2Fhome-feed#inspect) |
| [`xianyu/item/detail`](../models/xianyu/item/detail.md) | Get a Xianyu (Goofish) second-hand listing by item ID: title, price, description, images, seller and location. | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=xianyu%2Fitem%2Fdetail#inspect) |
| [`xianyu/search-suggest`](../models/xianyu/search-suggest.md) | Get autocomplete suggestions displayed in the Xianyu search box for a specified keyword. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=xianyu%2Fsearch-suggest#inspect) |
| [`xianyu/search/items`](../models/xianyu/search/items.md) | Search Xianyu (Goofish) second-hand listings by keyword, sorted by activity, recency, seller credit or price. | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=xianyu%2Fsearch%2Fitems#inspect) |
| [`xianyu/seller-info`](../models/xianyu/seller-info.md) | Get public profile details, reputation scores, and listing metrics for a specific Xianyu seller using their seller ID or profile link. | [$0.004791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=xianyu%2Fseller-info#inspect) |
| [`xianyu/seller-items`](../models/xianyu/seller-items.md) | List active items currently on sale for a specific Xianyu seller using their seller ID or profile URL. | [$0.002979 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=xianyu%2Fseller-items#inspect) |
| [`xianyu/seller-reviews`](../models/xianyu/seller-reviews.md) | List reviews received by a Xianyu seller along with author details, impression tags, and review tab counts using a seller ID or profile URL. | [$0.024 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=xianyu%2Fseller-reviews#inspect) |
| [`xianyu/trending-searches`](../models/xianyu/trending-searches.md) | List current rotating suggested search keywords from the Xianyu search box alongside their rank order using an optional limit parameter. | [$0.001209 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=xianyu%2Ftrending-searches#inspect) |

## Quick start

[Preview `xianyu/channel-feed` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=xianyu%2Fchannel-feed) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xianyu/channel-feed", "channel": "digital"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
