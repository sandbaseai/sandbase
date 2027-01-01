# Bilibili API: 105 endpoints with pricing and code examples

Call 105 Bilibili endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Bilibili in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Bilibili%22) · Add keywords or filter by type and price. No API key required.

[View 10 endpoints with a shared daily allowance](../browse/free-quota.md#quota-bilibili) · [Check remaining calls](https://sandbaseai.github.io/cli/api-quota/)

| Endpoint | What it does | Price |
|---|---|---|
| [`bilibili/app/bangumi-tab`](../models/bilibili/app/bangumi-tab.md) | Returns Bilibili app bangumi tab data, providing curated anime recommendations, feed items, and category listings for mobile clients. | $0.001 per call |
| [`bilibili/app/cinema-tab`](../models/bilibili/app/cinema-tab.md) | Returns cinema tab content from the Bilibili app, featuring curated movies, TV shows, and entertainment recommendations without requiring… | $0.001 per call |
| [`bilibili/app/home-feed`](../models/bilibili/app/home-feed.md) | Returns recommended video items from the Bilibili app home feed. Supports pagination via timestamp index and pull-to-refresh controls. | $0.001 per call |
| [`bilibili/app/one-video`](../models/bilibili/app/one-video.md) | Returns detailed video metadata for a specific Bilibili video. Looks up video information using either an AV ID or a BV ID. | $0.001 per call (free daily quota) |
| [`bilibili/app/popular-feed`](../models/bilibili/app/popular-feed.md) | Retrieves popular video feed items from the Bilibili app. Supports pagination through page index and previous video identifiers. | $0.001 per call |
| [`bilibili/app/search-all`](../models/bilibili/app/search-all.md) | Returns comprehensive search results across Bilibili content via the mobile app interface. Filters results by search keyword, sorting… | $0.001 per call (free daily quota) |
| [`bilibili/app/search-by-type`](../models/bilibili/app/search-by-type.md) | Returns categorized search results from Bilibili based on a target query string. Supports filtering by search type, adjusting sort order,… | $0.001 per call (free daily quota) |
| [`bilibili/app/user-info`](../models/bilibili/app/user-info.md) | Returns account profile details and uploaded video archives for a specified Bilibili creator using their unique user identifier. | $0.001 per call |
| [`bilibili/app/user-videos`](../models/bilibili/app/user-videos.md) | Returns uploaded video listings for a specified Bilibili creator account. Supports pagination controls and filtering by post types such as… | $0.001 per call |
| [`bilibili/app/video-comments`](../models/bilibili/app/video-comments.md) | Returns user comments for a specified Bilibili video by AV or BV identifier. Supports sorting comments by popularity or post time, with… | $0.001 per call |
| [`bilibili/bangumi-detail`](../models/bilibili/bangumi-detail.md) | Retrieve metadata, viewership statistics, ratings, and related seasons for a Bilibili anime, film, or series by season ID. | $0.001188 per run in this example (actual price may vary) |
| [`bilibili/bangumi-episodes`](../models/bilibili/bangumi-episodes.md) | List all episodes of a Bilibili bangumi season by its season identifier or URL. | $0.018896 per run in this example (actual price may vary) |
| [`bilibili/bangumi-index`](../models/bilibili/bangumi-index.md) | List anime, movies, series, and documentaries from the Bilibili library with category and ranking filters. Filter by media category and… | $0.027 per run in this example (actual price may vary) |
| [`bilibili/bangumi-ranking`](../models/bilibili/bangumi-ranking.md) | List top-ranking anime, movies, documentaries, and TV series on Bilibili based on popularity over the past 3 or 7 days. | $0.0675 per run in this example (actual price may vary) |
| [`bilibili/bangumi-review-list`](../models/bilibili/bangumi-review-list.md) | List short or long user reviews for a specific Bilibili media title using its media identifier. | $0.015272 per run in this example (actual price may vary) |
| [`bilibili/bangumi-reviews`](../models/bilibili/bangumi-reviews.md) | Get featured short and long reviews for a Bilibili anime or film title using its media ID. | $0.003605 per run in this example (actual price may vary) |
| [`bilibili/bangumi-timeline`](../models/bilibili/bangumi-timeline.md) | List anime airing schedules across a 13-day window or for the current day using the optional day parameter. | $0.06 per run in this example (actual price may vary) |
| [`bilibili/category-videos`](../models/bilibili/category-videos.md) | List videos from a specified Bilibili sub-category filtered by date range and sort order. | $0.020562 per run in this example (actual price may vary) |
| [`bilibili/dynamic-comment-replies`](../models/bilibili/dynamic-comment-replies.md) | List replies to a specific top-level comment on a Bilibili dynamic post using the post identifier and comment ID. | $0.025001 per run in this example (actual price may vary) |
| [`bilibili/dynamic-comments`](../models/bilibili/dynamic-comments.md) | List top-level comments on a Bilibili dynamic post using its URL or numeric ID. | $0.001 per run in this example (actual price may vary) |
| [`bilibili/event-detail`](../models/bilibili/event-detail.md) | Retrieve session details, venue information, and ticket tiers for a specific Bilibili event using its identifier or URL. | $0.001188 per run in this example (actual price may vary) |
| [`bilibili/events`](../models/bilibili/events.md) | List upcoming shows, conventions, exhibitions, and themed venues from Bilibili's ticket shop. Filter listings across China by city code… | $0.019188 per run in this example (actual price may vary) |
| [`bilibili/followers`](../models/bilibili/followers.md) | Get follower and following totals for any Bilibili account using its numeric member ID. | $0.001 per run in this example (actual price may vary) |
| [`bilibili/game-comment-replies`](../models/bilibili/game-comment-replies.md) | List threaded replies to a specific game review on Bilibili using the game identifier and comment identifier. | $0.001188 per run in this example (actual price may vary) |
| [`bilibili/game-reviews`](../models/bilibili/game-reviews.md) | Retrieve user reviews, ratings, and author details for specific titles listed in Bilibili Game Center using a game identifier or URL. | $0.001188 per run in this example (actual price may vary) |
| [`bilibili/game-score`](../models/bilibili/game-score.md) | Get review metrics, rating distributions, and aggregate scores for titles on Bilibili Game Center using a game ID or page URL. | $0.001188 per run in this example (actual price may vary) |
| [`bilibili/huahuo/live-upper-portrait`](../models/bilibili/huahuo/live-upper-portrait.md) | Retrieve live-streaming performance metrics, audience demographics, and commercial collaboration details for a Bilibili creator using… | $0.006 per call |
| [`bilibili/huahuo/popular-avid-list`](../models/bilibili/huahuo/popular-avid-list.md) | Get Huahuo commercial video rankings and engagement metrics filtered by industry category. | $0.006 per call |
| [`bilibili/huahuo/popular-goods-industry-up-list`](../models/bilibili/huahuo/popular-goods-industry-up-list.md) | List Bilibili creators with strong commerce performance ranked by product industry. Retrieves performance metrics and rank positions based… | $0.006 per call |
| [`bilibili/huahuo/popular-up-list`](../models/bilibili/huahuo/popular-up-list.md) | List ranked Bilibili creators filtered by ranking tier and content category. | $0.006 per call |
| [`bilibili/huahuo/popular-up-x-huo`](../models/bilibili/huahuo/popular-up-x-huo.md) | Retrieve Bilibili X-Huo creator rankings and commercial performance metrics by industry ID and evaluation period. | $0.006 per call |
| [`bilibili/huahuo/search-upper-suggest`](../models/bilibili/huahuo/search-upper-suggest.md) | Search for Bilibili creator suggestions using a nickname fragment or user ID. Returns matching creator profiles with their avatar,… | $0.006 per call |
| [`bilibili/huahuo/upper-archive-highlights`](../models/bilibili/huahuo/upper-archive-highlights.md) | Retrieve performance highlights and benchmark statistics for a specific Bilibili account across selected time windows. | $0.006 per call |
| [`bilibili/huahuo/upper-base-info`](../models/bilibili/huahuo/upper-base-info.md) | Get basic identity information, MCN organization affiliation, and supported collaboration formats for a Bilibili creator using their… | $0.006 per call |
| [`bilibili/huahuo/upper-busy-time`](../models/bilibili/huahuo/upper-busy-time.md) | List booked and unavailable schedule dates for a Bilibili creator using their member ID. | $0.006 per call |
| [`bilibili/huahuo/upper-by-nickname`](../models/bilibili/huahuo/upper-by-nickname.md) | Search for Bilibili creators by full or partial nickname to retrieve their account identifiers, profile names, and avatars. | $0.006 per call |
| [`bilibili/huahuo/upper-detail`](../models/bilibili/huahuo/upper-detail.md) | Retrieve commercial metrics, audience demographics, and collaboration rates for a Bilibili creator using their member ID. | $0.006 per call |
| [`bilibili/huahuo/upper-draft-performance`](../models/bilibili/huahuo/upper-draft-performance.md) | Get content breakdown and audience traffic metrics for a Bilibili creator across a specified time window using their account ID. | $0.006 per call |
| [`bilibili/huahuo/upper-draft-trend`](../models/bilibili/huahuo/upper-draft-trend.md) | Get metric trend statistics and video performance history for a specific Bilibili creator using their user ID. | $0.006 per call |
| [`bilibili/huahuo/upper-fans-trend`](../models/bilibili/huahuo/upper-fans-trend.md) | Get daily follower metrics and historical growth rates for a specified Bilibili creator account over multiple time windows. | $0.006 per call |
| [`bilibili/huahuo/upper-overlap-uppers`](../models/bilibili/huahuo/upper-overlap-uppers.md) | List accounts with overlapping audiences for a target account on Bilibili. Returns matching profiles, audience overlap metrics, and… | $0.006 per call |
| [`bilibili/huahuo/upper-representative`](../models/bilibili/huahuo/upper-representative.md) | List representative personal or commercial showcase videos for a specified Bilibili creator using their member ID. | $0.006 per call |
| [`bilibili/huahuo/upper-seek-info`](../models/bilibili/huahuo/upper-seek-info.md) | Look up collaboration inquiry configurations and display preferences for a specific Bilibili creator using their member ID. | $0.006 per call |
| [`bilibili/huahuo/upper-similar`](../models/bilibili/huahuo/upper-similar.md) | Retrieve a list of Bilibili creators who produce content similar to a specified creator UID. | $0.006 per call |
| [`bilibili/manga-ranking`](../models/bilibili/manga-ranking.md) | List top-ranked series from Bilibili Manga leaderboards using optional board category filters. Returns metadata, follower counts, and… | $0.06 per run in this example (actual price may vary) |
| [`bilibili/popular-precious`](../models/bilibili/popular-precious.md) | Retrieve the curated list of Bilibili must-see classic videos along with viewer engagement metrics and author information without… | $0.045 per run in this example (actual price may vary) |
| [`bilibili/popular-weekly`](../models/bilibili/popular-weekly.md) | Retrieve the curated list of weekly must-watch videos from Bilibili by issue number, or access the latest issue by default. | $0.045 per run in this example (actual price may vary) |
| [`bilibili/ranking`](../models/bilibili/ranking.md) | Retrieve ranked lists of top-performing videos across Bilibili by category and board type. | $0.009959 per run in this example (actual price may vary) |
| [`bilibili/resolve-links`](../models/bilibili/resolve-links.md) | Resolve Bilibili video URLs, b23.tv short links, BV IDs, or AV numbers into canonical video identifiers and web addresses. | $0.001 per run in this example (actual price may vary) |
| [`bilibili/search-suggest`](../models/bilibili/search-suggest.md) | Get autocomplete search suggestions from Bilibili based on a partial or full search keyword. | $0.001 per run in this example (actual price may vary) |
| [`bilibili/search-video`](../models/bilibili/search-video.md) | Search Bilibili videos by keyword with page-based pagination and sorting by general ranking, play count, publish time, danmaku count, or… | $0.014286 per call |
| [`bilibili/topic-dynamics`](../models/bilibili/topic-dynamics.md) | List posts categorized under a specific Bilibili topic using its topic ID or URL. Returns post details, author profiles, engagement… | $0.036 per run in this example (actual price may vary) |
| [`bilibili/topic-info`](../models/bilibili/topic-info.md) | Retrieve metadata and engagement metrics for a Bilibili topic using its topic identifier or URL. | $0.001791 per run in this example (actual price may vary) |
| [`bilibili/topic-search`](../models/bilibili/topic-search.md) | Search for Bilibili community topics using a keyword. Returns up to 20 matching topic records with their IDs, descriptions, view counts,… | $0.035979 per run in this example (actual price may vary) |
| [`bilibili/transcript`](../models/bilibili/transcript.md) | Get speech-to-text transcripts and timestamped segments for Bilibili videos using a video link or BV ID. | $0.036 per run in this example (actual price may vary) |
| [`bilibili/user-detail`](../models/bilibili/user-detail.md) | Get a Bilibili user profile identified by UID. Use it to look up a known account for creator research, profile review, or subsequent… | $0.014286 per call |
| [`bilibili/user-search`](../models/bilibili/user-search.md) | Search Bilibili accounts by nickname or keyword to retrieve profile identifiers, follower counts, verification statuses, and recent uploads. | $0.001 per run in this example (actual price may vary) |
| [`bilibili/user-video-list`](../models/bilibili/user-video-list.md) | Get videos published by a Bilibili user identified by UID, with an optional continuation parameter from a prior response. Use it to browse… | $0.014286 per call |
| [`bilibili/video-caption`](../models/bilibili/video-caption.md) | Get caption data for a Bilibili video segment identified by BVID, AID, and CID. Use it to obtain subtitles for transcript extraction,… | $0.014286 per call |
| [`bilibili/video-comment`](../models/bilibili/video-comment.md) | Get comments for a Bilibili video identified by AID, with optional cursor pagination. Use it to review audience discussion, continue… | $0.014286 per call |
| [`bilibili/video-danmu`](../models/bilibili/video-danmu.md) | Get one page of danmaku comments for a Bilibili video segment identified by AID and CID. Use it to review time-synchronized audience… | $0.014286 per call |
| [`bilibili/video-detail`](../models/bilibili/video-detail.md) | Get details for a Bilibili video identified by its BVID. Use it to look up a known video for content review, cataloging, or subsequent… | $0.014286 per call |
| [`bilibili/video-related`](../models/bilibili/video-related.md) | Retrieve recommended and related videos for a given Bilibili video URL or BV ID. | $0.045 per run in this example (actual price may vary) |
| [`bilibili/web/all-live-areas`](../models/bilibili/web/all-live-areas.md) | Returns the complete list of streaming broadcast areas and categories on Bilibili. This endpoint provides category identifiers and… | $0.001 per call |
| [`bilibili/web/bangumi-comments`](../models/bilibili/web/bangumi-comments.md) | Get public comments and replies for a Bilibili bangumi episode using its numeric episode ID. | $0.001 per call |
| [`bilibili/web/bangumi-detail`](../models/bilibili/web/bangumi-detail.md) | Retrieve season metadata, episode lists, extra clips, and play statistics for an anime or bangumi release using an episode ID or season ID. | $0.001 per call |
| [`bilibili/web/bv-to-aid`](../models/bilibili/web/bv-to-aid.md) | Converts a Bilibili BV identifier to its corresponding numeric AID value. Input the target video BV string to return the legacy video… | $0.001 per call |
| [`bilibili/web/collect-folders`](../models/bilibili/web/collect-folders.md) | Returns the collection folders owned by a specific Bilibili user. Supply the user identifier via `uid` to inspect their public collection… | $0.001 per call |
| [`bilibili/web/com-popular`](../models/bilibili/web/com-popular.md) | Returns a comprehensive list of trending videos on Bilibili, including video metadata, author details, and engagement statistics across… | $0.001 per call |
| [`bilibili/web/comment-reply`](../models/bilibili/web/comment-reply.md) | Returns replies to a specific comment on a Bilibili video by video ID and comment ID. Supports pagination to browse threaded discussion… | $0.001 per call |
| [`bilibili/web/dynamic-comments`](../models/bilibili/web/dynamic-comments.md) | Retrieves comments and discussion threads from Bilibili image and text dynamic posts. Requires either a dynamic post ID or a… | $0.001 per call |
| [`bilibili/web/dynamic-detail`](../models/bilibili/web/dynamic-detail.md) | Returns detailed information for a specified Bilibili dynamic post, such as image, text, or article dynamics, using its unique dynamic ID. | $0.001 per call |
| [`bilibili/web/dynamic-detail-v2`](../models/bilibili/web/dynamic-detail-v2.md) | Returns detailed data for a specific Bilibili dynamic post using its dynamic ID. Designed for video dynamics, providing author modules and… | $0.001 per call |
| [`bilibili/web/game-comment-replies`](../models/bilibili/web/game-comment-replies.md) | List replies to a specific game comment on Bilibili using the game identifier and parent comment number. | $0.001 per call |
| [`bilibili/web/game-comments`](../models/bilibili/web/game-comments.md) | List user reviews, ratings, and discussion threads for a specified Bilibili game ID. | $0.001 per call |
| [`bilibili/web/game-content`](../models/bilibili/web/game-content.md) | Retrieves comprehensive game profile information, including release notes, promotional screenshots, descriptions, and metadata for a… | $0.001 per call |
| [`bilibili/web/game-detail`](../models/bilibili/web/game-detail.md) | Get game metadata, user ratings, community engagement counts, and installation links using a game base identifier. | $0.001 per call |
| [`bilibili/web/game-ranking`](../models/bilibili/web/game-ranking.md) | Retrieve game leaderboard rankings from Bilibili by category, including popular titles, top-rated releases, reservations, and PC clients. | $0.001 per call |
| [`bilibili/web/game-ranking-types`](../models/bilibili/web/game-ranking-types.md) | List current game ranking categories and their corresponding identifier codes without requiring any request parameters. | $0.001 per call |
| [`bilibili/web/game-test-schedule`](../models/bilibili/web/game-test-schedule.md) | List upcoming game testing dates, testing phases, and game metadata using pagination parameters. | $0.001 per call |
| [`bilibili/web/general-search`](../models/bilibili/web/general-search.md) | Returns search results from Bilibili based on a search keyword, with sorting options and filters for duration and publication date range. | $0.001 per call (free daily quota) |
| [`bilibili/web/get-user-id`](../models/bilibili/web/get-user-id.md) | Extracts and returns a Bilibili user ID from a provided space share link. Takes a user profile URL and resolves the numeric account… | $0.001 per call |
| [`bilibili/web/hot-search`](../models/bilibili/web/hot-search.md) | Returns current trending search keywords along with their heat scores from Bilibili. Results are restricted according to the specified… | $0.001 per call |
| [`bilibili/web/live-room-detail`](../models/bilibili/web/live-room-detail.md) | Returns detailed metadata and status information for a specified Bilibili live broadcast room based on the provided room identifier. | $0.001 per call |
| [`bilibili/web/live-videos`](../models/bilibili/web/live-videos.md) | Returns stream URLs and playback connection details for a specific Bilibili broadcast room. Filter using the unique room identifier. | $0.001 per call |
| [`bilibili/web/one-video`](../models/bilibili/web/one-video.md) | Returns detailed metadata and honor tags for a single Bilibili video based on its unique BV identifier, including recommendation status. | $0.001 per call |
| [`bilibili/web/one-video-v2`](../models/bilibili/web/one-video-v2.md) | Returns detailed metadata and playback information for a specific Bilibili video using its unique video and CID identifiers. | $0.002 per call |
| [`bilibili/web/one-video-v3`](../models/bilibili/web/one-video-v3.md) | Returns detailed metadata for a single Bilibili video, including season information, episode titles, duration, and post timestamps via its… | $0.001 per call |
| [`bilibili/web/related-games`](../models/bilibili/web/related-games.md) | List related games for a specified game ID along with metadata, ratings, and download links. | $0.001 per call |
| [`bilibili/web/search-game-guides`](../models/bilibili/web/search-game-guides.md) | Search game guides and strategy articles on Bilibili using keywords. Returns matching guides with author details, categorization, and… | $0.001 per call |
| [`bilibili/web/search-games`](../models/bilibili/web/search-games.md) | Search for video games on Bilibili using text keywords. Returns matching game entries with IDs, titles, user ratings, and genre categories. | $0.001 per call |
| [`bilibili/web/user-collection-videos`](../models/bilibili/web/user-collection-videos.md) | Returns video data stored within a specified collection folder on Bilibili. Supports pagination to browse through items in the folder. | $0.001 per call |
| [`bilibili/web/user-dynamic`](../models/bilibili/web/user-dynamic.md) | Retrieves dynamic feed posts and timeline updates for a specified Bilibili user by UID, with optional offset-based pagination. | $0.001 per call |
| [`bilibili/web/user-post-videos`](../models/bilibili/web/user-post-videos.md) | Returns videos posted on a Bilibili user's homepage. Query by user identifier with options to control sorting order and page number. | $0.001 per call (free daily quota) |
| [`bilibili/web/user-post-videos-v2`](../models/bilibili/web/user-post-videos-v2.md) | Get user homepage video data V2 on Bilibili. Returns the platform data as structured JSON. | $0.001 per call (free daily quota) |
| [`bilibili/web/user-profile`](../models/bilibili/web/user-profile.md) | Returns profile details and charging sponsor information for a specified Bilibili account based on the provided user UID. | $0.001 per call (free daily quota) |
| [`bilibili/web/user-relation-stat`](../models/bilibili/web/user-relation-stat.md) | Returns relationship statistics, including following and follower counts, for a specified Bilibili account using their user ID. | $0.001 per call (free daily quota) |
| [`bilibili/web/user-up-stat`](../models/bilibili/web/user-up-stat.md) | Returns total video view and like counts for a specified Bilibili creator account. Lookup requires the user unique identifier. | $0.001 per call |
| [`bilibili/web/video-comments`](../models/bilibili/web/video-comments.md) | Returns comment threads and reply metadata for a specific Bilibili video. Query by video ID with optional page numbering. | $0.001 per call (free daily quota) |
| [`bilibili/web/video-danmaku`](../models/bilibili/web/video-danmaku.md) | Returns timed on-screen danmaku comments for a specified Bilibili video in XML format using the video content identifier (cid). | $0.001 per call |
| [`bilibili/web/video-detail`](../models/bilibili/web/video-detail.md) | Returns detailed metadata, season sections, and episode listings for a specific Bilibili video using its unique video identifier. | $0.001 per call |
| [`bilibili/web/video-parts`](../models/bilibili/web/video-parts.md) | Returns video part details for a specified Bilibili video using its video ID. The response includes the duration and creation timestamp… | $0.001 per call |
| [`bilibili/web/video-play-info`](../models/bilibili/web/video-play-info.md) | Returns playback stream information, including video stream URLs, MIME types, and frame rates, for a single Bilibili video URL. | $0.001 per call |
| [`bilibili/web/video-playurl`](../models/bilibili/web/video-playurl.md) | Returns video playback stream URLs and DASH metadata for a specified Bilibili video. Requires both the video identifier and the content… | $0.001 per call |
| [`bilibili/web/video-subtitle`](../models/bilibili/web/video-subtitle.md) | Returns subtitle data for a specified Bilibili video based on its video ID and CID. Helps retrieve available caption tracks and related… | $0.001 per call (free daily quota) |

## Quick start

[Preview `bilibili/app/bangumi-tab` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bilibili%2Fapp%2Fbangumi-tab) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/app/bangumi-tab"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
