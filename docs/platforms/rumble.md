# Rumble API: 6 endpoints with pricing and code examples

Call 6 Rumble endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`rumble/comments`](../models/rumble/comments.md) | List comments and replies for a specific Rumble video URL. Returns author profiles, interaction counts, timestamps, and full comment text. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=rumble%2Fcomments#inspect) |
| [`rumble/profile`](../models/rumble/profile.md) | Fetch channel metadata, user profile metrics, or video details using a direct Rumble URL. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=rumble%2Fprofile#inspect) |
| [`rumble/search`](../models/rumble/search.md) | Search Rumble for videos matching a keyword query. Returns video metadata, author details, engagement counts, and media URLs. | [$0.002084–$0.006252 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=rumble%2Fsearch#inspect) |
| [`rumble/trending`](../models/rumble/trending.md) | List trending videos on Rumble filtered by time period and sorted by engagement metrics. | [$0.002084–$0.006252 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=rumble%2Ftrending#inspect) |
| [`rumble/user-posts`](../models/rumble/user-posts.md) | List video posts and engagement metrics from a specified Rumble channel URL. | [$0.002084–$0.01042 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=rumble%2Fuser-posts#inspect) |
| [`rumble/video`](../models/rumble/video.md) | Look up comprehensive metadata, engagement stats, and uploader details for a specific Rumble video using its web address. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=rumble%2Fvideo#inspect) |

## Quick start

[Preview `rumble/comments` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=rumble%2Fcomments) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "rumble/comments", "url": "https://rumble.com/v7de1j2-coffee-and-justice-fafo-buffet.html"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
