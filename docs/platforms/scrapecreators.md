# ScrapeCreators API: 36 endpoints with pricing and code examples

Call 36 ScrapeCreators endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search ScrapeCreators in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22ScrapeCreators%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price |
|---|---|---|
| [`scrapecreators/bluesky-post`](../models/scrapecreators/bluesky-post.md) | Fetches a single Bluesky post by URL, returning the post's record text, author info, embed content, replyCount, repostCount, likeCount,… | variable (reference: $0.002) |
| [`scrapecreators/bluesky-user-posts`](../models/scrapecreators/bluesky-user-posts.md) | Fetches a paginated feed of posts from a Bluesky user, returning each post's uri, record text, author info, embed content, replyCount,… | variable (reference: $0.002) |
| [`scrapecreators/facebook-group-posts`](../models/scrapecreators/facebook-group-posts.md) | Fetches posts from a public Facebook group, limited to 3 posts per page due to API limitations. | variable (reference: $0.002) |
| [`scrapecreators/facebook-post`](../models/scrapecreators/facebook-post.md) | Retrieves a single public Facebook post or reel by URL. | variable (reference: $0.002) |
| [`scrapecreators/facebook-post-comments`](../models/scrapecreators/facebook-post-comments.md) | Fetches comments from a Facebook post or reel with cursor-based pagination. | variable (reference: $0.002) |
| [`scrapecreators/facebook-profile-posts`](../models/scrapecreators/facebook-profile-posts.md) | Returns publicly visible Facebook profile posts, limited to 3 posts per page due to API limitations. | variable (reference: $0.002) |
| [`scrapecreators/facebook-profile-reels`](../models/scrapecreators/facebook-profile-reels.md) | Fetches up to 10 reels per request from a public Facebook page. | variable (reference: $0.002) |
| [`scrapecreators/instagram-hashtag-posts`](../models/scrapecreators/instagram-hashtag-posts.md) | Use this when you know the exact hashtag and want Google-indexed public Instagram posts or reels, optional date filters, and pagination. | variable (reference: $0.002) |
| [`scrapecreators/instagram-post`](../models/scrapecreators/instagram-post.md) | Fetches detailed metadata for a single Instagram post or reel by shortcode or URL. | variable (reference: $0.002) |
| [`scrapecreators/instagram-post-comments`](../models/scrapecreators/instagram-post-comments.md) | Retrieves comments on a public Instagram post or reel. | variable (reference: $0.002) |
| [`scrapecreators/instagram-search-reels`](../models/scrapecreators/instagram-search-reels.md) | Use this when you only want Google-indexed Instagram reels matching a keyword or phrase, with optional date filters and pagination. | variable (reference: $0.002) |
| [`scrapecreators/instagram-user-posts`](../models/scrapecreators/instagram-user-posts.md) | Returns a paginated feed of a user's public Instagram posts, including reels, photos, videos, and carousels. | variable (reference: $0.002) |
| [`scrapecreators/instagram-user-reels`](../models/scrapecreators/instagram-user-reels.md) | Returns a paginated list of a user's public Instagram reels (short-form videos). | variable (reference: $0.002) |
| [`scrapecreators/linkedin-company-posts`](../models/scrapecreators/linkedin-company-posts.md) | Retrieves paginated posts from a LinkedIn company or school page, including each post's URL, ID, publication date, and full text content. | variable (reference: $0.002) |
| [`scrapecreators/linkedin-search-posts`](../models/scrapecreators/linkedin-search-posts.md) | Finds public LinkedIn posts, feed updates, and Pulse articles by keyword using Google Search, then returns post details such as… | variable (reference: $0.002) |
| [`scrapecreators/pinterest-board`](../models/scrapecreators/pinterest-board.md) | Fetches a paginated list of pins from a Pinterest board by URL, returning each pin's id, description, title, images, board info, pin_join… | variable (reference: $0.002) |
| [`scrapecreators/pinterest-pin`](../models/scrapecreators/pinterest-pin.md) | Fetches detailed information about a single Pinterest pin by URL, returning title, description, link, dominantColor, originPinner, pinner,… | variable (reference: $0.002) |
| [`scrapecreators/pinterest-search-pins`](../models/scrapecreators/pinterest-search-pins.md) | Searches Pinterest for pins matching a query, returning results with id, url, title, description, images, link, domain, board info, and… | variable (reference: $0.002) |
| [`scrapecreators/reddit-post-comments`](../models/scrapecreators/reddit-post-comments.md) | Retrieves comments and post details from a Reddit post by URL. | variable (reference: $0.002) |
| [`scrapecreators/reddit-search-posts`](../models/scrapecreators/reddit-search-posts.md) | Searches across all of Reddit for posts or comments matching a query. | variable (reference: $0.002) |
| [`scrapecreators/reddit-subreddit-posts`](../models/scrapecreators/reddit-subreddit-posts.md) | Fetches posts from a subreddit with sorting and filtering options. | variable (reference: $0.002) |
| [`scrapecreators/threads-post`](../models/scrapecreators/threads-post.md) | Fetches a single Threads post by URL, returning the post's caption, like_count, view_counts, reshare_count, direct_reply_count,… | variable (reference: $0.002) |
| [`scrapecreators/threads-search-posts`](../models/scrapecreators/threads-search-posts.md) | Searches Threads for posts matching a keyword, returning up to 10 results with caption text, like_count, reshare_count,… | variable (reference: $0.002) |
| [`scrapecreators/threads-user-posts`](../models/scrapecreators/threads-user-posts.md) | Fetches the most recent posts from a Threads user, returning id, caption text, code, like_count, reshare_count, direct_reply_count,… | variable (reference: $0.002) |
| [`scrapecreators/tiktok-search-videos`](../models/scrapecreators/tiktok-search-videos.md) | Searches for TikTok videos by keyword or phrase — the general video search across all of TikTok. | variable (reference: $0.002) |
| [`scrapecreators/tiktok-user-videos`](../models/scrapecreators/tiktok-user-videos.md) | Fetches videos posted by a TikTok user, sortable by latest or most popular — use this to get a creator's video feed or TikToks. | variable (reference: $0.002) |
| [`scrapecreators/tiktok-video`](../models/scrapecreators/tiktok-video.md) | Fetches detailed data for a single TikTok video by URL, including its metadata and engagement stats. | variable (reference: $0.002) |
| [`scrapecreators/tiktok-video-comments`](../models/scrapecreators/tiktok-video-comments.md) | Fetches comments on a TikTok video by URL — useful for reading audience reactions, replies, and engagement. | variable (reference: $0.002) |
| [`scrapecreators/truthsocial-user-posts`](../models/scrapecreators/truthsocial-user-posts.md) | Fetches a paginated list of posts from a Truth Social user, returning text, id, created_at, url, content, account info, media_attachments,… | variable (reference: $0.002) |
| [`scrapecreators/x-post`](../models/scrapecreators/x-post.md) | Retrieves detailed information about a specific tweet by URL, including the author's profile and engagement metrics. | variable (reference: $0.002) |
| [`scrapecreators/x-user-posts`](../models/scrapecreators/x-user-posts.md) | Fetches tweets from a Twitter user's profile by handle. | variable (reference: $0.002) |
| [`scrapecreators/youtube-channel-videos`](../models/scrapecreators/youtube-channel-videos.md) | Fetches a paginated list of videos uploaded by a YouTube channel, including each video's title, URL, thumbnail, view count (views), post… | variable (reference: $0.002) |
| [`scrapecreators/youtube-community-posts`](../models/scrapecreators/youtube-community-posts.md) | Fetches community posts from a YouTube channel's Posts tab, including post ID, URL, content, images, attached video, like count, post… | variable (reference: $0.002) |
| [`scrapecreators/youtube-search`](../models/scrapecreators/youtube-search.md) | Searches YouTube by keyword query and returns matching videos, channels, playlists, shorts, shelves, and live streams. | variable (reference: $0.002) |
| [`scrapecreators/youtube-video`](../models/scrapecreators/youtube-video.md) | Fetches full details for a YouTube video or short, including title, description, thumbnail, view count (views), like count (likes),… | variable (reference: $0.002) |
| [`scrapecreators/youtube-video-comments`](../models/scrapecreators/youtube-video-comments.md) | Fetches comments and replies from a YouTube video, including each comment's text content, author details, like count, reply count, and… | variable (reference: $0.002) |

## Quick start

[Preview `scrapecreators/bluesky-post` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=scrapecreators%2Fbluesky-post) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/bluesky-post", "url": "<url>"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
