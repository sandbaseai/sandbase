# Snapchat API: 6 endpoints with pricing and code examples

Call 6 Snapchat endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`snapchat/highlights`](../models/snapchat/highlights.md) | Get permanent Story highlights from a Snapchat profile using a username or profile URL. | [$0.002459 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=snapchat%2Fhighlights#inspect) |
| [`snapchat/profile`](../models/snapchat/profile.md) | Fetch a Snapchat user's public profile by username: display name, bio, subscriber count, and recent public content. | [variable (reference: $0.0011)](https://sandbaseai.github.io/cli/?model=snapchat%2Fprofile#inspect) |
| [`snapchat/spotlight`](../models/snapchat/spotlight.md) | Get metadata, engagement statistics, and media links for a public Snapchat Spotlight post using its URL or video identifier. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=snapchat%2Fspotlight#inspect) |
| [`snapchat/stories`](../models/snapchat/stories.md) | Retrieve currently active public stories for a given Snapchat creator using their username or profile URL. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=snapchat%2Fstories#inspect) |
| [`snapchat/user-posts`](../models/snapchat/user-posts.md) | List public Spotlight videos and clip metrics from a specified Snapchat creator profile. Provide a handle or profile URL to view video… | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=snapchat%2Fuser-posts#inspect) |
| [`snapchat/video`](../models/snapchat/video.md) | Look up metadata, media links, and engagement metrics for a public Snapchat Spotlight video using its URL. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=snapchat%2Fvideo#inspect) |

## Quick start

[Preview `snapchat/highlights` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=snapchat%2Fhighlights) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "snapchat/highlights", "username": "mrbeast"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
