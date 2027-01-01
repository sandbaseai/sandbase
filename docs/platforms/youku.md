# Youku API: 6 endpoints with pricing and code examples

Call 6 Youku endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`youku/channel-feed`](../models/youku/channel-feed.md) | List titles from a selected Youku channel category along with ranking positions, summaries, and artwork links. | [$0.096 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=youku%2Fchannel-feed#inspect) |
| [`youku/episodes`](../models/youku/episodes.md) | Search for episodes of a show on Youku using a title keyword and retrieve episode titles, durations, and playback URLs. | [$0.036 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=youku%2Fepisodes#inspect) |
| [`youku/search-suggest`](../models/youku/search-suggest.md) | Get autocomplete search queries suggested by Youku for a specific keyword. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=youku%2Fsearch-suggest#inspect) |
| [`youku/search-video`](../models/youku/search-video.md) | Search Youku videos by keyword with page-based pagination. Use it to discover videos related to a topic, title, creator, or other search… | [$0.014286 per call](https://sandbaseai.github.io/cli/?model=youku%2Fsearch-video#inspect) |
| [`youku/user-detail`](../models/youku/user-detail.md) | Get a Youku user profile identified by UID. Use it to look up a known account for creator research, profile review, or related video… | [$0.014286 per call](https://sandbaseai.github.io/cli/?model=youku%2Fuser-detail#inspect) |
| [`youku/video-detail`](../models/youku/video-detail.md) | Get details for a Youku video identified by video ID. Use it to look up a known video for content review, cataloging, or subsequent video… | [$0.014286 per call](https://sandbaseai.github.io/cli/?model=youku%2Fvideo-detail#inspect) |

## Quick start

[Preview `youku/channel-feed` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=youku%2Fchannel-feed) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "youku/channel-feed"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
