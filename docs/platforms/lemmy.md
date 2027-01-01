# Lemmy API: 14 endpoints with pricing and code examples

Call 14 Lemmy endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`lemmy/comment-detail`](../models/lemmy/comment-detail.md) | Get metadata and content for a single Lemmy comment using its ID or link. Returns the comment text, vote scores, reply counts, and author… | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lemmy%2Fcomment-detail#inspect) |
| [`lemmy/comment-replies`](../models/lemmy/comment-replies.md) | Get a Lemmy comment and its nested replies up to eight levels deep using a comment ID or link. | [$0.004791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lemmy%2Fcomment-replies#inspect) |
| [`lemmy/comments`](../models/lemmy/comments.md) | List comments from posts within a specified Lemmy community. It accepts a community name and optional parameters for instance, sort order,… | [$0.002084–$0.04168 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=lemmy%2Fcomments#inspect) |
| [`lemmy/communities`](../models/lemmy/communities.md) | List communities discovered or hosted by a Lemmy instance with engagement statistics and metadata. Filter by scope and sort by activity… | [$0.006 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lemmy%2Fcommunities#inspect) |
| [`lemmy/community`](../models/lemmy/community.md) | List posts from a specified Lemmy community with sorting and pagination options. Accepts community names or cross-instance identifiers in… | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=lemmy%2Fcommunity#inspect) |
| [`lemmy/community-detail`](../models/lemmy/community-detail.md) | Look up metadata, membership stats, and moderation rosters for a specific Lemmy community using its handle and server name. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lemmy%2Fcommunity-detail#inspect) |
| [`lemmy/federated-instances`](../models/lemmy/federated-instances.md) | List the servers that a Lemmy instance links to or blocks, with filtering options for domain keywords. | [$0.012605 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lemmy%2Ffederated-instances#inspect) |
| [`lemmy/feed`](../models/lemmy/feed.md) | List posts from a Lemmy instance feed with options to filter by sort order and score time window. | [$0.002084–$0.01042 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=lemmy%2Ffeed#inspect) |
| [`lemmy/post-comments`](../models/lemmy/post-comments.md) | List comments on a specific Lemmy post, including replies, author profiles, and vote counts. Requires a post ID or full post link. | [$0.004188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lemmy%2Fpost-comments#inspect) |
| [`lemmy/post-detail`](../models/lemmy/post-detail.md) | Get detailed information about an individual Lemmy post, including vote counts, community data, author metadata, and cross-posts, using a… | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lemmy%2Fpost-detail#inspect) |
| [`lemmy/profile`](../models/lemmy/profile.md) | Look up account metadata for a Lemmy user, including bio, activity counts, and recent posts and comments. Requires a username or profile… | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lemmy%2Fprofile#inspect) |
| [`lemmy/search`](../models/lemmy/search.md) | Search Lemmy posts across federated instances by keyword. Returns matching posts with engagement metrics, community details, and author… | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=lemmy%2Fsearch#inspect) |
| [`lemmy/user-comments`](../models/lemmy/user-comments.md) | List comments submitted by a specified Lemmy user across federated communities. Takes a username with its server or a profile link. | [$0.004188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lemmy%2Fuser-comments#inspect) |
| [`lemmy/user-posts`](../models/lemmy/user-posts.md) | List submissions submitted by a specific Lemmy user across federated instances. Accepts a username or profile URL and returns posts with… | [$0.006 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lemmy%2Fuser-posts#inspect) |

## Quick start

[Preview `lemmy/comment-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=lemmy%2Fcomment-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lemmy/comment-detail", "comment_id": "30561697"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
