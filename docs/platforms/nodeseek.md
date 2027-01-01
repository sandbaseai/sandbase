# NodeSeek API: 5 endpoints with pricing and code examples

Call 5 NodeSeek endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nodeseek/category-posts`](../models/nodeseek/category-posts.md) | List posts from a specific NodeSeek category using its category slug or identifier. | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=nodeseek%2Fcategory-posts#inspect) |
| [`nodeseek/comments`](../models/nodeseek/comments.md) | List replies from a NodeSeek post in chronological floor order using a post URL or post ID. | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=nodeseek%2Fcomments#inspect) |
| [`nodeseek/latest-posts`](../models/nodeseek/latest-posts.md) | List the newest posts across NodeSeek in reverse chronological order with optional pagination. Each entry includes metadata such as post… | [$0.001188–$0.00594 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=nodeseek%2Flatest-posts#inspect) |
| [`nodeseek/post-detail`](../models/nodeseek/post-detail.md) | Get detailed metadata and the full body text of a NodeSeek discussion thread using its URL or numerical ID. | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=nodeseek%2Fpost-detail#inspect) |
| [`nodeseek/profile`](../models/nodeseek/profile.md) | Look up public profile metrics and account attributes for a NodeSeek user using their user identifier or space link. | [$0.009 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=nodeseek%2Fprofile#inspect) |

## Quick start

[Preview `nodeseek/category-posts` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nodeseek%2Fcategory-posts) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nodeseek/category-posts", "category": "daily"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
