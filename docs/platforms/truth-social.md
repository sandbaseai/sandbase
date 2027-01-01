# Truth Social API: 5 endpoints with pricing and code examples

Call 5 Truth Social endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`truth-social/post`](../models/truth-social/post.md) | Get a single Truth Social post by its URL - text, author, engagement (likes, comments, shares), and timestamp as clean JSON. | variable (reference: $0.0011) |
| [`truth-social/profile`](../models/truth-social/profile.md) | Get a Truth Social account's public profile by handle - display name, bio, follower/following counts, and post count as clean JSON. | variable (reference: $0.0011) |
| [`truth-social/replies`](../models/truth-social/replies.md) | List replies posted by a specific Truth Social account. Provide a username to inspect their reply history along with engagement statistics… | $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) |
| [`truth-social/trending`](../models/truth-social/trending.md) | List currently trending posts on Truth Social along with author profiles, engagement metrics, and attached media using optional pagination… | $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) |
| [`truth-social/user-posts`](../models/truth-social/user-posts.md) | List a Truth Social account's recent posts by handle - text, engagement (likes, comments, shares), and timestamps as clean JSON. | variable (reference: $0.0012) |

## Quick start

[Preview `truth-social/post` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=truth-social%2Fpost) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "truth-social/post", "url": "https://truthsocial.com/@realDonaldTrump/posts/116824551176646175"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
