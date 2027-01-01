# Weibo API: 79 endpoints with pricing and code examples

Call 79 Weibo endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Weibo in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Weibo%22) · Add keywords or filter by type and price. No API key required.

[View 15 endpoints with a shared daily allowance](../browse/free-quota.md#quota-weibo) · [Check remaining calls](https://sandbaseai.github.io/cli/api-quota/)

| Endpoint | What it does | Price |
|---|---|---|
| [`weibo/ai-search-index`](../models/weibo/ai-search-index.md) | Look up the Weibo AI search index for a public figure using their Chinese name. | $0.009 per run in this example (actual price may vary) |
| [`weibo/app/ai-smart-search`](../models/weibo/app/ai-smart-search.md) | Returns AI smart search channel results and feed metadata from Weibo for a specified keyword query, with optional page-based pagination. | $0.001 per call |
| [`weibo/app/home-recommend-feed`](../models/weibo/app/home-recommend-feed.md) | Returns recommended feed items from the Weibo app homepage, with options to paginate and specify the number of items per request. | $0.001 per call |
| [`weibo/app/hot-search`](../models/weibo/app/hot-search.md) | Returns current Weibo hot search rankings across various categories. Supports filtering by category such as realtime trends or by city… | $0.001 per call (free daily quota) |
| [`weibo/app/hot-search-brief`](../models/weibo/app/hot-search-brief.md) | Get hot search brief on Weibo. Returns the platform data as structured JSON. | $0.001 per call |
| [`weibo/app/hot-search-categories`](../models/weibo/app/hot-search-categories.md) | Returns all available hot search categories from Weibo. Enables browsing trending topics segmented by specific Weibo category… | $0.001 per call |
| [`weibo/app/search-all`](../models/weibo/app/search-all.md) | Returns comprehensive search results from Weibo for a specified keyword. Supports pagination and filtering by search type. | $0.001 per call |
| [`weibo/app/status-comments`](../models/weibo/app/status-comments.md) | Returns the first-level comments for a designated post or video on Weibo. Supports sorting options and cursor-based pagination for… | $0.001 per call |
| [`weibo/app/status-detail`](../models/weibo/app/status-detail.md) | Returns detailed post information from the Weibo app based on a specified post identifier. Use this endpoint to inspect post metadata and… | $0.001 per call (free daily quota) |
| [`weibo/app/status-likes`](../models/weibo/app/status-likes.md) | Returns the list of likes for a specified Weibo post or video. Supports filtering reactions using an attitude type parameter. | $0.001 per call (free daily quota) |
| [`weibo/app/status-reposts`](../models/weibo/app/status-reposts.md) | Returns a list of reposts for a specified Weibo post or video. Output includes repost details and engagement metrics with pagination… | $0.001 per call |
| [`weibo/app/user-album`](../models/weibo/app/user-album.md) | Returns the photo and media album content of a specified Weibo user. Supports cursor-based pagination using the since_id parameter. | $0.001 per call |
| [`weibo/app/user-articles`](../models/weibo/app/user-articles.md) | Returns a list of articles released by a specified Weibo user. Supports pagination via a cursor parameter. | $0.001 per call |
| [`weibo/app/user-following`](../models/weibo/app/user-following.md) | Get user following on Weibo. Returns the platform data as structured JSON. | $0.001 per call |
| [`weibo/app/user-info`](../models/weibo/app/user-info.md) | Returns basic profile information for a Weibo user, including nickname, avatar, biography, follower counts, and channel metadata, using a… | $0.001 per call |
| [`weibo/app/user-info-detail`](../models/weibo/app/user-info-detail.md) | Returns comprehensive profile information for a Weibo user, including verification status, account level, and tags based on the specified… | $0.001 per call |
| [`weibo/app/user-profile-feed`](../models/weibo/app/user-profile-feed.md) | Retrieves the profile feed cards for a specified user on Weibo. Query by target user identifier with support for cursor-based pagination. | $0.001 per call |
| [`weibo/app/user-super-topics`](../models/weibo/app/user-super-topics.md) | Returns the list of super topics that a specified Weibo user has joined or participated in, with optional pagination support. | $0.001 per call |
| [`weibo/app/user-timeline`](../models/weibo/app/user-timeline.md) | Get the posts on a Weibo user's timeline: text, publish time, region, images and repost, comment and like counts, with page and month… | $0.001 per call (free daily quota) |
| [`weibo/app/user-videos`](../models/weibo/app/user-videos.md) | Returns the video feed for a specified Weibo user in a waterfall layout. Accepts a user identifier and an optional cursor for paginated… | $0.001 per call |
| [`weibo/app/video-detail`](../models/weibo/app/video-detail.md) | Retrieves detailed information for a single Weibo video, including playback URLs and metadata, based on a specified post identifier. | $0.001 per call (free daily quota) |
| [`weibo/app/video-featured-feed`](../models/weibo/app/video-featured-feed.md) | Returns featured video feed cards from the Weibo video section. Supports pagination using page numbers to browse recommended multimedia… | $0.001 per call |
| [`weibo/article-detail`](../models/weibo/article-detail.md) | Get the text, media, reader counts, and author information of a single Weibo article using its URL or article ID. | $0.025001 per run in this example (actual price may vary) |
| [`weibo/channel-videos`](../models/weibo/channel-videos.md) | List videos from a specified Weibo video channel or sub-channel ordered by popularity or recency. Requires a numeric channel identifier… | $0.001188 per run in this example (actual price may vary) |
| [`weibo/fans`](../models/weibo/fans.md) | Get a page of fan accounts that follow a Weibo user identified by UID. Use it to browse the account's follower audience or continue… | $0.014286 per call |
| [`weibo/followers`](../models/weibo/followers.md) | Get a page of accounts followed by a Weibo user identified by UID. Use it to examine the account's outgoing follow network or continue… | $0.014286 per call |
| [`weibo/hot-search`](../models/weibo/hot-search.md) | Get the current Weibo hot-search ranking. Use it to identify trending topics for newsroom monitoring, content planning, or timely topic… | $0.014286 per call |
| [`weibo/keyword-stats`](../models/weibo/keyword-stats.md) | Get mention volume, interaction counts, view totals, and video plays for a specific keyword on Weibo across 24-hour and 30-day windows. | $0.025001 per run in this example (actual price may vary) |
| [`weibo/keyword-trend`](../models/weibo/keyword-trend.md) | Get metric trends for a specific keyword on Weibo across custom time intervals. Requires a keyword and accepts an optional time window. | $0.045 per run in this example (actual price may vary) |
| [`weibo/live-room`](../models/weibo/live-room.md) | Look up metadata and metrics for a single Weibo live broadcast using its room link or identifier. | $0.025001 per run in this example (actual price may vary) |
| [`weibo/live-rooms`](../models/weibo/live-rooms.md) | List active live broadcast rooms currently recommended by Weibo without providing any request parameters. | $0.045 per run in this example (actual price may vary) |
| [`weibo/post-comments`](../models/weibo/post-comments.md) | Get comments for a Weibo post identified by MID, with optional maxId cursor pagination and time or hot sorting. | $0.014286 per call |
| [`weibo/search-all`](../models/weibo/search-all.md) | Search Weibo posts by keyword within a required day-and-hour time range, with page-based pagination, hot or time sorting, and filters for… | $0.014286 per call |
| [`weibo/topic-info`](../models/weibo/topic-info.md) | Get overall engagement metrics, author counts, and 30-day trending records for a specific Weibo topic. | $0.025001 per run in this example (actual price may vary) |
| [`weibo/topic-trend`](../models/weibo/topic-trend.md) | Get time-series engagement metrics for a Weibo topic, including reads, discussions, interactions, and original posts broken down into… | $0.045 per run in this example (actual price may vary) |
| [`weibo/trending-detail`](../models/weibo/trending-detail.md) | Look up lifecycle metrics, ranking records, and duration for a specific Weibo trending topic using its exact search keyword. | $0.025001 per run in this example (actual price may vary) |
| [`weibo/trending-today`](../models/weibo/trending-today.md) | List the top 50 search queries recorded on Weibo's daily trending page without requiring any input parameters. | $0.001188 per run in this example (actual price may vary) |
| [`weibo/tv-component`](../models/weibo/tv-component.md) | Get Weibo TV video details for a colon-delimited object ID (OID). Use it to look up a known TV video for content review, cataloging, or… | $0.014286 per call |
| [`weibo/user-about`](../models/weibo/user-about.md) | Get biographical, background, and verification details for a Weibo user using their unique ID or profile link. | $0.001188 per run in this example (actual price may vary) |
| [`weibo/user-detail`](../models/weibo/user-detail.md) | Get a Weibo user profile identified by UID. Use it to look up a known account for creator research, profile review, or subsequent… | $0.014286 per call |
| [`weibo/user-post`](../models/weibo/user-post.md) | Get posts published by a Weibo user identified by UID, using page numbers and a required sinceId cursor after the first page. Use it to… | $0.014286 per call |
| [`weibo/user-super-topics`](../models/weibo/user-super-topics.md) | Get the dedicated super topic fan community for a Weibo account using its user ID. | $0.001188 per run in this example (actual price may vary) |
| [`weibo/user-video-list`](../models/weibo/user-video-list.md) | Get a Weibo user's video waterfall feed by UID, with an optional cursor from a prior response. Use it to browse videos published by a… | $0.014286 per call |
| [`weibo/video-channels`](../models/weibo/video-channels.md) | List all video categories and sub-channels on Weibo along with their unique identifiers. | $0.0045 per run in this example (actual price may vary) |
| [`weibo/web-v2/advanced-search`](../models/weibo/web-v2/advanced-search.md) | Search Weibo posts by keyword with filters for time range, post type (hot, original, verified, media) and content type (images, video,… | $0.001 per call (free daily quota) |
| [`weibo/web-v2/ai-related-search`](../models/weibo/web-v2/ai-related-search.md) | Returns AI-generated content extensions for a keyword, including related questions, recommended bloggers, and reference posts. | $0.001 per call |
| [`weibo/web-v2/ai-search`](../models/weibo/web-v2/ai-search.md) | Returns multimodal search results and relevance scores from Weibo intelligent search for a specified keyword or topic query. | $0.001 per call |
| [`weibo/web-v2/all-groups`](../models/weibo/web-v2/all-groups.md) | Retrieves complete group information on the Weibo platform. Returns details for both default system groups and user-defined custom groups. | $0.001 per call |
| [`weibo/web-v2/check-allow-comment-with-pic`](../models/weibo/web-v2/check-allow-comment-with-pic.md) | Checks whether a specific Weibo post permits image attachments in user comments. Returns the image comment eligibility status using the… | $0.001 per call |
| [`weibo/web-v2/city-list`](../models/weibo/web-v2/city-list.md) | Returns a directory of provinces and cities on Weibo. Supports toggling a normalized data structure via the normalized parameter. | $0.001 per call |
| [`weibo/web-v2/entertainment-ranking`](../models/weibo/web-v2/entertainment-ranking.md) | Returns Weibo entertainment ranking data across entertainment, film, television, and variety shows. Provides current trending topics and… | $0.001 per call |
| [`weibo/web-v2/hot-ranking-timeline`](../models/weibo/web-v2/hot-ranking-timeline.md) | Returns popular posts from Weibo hot rankings based on a specified ranking type. Supports pagination using cursor and identifier parameters. | $0.001 per call |
| [`weibo/web-v2/hot-search`](../models/weibo/web-v2/hot-search.md) | Get the Weibo real-time hot search ranking: trending keywords with rank, heat value and labels such as new or hot. | $0.001 per call (free daily quota) |
| [`weibo/web-v2/hot-search-index`](../models/weibo/web-v2/hot-search-index.md) | Returns the top 10 hot search ranking items currently trending on Weibo. It delivers active search topics without requiring any input… | $0.001 per call |
| [`weibo/web-v2/hot-search-summary`](../models/weibo/web-v2/hot-search-summary.md) | Get the complete real-time Weibo hot search ranking (top 50): keyword, rank, heat tag and search link for each trending topic. | $0.0015 per call (free daily quota) |
| [`weibo/web-v2/life-ranking`](../models/weibo/web-v2/life-ranking.md) | Returns Weibo life ranking data across categories such as food, travel, health, and fashion. Retrieves trending lifestyle lists directly… | $0.001 per call |
| [`weibo/web-v2/pic-search`](../models/weibo/web-v2/pic-search.md) | Returns picture content and associated post details matching a search query on Weibo. Results include image URLs, post text, and user… | $0.001 per call |
| [`weibo/web-v2/post-comments`](../models/weibo/web-v2/post-comments.md) | Get the first-level comments on a Weibo post: comment text, author, time, likes and reply counts, with cursor pagination. | $0.001 per call (free daily quota) |
| [`weibo/web-v2/post-detail`](../models/weibo/web-v2/post-detail.md) | Get the full data of a single Weibo post by its ID: text (including long posts), author, publish time, location and repost, comment and… | $0.001 per call (free daily quota) |
| [`weibo/web-v2/post-sub-comments`](../models/weibo/web-v2/post-sub-comments.md) | Returns the list of sub-comments or replies for a specific Weibo comment. Supports pagination cursors and adjustable result counts per… | $0.001 per call (free daily quota) |
| [`weibo/web-v2/realtime-search`](../models/weibo/web-v2/realtime-search.md) | Search the latest Weibo posts for a keyword, sorted by time: post text, author, publish time and interaction counts. | $0.001 per call (free daily quota) |
| [`weibo/web-v2/search-user-posts`](../models/weibo/web-v2/search-user-posts.md) | Returns posts from a specified Weibo user matching optional search keywords. Supports filtering by post types such as images, videos, and… | $0.001 per call (free daily quota) |
| [`weibo/web-v2/similar-search`](../models/weibo/web-v2/similar-search.md) | Returns related search keyword recommendations and hot query suggestions based on a target query. Supports topic tag formatting. | $0.001 per call |
| [`weibo/web-v2/social-ranking`](../models/weibo/web-v2/social-ranking.md) | Returns Weibo social ranking data covering current affairs, social hotspots, and livelihood topics. Call this endpoint to track… | $0.001 per call |
| [`weibo/web-v2/topic-search`](../models/weibo/web-v2/topic-search.md) | Searches Weibo topics matching a keyword and returns topic names, URLs, discussion counts, and read metrics across paginated results. | $0.001 per call |
| [`weibo/web-v2/user-basic-info`](../models/weibo/web-v2/user-basic-info.md) | Returns lightweight basic profile information for a specified Weibo user. Provide the target account identifier to retrieve user details. | $0.001 per call |
| [`weibo/web-v2/user-fans`](../models/weibo/web-v2/user-fans.md) | Returns a paginated list of accounts following a specified Weibo user profile by ID, including follower metrics and profile summaries. | $0.001 per call |
| [`weibo/web-v2/user-following`](../models/weibo/web-v2/user-following.md) | Returns the list of accounts that a specified Weibo user follows. Accepts a user identifier and supports page-based pagination. | $0.001 per call |
| [`weibo/web-v2/user-info`](../models/weibo/web-v2/user-info.md) | Returns detailed Weibo user profile information including nickname, avatar, bio, following count, and followers count by user ID or custom… | $0.001 per call (free daily quota) |
| [`weibo/web-v2/user-original-posts`](../models/weibo/web-v2/user-original-posts.md) | Returns original posts shared by a specified user, excluding reposts. Results support pagination by page number or pagination identifier. | $0.001 per call |
| [`weibo/web-v2/user-posts`](../models/weibo/web-v2/user-posts.md) | Get the posts published by a Weibo user: text, publish time, images, videos and repost, comment and like counts, with pagination. | $0.001 per call (free daily quota) |
| [`weibo/web-v2/user-recommend-timeline`](../models/weibo/web-v2/user-recommend-timeline.md) | Returns recommended timeline posts from the Weibo homepage feed. Supports filtering by group ID or container ID, custom feed counts,… | $0.001 per call |
| [`weibo/web-v2/user-search`](../models/weibo/web-v2/user-search.md) | Search Weibo users using keywords or profile attributes such as company, school, tags, gender, age range, and verification type. | $0.001 per call |
| [`weibo/web-v2/user-video-collection-detail`](../models/weibo/web-v2/user-video-collection-detail.md) | Retrieves detailed information and video listings for a specified Weibo video collection. Supports sorting by default, hottest, or latest… | $0.001 per call |
| [`weibo/web-v2/user-video-collection-list`](../models/weibo/web-v2/user-video-collection-list.md) | Returns the video collection list belonging to a specified Weibo user. Provide the target account identifier using the uid parameter to… | $0.001 per call |
| [`weibo/web-v2/user-video-list`](../models/weibo/web-v2/user-video-list.md) | Retrieves a waterfall list of videos posted by a specified user. Supports pagination via cursor parameters to browse historical video… | $0.001 per call |
| [`weibo/web-v2/video-comments`](../models/weibo/web-v2/video-comments.md) | Get top-level comments for a Weibo video post using its video object ID. Returns comment text, engagement statistics, author details, and… | $0.001 per call |
| [`weibo/web-v2/video-detail`](../models/weibo/web-v2/video-detail.md) | Retrieve metadata, author information, and direct stream links for a Weibo video using its object ID. | $0.001 per call |
| [`weibo/web-v2/video-search`](../models/weibo/web-v2/video-search.md) | Searches Weibo video posts by keyword with sorting options for popular or all results, returning matching posts, user details, and… | $0.001 per call |

## Quick start

[Preview `weibo/ai-search-index` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=weibo%2Fai-search-index) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weibo/ai-search-index", "keyword": "肖战"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
