# Dailymotion API: 9 endpoints with pricing and code examples

Call 9 Dailymotion endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dailymotion/channel`](../models/dailymotion/channel.md) | Get profile information, audience metrics, and recent video uploads for any Dailymotion channel using its page URL. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dailymotion%2Fchannel#inspect) |
| [`dailymotion/channel-videos`](../models/dailymotion/channel-videos.md) | List video uploads and metadata from a specified Dailymotion channel URL. | [$0.002084–$0.01042 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=dailymotion%2Fchannel-videos#inspect) |
| [`dailymotion/comments`](../models/dailymotion/comments.md) | List user comments from a Dailymotion video using its public URL. Returns comment text records alongside pagination metadata. | [$0.002084–$0.01042 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=dailymotion%2Fcomments#inspect) |
| [`dailymotion/playlist`](../models/dailymotion/playlist.md) | Retrieve metadata and video entries from a public Dailymotion playlist using its page URL. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dailymotion%2Fplaylist#inspect) |
| [`dailymotion/related-videos`](../models/dailymotion/related-videos.md) | Get suggested videos associated with a specific Dailymotion video link or video ID. | [$0.004896 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dailymotion%2Frelated-videos#inspect) |
| [`dailymotion/search`](../models/dailymotion/search.md) | Search Dailymotion videos by keyword with optional filters for upload window and sorting criteria. | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=dailymotion%2Fsearch#inspect) |
| [`dailymotion/trending`](../models/dailymotion/trending.md) | List trending videos on Dailymotion filtered by country, language, or content category. | [$0.00575 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dailymotion%2Ftrending#inspect) |
| [`dailymotion/user-playlists`](../models/dailymotion/user-playlists.md) | List public playlists for a designated Dailymotion user using their profile URL, username, or channel ID. | [$0.00575 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dailymotion%2Fuser-playlists#inspect) |
| [`dailymotion/video`](../models/dailymotion/video.md) | Get metadata, engagement metrics, and channel information for a Dailymotion video using its page URL. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dailymotion%2Fvideo#inspect) |

## Quick start

[Preview `dailymotion/channel` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dailymotion%2Fchannel) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dailymotion/channel", "url": "https://www.dailymotion.com/euronews-en"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
