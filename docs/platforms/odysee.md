# Odysee API: 14 endpoints with pricing and code examples

Call 14 Odysee endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`odysee/category-videos`](../models/odysee/category-videos.md) | List featured videos from Odysee channels organized by category and language. | [$0.018 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=odysee%2Fcategory-videos#inspect) |
| [`odysee/channel-search`](../models/odysee/channel-search.md) | Search Odysee channels matching a keyword to retrieve channel profiles, follower counts, and descriptions. Each query returns up to 20… | [$0.018 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=odysee%2Fchannel-search#inspect) |
| [`odysee/comments`](../models/odysee/comments.md) | List comments and thread replies for an Odysee video using its unique video identifier. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=odysee%2Fcomments#inspect) |
| [`odysee/livestreams`](../models/odysee/livestreams.md) | List active live streams on Odysee sorted by current viewer count in descending order. Takes an optional page token to navigate additional… | [$0.018 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=odysee%2Flivestreams#inspect) |
| [`odysee/playlists`](../models/odysee/playlists.md) | List video playlists on Odysee filtered by channel username or topic tag, with support for trending, newest, and support-based sort orders. | [$0.011749 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=odysee%2Fplaylists#inspect) |
| [`odysee/related-videos`](../models/odysee/related-videos.md) | Get a list of up to 30 videos related to a target video using its ID and title. Results include video metadata, channel information, and… | [$0.027 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=odysee%2Frelated-videos#inspect) |
| [`odysee/search`](../models/odysee/search.md) | Search for videos on Odysee by keyword and retrieve metadata including channel details, durations, and view counts. | [$0.002084–$0.006252 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=odysee%2Fsearch#inspect) |
| [`odysee/superchats`](../models/odysee/superchats.md) | List tip-backed comments and hyperchats for an Odysee video using its video identifier. Returns comment text, author channel details,… | [$0.018 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=odysee%2Fsuperchats#inspect) |
| [`odysee/tag`](../models/odysee/tag.md) | List content posts matching a specified tag from Odysee. Accepts a tag name with optional sort and pagination parameters. | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=odysee%2Ftag#inspect) |
| [`odysee/trending`](../models/odysee/trending.md) | List currently trending videos on Odysee along with titles, channel information, durations, and tags. | [$0.002084–$0.006252 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=odysee%2Ftrending#inspect) |
| [`odysee/user-live`](../models/odysee/user-live.md) | Check whether an Odysee channel is currently broadcasting live using its handle, URL, or channel ID. Returns playback links, start times,… | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=odysee%2Fuser-live#inspect) |
| [`odysee/user-posts`](../models/odysee/user-posts.md) | List content posts from a specified Odysee channel identifier. Returns item details such as video titles, view metrics, duration, tags,… | [$0.048–$0.48 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=odysee%2Fuser-posts#inspect) |
| [`odysee/video`](../models/odysee/video.md) | Look up metadata and channel information for a single Odysee video using its web link or LBRY address. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=odysee%2Fvideo#inspect) |
| [`odysee/video-stream`](../models/odysee/video-stream.md) | Get the direct media stream URL for an Odysee video using its web link or LBRY URI. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=odysee%2Fvideo-stream#inspect) |

## Quick start

[Preview `odysee/category-videos` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=odysee%2Fcategory-videos) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "odysee/category-videos", "category": "technology"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
