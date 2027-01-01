# Tumblr API: 8 endpoints with pricing and code examples

Call 8 Tumblr endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tumblr/community-search`](../models/tumblr/community-search.md) | Search Tumblr communities by keyword and retrieve matching groups alongside their member counts. | [$0.002521 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=tumblr%2Fcommunity-search#inspect) |
| [`tumblr/post-detail`](../models/tumblr/post-detail.md) | Get detailed content and engagement metrics for a single Tumblr post using its URL or identifier. Returns the full text, media links,… | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=tumblr%2Fpost-detail#inspect) |
| [`tumblr/post-notes`](../models/tumblr/post-notes.md) | List the most recent likes, reblogs, and replies for a specific Tumblr post using its URL or post identifier. | [$0.06 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=tumblr%2Fpost-notes#inspect) |
| [`tumblr/profile`](../models/tumblr/profile.md) | Look up public profile metadata and blog information for a Tumblr username. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=tumblr%2Fprofile#inspect) |
| [`tumblr/search`](../models/tumblr/search.md) | Search Tumblr posts by keyword with optional filtering by post format. Returns matching posts alongside a token for retrieving subsequent… | [$0.054–$0.54 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tumblr%2Fsearch#inspect) |
| [`tumblr/tag`](../models/tumblr/tag.md) | List public Tumblr posts associated with a specific tag or hashtag. Filter results by post format including text, photo, video, quote,… | [$0.019188–$0.19188 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tumblr%2Ftag#inspect) |
| [`tumblr/trending`](../models/tumblr/trending.md) | Get posts currently trending on Tumblr's Explore page with their like, reblog, and reply totals. Accepts an optional limit parameter to… | [$0.010062 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=tumblr%2Ftrending#inspect) |
| [`tumblr/user-posts`](../models/tumblr/user-posts.md) | List public posts from a specific Tumblr blog by username. Filter entries by post type and page through historical content. | [$0.019188–$0.057564 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tumblr%2Fuser-posts#inspect) |

## Quick start

[Preview `tumblr/community-search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tumblr%2Fcommunity-search) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tumblr/community-search", "keyword": "art"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
