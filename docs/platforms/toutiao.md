# Toutiao API: 12 endpoints with pricing and code examples

Call 12 Toutiao endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[View 2 endpoints with a shared daily allowance](../browse/free-quota.md#quota-toutiao) · [Check remaining calls](https://sandbaseai.github.io/cli/api-quota/)

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`toutiao/app/article-info`](../models/toutiao/app/article-info.md) | Returns details and interface settings for a specified Toutiao post. Provide the post ID to inspect article properties and action settings. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=toutiao%2Fapp%2Farticle-info#inspect) |
| [`toutiao/app/comments`](../models/toutiao/app/comments.md) | Returns user comments and interaction metrics for a specific Toutiao post. Results can be paginated through comment batches using an… | [$0.001 per call](https://sandbaseai.github.io/cli/?model=toutiao%2Fapp%2Fcomments#inspect) |
| [`toutiao/app/user-id`](../models/toutiao/app/user-id.md) | Resolves a Toutiao user profile URL into numeric and secure user identifiers. Returns the user ID and sec_user_id associated with the… | [$0.001 per call](https://sandbaseai.github.io/cli/?model=toutiao%2Fapp%2Fuser-id#inspect) |
| [`toutiao/app/user-info`](../models/toutiao/app/user-info.md) | Get a Toutiao (Jinri Toutiao) user profile by user ID: name, bio, avatar, follower, following and like counts, and content tabs. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=toutiao%2Fapp%2Fuser-info#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=toutiao%2Fapp%2Fuser-info) |
| [`toutiao/app/video-info`](../models/toutiao/app/video-info.md) | Returns detailed information for a specified Toutiao video using its post identifier. Useful for retrieving metadata and content status… | [$0.001 per call](https://sandbaseai.github.io/cli/?model=toutiao%2Fapp%2Fvideo-info#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=toutiao%2Fapp%2Fvideo-info) |
| [`toutiao/comment-replies`](../models/toutiao/comment-replies.md) | List nested replies under a specific top-level Toutiao comment using its comment ID. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=toutiao%2Fcomment-replies#inspect) |
| [`toutiao/hot`](../models/toutiao/hot.md) | List current trending topics and articles from Toutiao, including ranks, hot values, and category labels. Accepts an optional limit… | [$0.009959 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=toutiao%2Fhot#inspect) |
| [`toutiao/profile-search`](../models/toutiao/profile-search.md) | Search and list posts from a specific Toutiao user profile using keywords and a profile identifier. | [$0.001–$0.005 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=toutiao%2Fprofile-search#inspect) |
| [`toutiao/search`](../models/toutiao/search.md) | Search Toutiao web articles by keyword. Use it to discover relevant articles for topic research, media monitoring, or source collection. | [$0.071429 per call](https://sandbaseai.github.io/cli/?model=toutiao%2Fsearch#inspect) |
| [`toutiao/user-posts`](../models/toutiao/user-posts.md) | Retrieve posts, articles, and videos from a specific Toutiao user profile using their secUid token or profile URL. Filter content by feed… | [$0.001–$0.005 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=toutiao%2Fuser-posts#inspect) |
| [`toutiao/web/article-info`](../models/toutiao/web/article-info.md) | Returns detailed post information and interface action settings for a specified Toutiao article based on its unique post identifier. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=toutiao%2Fweb%2Farticle-info#inspect) |
| [`toutiao/web/video-info`](../models/toutiao/web/video-info.md) | Returns detailed information for a specified Toutiao video post. Retrieve post metadata and related video attributes using a valid post… | [$0.001 per call](https://sandbaseai.github.io/cli/?model=toutiao%2Fweb%2Fvideo-info#inspect) |

## Quick start

[Preview `toutiao/app/article-info` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=toutiao%2Fapp%2Farticle-info) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "toutiao/app/article-info", "group_id": "7450114952884503059"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
