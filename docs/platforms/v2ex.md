# V2EX API: 6 endpoints with pricing and code examples

Call 6 V2EX endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`v2ex/comments`](../models/v2ex/comments.md) | Get all replies from a specific V2EX discussion topic in chronological order using a topic URL or numeric ID. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=v2ex%2Fcomments#inspect) |
| [`v2ex/node-posts`](../models/v2ex/node-posts.md) | List the newest topics from a specific V2EX node using its short name identifier. | [$0.012 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=v2ex%2Fnode-posts#inspect) |
| [`v2ex/post-detail`](../models/v2ex/post-detail.md) | Get detailed metadata and body text for a single V2EX topic using its URL or numeric identifier. | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=v2ex%2Fpost-detail#inspect) |
| [`v2ex/profile`](../models/v2ex/profile.md) | Look up public profile information for a V2EX member using their username or profile URL. | [$0.009 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=v2ex%2Fprofile#inspect) |
| [`v2ex/search`](../models/v2ex/search.md) | Search V2EX forum topics by keyword across all nodes or within a specific category. Returns matching threads with text content, authors,… | [$0.025022 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=v2ex%2Fsearch#inspect) |
| [`v2ex/trending`](../models/v2ex/trending.md) | List current hot discussions on V2EX including titles, post text, node categories, author profiles, and comment counts. Accepts an… | [$0.010791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=v2ex%2Ftrending#inspect) |

## Quick start

[Preview `v2ex/comments` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=v2ex%2Fcomments) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "v2ex/comments", "url": "https://www.v2ex.com/t/1264402"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
