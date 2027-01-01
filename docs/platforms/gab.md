# Gab API: 4 endpoints with pricing and code examples

Call 4 Gab endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`gab/post`](../models/gab/post.md) | Get content, author information, media links, and engagement counts for an individual Gab post using its URL. | $0.002084 per run in this example (actual price may vary) |
| [`gab/profile`](../models/gab/profile.md) | Get public profile information and account statistics for a Gab user using their handle or profile URL. | $0.002084 per run in this example (actual price may vary) |
| [`gab/replies`](../models/gab/replies.md) | List replies to a specific Gab post using its URL. | $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) |
| [`gab/user-posts`](../models/gab/user-posts.md) | List timeline posts from a specific Gab user profile by username. Returns post text, timestamps, engagement metrics, media links, and… | $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) |

## Quick start

[Preview `gab/post` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=gab%2Fpost) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gab/post", "url": "https://gab.com/a/posts/116982017666460565"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
