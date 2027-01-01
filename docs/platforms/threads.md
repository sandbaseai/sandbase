# Threads API: 32 endpoints with pricing and code examples

Call 32 Threads endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Threads in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Threads%22) · Add keywords or filter by type and price. No API key required.

[View 4 endpoints with a shared daily allowance](../browse/free-quota.md#quota-threads) · [Check remaining calls](https://sandbaseai.github.io/cli/api-quota/)

| Endpoint | What it does | Price |
|---|---|---|
| [`threads/communities`](../models/threads/communities.md) | List ranked topic communities on Threads along with member counts, icons, and rankings using page-based navigation tokens. | $0.001 per run in this example (actual price may vary) |
| [`threads/engagement`](../models/threads/engagement.md) | Get aggregate interaction metrics, posting frequency, and top-performing posts for a Threads profile using their handle or profile URL. | $0.001 per run in this example (actual price may vary) |
| [`threads/feed`](../models/threads/feed.md) | Retrieve recommended posts from the Threads feed with engagement metrics, author details, and attached media assets. | $0.001 per run in this example (actual price may vary) |
| [`threads/followers`](../models/threads/followers.md) | Retrieve aggregate follower counts, following numbers, and profile status metrics for a specified Threads handle. | $0.001 per run in this example (actual price may vary) |
| [`threads/followers-list`](../models/threads/followers-list.md) | List recent followers for a specified Threads profile using a username or profile URL. | $0.001188 per run in this example (actual price may vary) |
| [`threads/following-list`](../models/threads/following-list.md) | List accounts followed by a specific Threads profile using their username or profile URL. | $0.001188 per run in this example (actual price may vary) |
| [`threads/location-posts`](../models/threads/location-posts.md) | List posts tagged with a specific location ID on Threads, with options to sort by popularity or recency. | $0.001 per run in this example (actual price may vary) |
| [`threads/post-activity`](../models/threads/post-activity.md) | List user interactions such as likes, reposts, and quotes for a given Threads post URL. | $0.001896 per run in this example (actual price may vary) |
| [`threads/posts-batch`](../models/threads/posts-batch.md) | Get post details, engagement counts, author metadata, and media links for multiple Threads posts using a list of post URLs. | $0.001 per run in this example (actual price may vary) |
| [`threads/profiles-batch`](../models/threads/profiles-batch.md) | Get profile metadata, follower metrics, and topic tags for multiple Threads accounts at once using an array of usernames or profile URLs. | $0.001 per run in this example (actual price may vary) |
| [`threads/search-suggest`](../models/threads/search-suggest.md) | Look up keyword suggestions, related topics, and matching user profiles for a search query on Threads. | $0.001 per run in this example (actual price may vary) |
| [`threads/suggested-profiles`](../models/threads/suggested-profiles.md) | List suggested user profiles on Threads alongside their account metrics. Accepts an optional pagination token to fetch additional… | $0.001 per run in this example (actual price may vary) |
| [`threads/thread`](../models/threads/thread.md) | Retrieve all connected posts in a conversation thread on Threads from a post URL. | $0.001 per run in this example (actual price may vary) |
| [`threads/topic-posts`](../models/threads/topic-posts.md) | List posts tagged with a specific topic or community on Threads. Filter results by topic name and sort by popularity or recency. | $0.001 per run in this example (actual price may vary) |
| [`threads/trend-posts`](../models/threads/trend-posts.md) | List public Threads posts associated with a specific trending topic using its trend identifier and keyword. | $0.001 per run in this example (actual price may vary) |
| [`threads/trending`](../models/threads/trending.md) | List active trending topics, keywords, and discussion summaries on Threads without requiring input parameters. | $0.001 per run in this example (actual price may vary) |
| [`threads/user-media`](../models/threads/user-media.md) | List media-focused posts including images, carousels, and videos from a targeted Threads account. | $0.001 per run in this example (actual price may vary) |
| [`threads/web/post-detail`](../models/threads/web/post-detail.md) | Returns detailed information for a specific Threads post using its numeric ID. Call this endpoint to inspect post content and metadata… | $0.002 per call |
| [`threads/web/post-detail-v2`](../models/threads/web/post-detail-v2.md) | Returns detailed information for a specific Threads post. Queries can be performed using either a full post link or a post short code as… | $0.002 per call |
| [`threads/web/post-detail-v3`](../models/threads/web/post-detail-v3.md) | Get core text content and engagement metrics for a Threads post using its full URL. Returns flat fields including like, reply, repost, and… | $0.002 per call |
| [`threads/web/post-detail-v4`](../models/threads/web/post-detail-v4.md) | Get comprehensive data for a public Threads post by providing its numeric ID, short code, or web URL. The response includes post content,… | $0.002 per call |
| [`threads/web/search-posts-v2`](../models/threads/web/search-posts-v2.md) | Search top posts on Threads by keyword, exact phrase, and custom timestamp ranges. | $0.004 per call |
| [`threads/web/search-profiles`](../models/threads/web/search-profiles.md) | Searches Threads user profiles based on a specified text query string. Returns matching user accounts and profile information from the… | $0.003 per call |
| [`threads/web/search-profiles-v2`](../models/threads/web/search-profiles-v2.md) | Search Threads profiles by keyword. Returns matching user accounts with their profile identifiers, display names, verification status, and… | $0.004 per call |
| [`threads/web/search-recent`](../models/threads/web/search-recent.md) | Searches recent public Threads posts matching a specified keyword or hashtag. | $0.002 per call (free daily quota) |
| [`threads/web/search-recent-v2`](../models/threads/web/search-recent-v2.md) | Search recent Threads posts grouped into thread structures using keywords or exact phrases. Returns thread items, post text, author… | $0.004 per call |
| [`threads/web/search-top-v2`](../models/threads/web/search-top-v2.md) | Search top Threads posts grouped by conversation thread using keywords and time filters. | $0.004 per call |
| [`threads/web/user-info`](../models/threads/web/user-info.md) | Get a Threads (Meta) user profile by username: name, bio, follower count and verification status. | $0.002 per call (free daily quota) |
| [`threads/web/user-info-by-id`](../models/threads/web/user-info-by-id.md) | Returns detailed Threads user profile information based on a specified user ID. Ideal for retrieving public account metadata directly… | $0.002 per call (free daily quota) |
| [`threads/web/user-posts`](../models/threads/web/user-posts.md) | Returns a list of posts from a specified Threads account. Accepts a user identifier and an optional pagination cursor to retrieve… | $0.002 per call (free daily quota) |
| [`threads/web/user-replies`](../models/threads/web/user-replies.md) | Returns a list of replies posted by a specific Threads user. Query replies using a target user identifier and an optional pagination cursor. | $0.002 per call |
| [`threads/web/user-reposts`](../models/threads/web/user-reposts.md) | Returns a list of reposted threads for a specified Threads user account. Requires the user ID and supports pagination via an optional… | $0.002 per call |

## Quick start

[Preview `threads/communities` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=threads%2Fcommunities) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/communities"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
