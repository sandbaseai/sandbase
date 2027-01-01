# Pipixia API: 16 endpoints with pricing and code examples

Call 16 Pipixia endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Pipixia in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Pipixia%22) · Add keywords or filter by type and price. No API key required.

[View 4 endpoints with a shared daily allowance](../browse/free-quota.md#quota-pipixia) · [Check remaining calls](https://sandbaseai.github.io/cli/api-quota/)

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`pipixia/app/hashtag-detail`](../models/pipixia/app/hashtag-detail.md) | Retrieves metadata and profile assets for a specific Pipixia hashtag by its unique identifier. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=pipixia%2Fapp%2Fhashtag-detail#inspect) |
| [`pipixia/app/hashtag-post-list`](../models/pipixia/app/hashtag-post-list.md) | Returns a list of posts associated with a specific hashtag on Pipixia. Filter by hashtag identifier, sort options, and paginate through… | [$0.001 per call](https://sandbaseai.github.io/cli/?model=pipixia%2Fapp%2Fhashtag-post-list#inspect) |
| [`pipixia/app/home-feed`](../models/pipixia/app/home-feed.md) | Returns recommended posts from the Pipixia home feed. Supports cursor-based pagination to browse subsequent pages of feed items. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=pipixia%2Fapp%2Fhome-feed#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=pipixia%2Fapp%2Fhome-feed) |
| [`pipixia/app/home-short-drama-feed`](../models/pipixia/app/home-short-drama-feed.md) | Returns short drama and novel recommendations from the Pipixia home feed. Supports pagination to browse through items sequentially. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=pipixia%2Fapp%2Fhome-short-drama-feed#inspect) |
| [`pipixia/app/hot-search-board-detail`](../models/pipixia/app/hot-search-board-detail.md) | Returns detailed items from a Pipixia hot search board, including item identifiers, like metrics, and highlighted comments for a specified… | [$0.001 per call](https://sandbaseai.github.io/cli/?model=pipixia%2Fapp%2Fhot-search-board-detail#inspect) |
| [`pipixia/app/hot-search-board-list`](../models/pipixia/app/hot-search-board-list.md) | Get the Pipixia hot search boards: trending posts with daily likes and top comments. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=pipixia%2Fapp%2Fhot-search-board-list#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=pipixia%2Fapp%2Fhot-search-board-list) |
| [`pipixia/app/hot-search-words`](../models/pipixia/app/hot-search-words.md) | Returns the current list of trending search keywords from Pipixia. Helps track popular search topics and user query trends across the… | [$0.001 per call](https://sandbaseai.github.io/cli/?model=pipixia%2Fapp%2Fhot-search-words#inspect) |
| [`pipixia/app/post-comment-list`](../models/pipixia/app/post-comment-list.md) | Returns comments for a Pipixia post using its video identifier. Supports cursor-based pagination and cell type filtering to browse feedback. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=pipixia%2Fapp%2Fpost-comment-list#inspect) |
| [`pipixia/app/post-detail`](../models/pipixia/app/post-detail.md) | Returns detailed data for a Pipixia post, including video and photo content, using a specific post identifier and optional post type. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=pipixia%2Fapp%2Fpost-detail#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=pipixia%2Fapp%2Fpost-detail) |
| [`pipixia/app/post-statistics`](../models/pipixia/app/post-statistics.md) | Returns engagement metrics and statistics for a single Pipixia post using its identifier. Includes figures such as likes, comments, and… | [$0.001 per call](https://sandbaseai.github.io/cli/?model=pipixia%2Fapp%2Fpost-statistics#inspect) |
| [`pipixia/app/search`](../models/pipixia/app/search.md) | Search Pipixia (ByteDance humor community) by keyword across posts, videos, images, users and hashtags. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=pipixia%2Fapp%2Fsearch#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=pipixia%2Fapp%2Fsearch) |
| [`pipixia/app/short-url`](../models/pipixia/app/short-url.md) | Returns a shortened link for a specified web address. Takes an original web link as input and converts it into a Pipixia-compatible short… | [$0.001 per call](https://sandbaseai.github.io/cli/?model=pipixia%2Fapp%2Fshort-url#inspect) |
| [`pipixia/app/user-follower-list`](../models/pipixia/app/user-follower-list.md) | Returns a list of followers for a specified Pipixia user account. Supports pagination through cursor tokens to navigate subsequent pages. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=pipixia%2Fapp%2Fuser-follower-list#inspect) |
| [`pipixia/app/user-following-list`](../models/pipixia/app/user-following-list.md) | Retrieves the list of accounts followed by a specified Pipixia user. Returns profile summaries and engagement statistics with cursor… | [$0.001 per call](https://sandbaseai.github.io/cli/?model=pipixia%2Fapp%2Fuser-following-list#inspect) |
| [`pipixia/app/user-info`](../models/pipixia/app/user-info.md) | Retrieves public profile details for a Pipixia user, including avatar image URLs. Takes a user identifier obtained from a share link. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=pipixia%2Fapp%2Fuser-info#inspect) |
| [`pipixia/app/user-post-list`](../models/pipixia/app/user-post-list.md) | Returns a list of posts, including videos and photos, for a specified user profile. Supports pagination via cursor and feed count… | [$0.001 per call](https://sandbaseai.github.io/cli/?model=pipixia%2Fapp%2Fuser-post-list#inspect) |

## Quick start

[Preview `pipixia/app/hashtag-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=pipixia%2Fapp%2Fhashtag-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pipixia/app/hashtag-detail", "hashtag_id": "129559"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
