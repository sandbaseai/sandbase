# ScrapeCreators API: 41 endpoints with pricing and code examples

Call 41 ScrapeCreators endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`scrapecreators/bluesky-post`](../models/scrapecreators/bluesky-post.md) | Fetches a single Bluesky post by URL, returning the post's record text, author info, embed content, replyCount, repostCount, likeCount,… | about $0.002 per call |
| [`scrapecreators/bluesky-user-posts`](../models/scrapecreators/bluesky-user-posts.md) | Fetches a paginated feed of posts from a Bluesky user, returning each post's uri, record text, author info, embed content, replyCount,… | about $0.002 per call |
| [`scrapecreators/facebook-comment-replies`](../models/scrapecreators/facebook-comment-replies.md) | Get the replies to a comment with cursor-based pagination. | about $0.002 per call |
| [`scrapecreators/facebook-group-posts`](../models/scrapecreators/facebook-group-posts.md) | Fetches posts from a public Facebook group, limited to 3 posts per page due to API limitations. | about $0.002 per call |
| [`scrapecreators/facebook-post`](../models/scrapecreators/facebook-post.md) | Retrieves a single public Facebook post or reel by URL. | about $0.002 per call |
| [`scrapecreators/facebook-post-comments`](../models/scrapecreators/facebook-post-comments.md) | Fetches comments from a Facebook post or reel with cursor-based pagination. | about $0.002 per call |
| [`scrapecreators/facebook-profile-posts`](../models/scrapecreators/facebook-profile-posts.md) | Returns publicly visible Facebook profile posts, limited to 3 posts per page due to API limitations. | about $0.002 per call |
| [`scrapecreators/facebook-profile-reels`](../models/scrapecreators/facebook-profile-reels.md) | Fetches up to 10 reels per request from a public Facebook page. | about $0.002 per call |
| [`scrapecreators/instagram-hashtag-posts`](../models/scrapecreators/instagram-hashtag-posts.md) | Use this when you know the exact hashtag and want Google-indexed public Instagram posts or reels, optional date filters, and pagination. | about $0.002 per call |
| [`scrapecreators/instagram-post`](../models/scrapecreators/instagram-post.md) | Fetches detailed metadata for a single Instagram post or reel by shortcode or URL. | about $0.002 per call |
| [`scrapecreators/instagram-post-comments`](../models/scrapecreators/instagram-post-comments.md) | Retrieves comments on a public Instagram post or reel. | about $0.002 per call |
| [`scrapecreators/instagram-search-reels`](../models/scrapecreators/instagram-search-reels.md) | Use this when you only want Google-indexed Instagram reels matching a keyword or phrase, with optional date filters and pagination. | about $0.002 per call |
| [`scrapecreators/instagram-user-posts`](../models/scrapecreators/instagram-user-posts.md) | Returns a paginated feed of a user's public Instagram posts, including reels, photos, videos, and carousels. | about $0.002 per call |
| [`scrapecreators/instagram-user-reels`](../models/scrapecreators/instagram-user-reels.md) | Returns a paginated list of a user's public Instagram reels (short-form videos). | about $0.002 per call |
| [`scrapecreators/linkedin-company-posts`](../models/scrapecreators/linkedin-company-posts.md) | Retrieves paginated posts from a LinkedIn company or school page, including each post's URL, ID, publication date, and full text content. | about $0.002 per call |
| [`scrapecreators/linkedin-post`](../models/scrapecreators/linkedin-post.md) | Fetches a single LinkedIn post or article, returning the title, headline, full description text, author info with follower count,… | about $0.002 per call |
| [`scrapecreators/linkedin-search-posts`](../models/scrapecreators/linkedin-search-posts.md) | Finds public LinkedIn posts, feed updates, and Pulse articles by keyword using Google Search, then returns post details such as… | about $0.002 per call |
| [`scrapecreators/pinterest-board`](../models/scrapecreators/pinterest-board.md) | Fetches a paginated list of pins from a Pinterest board by URL, returning each pin's id, description, title, images, board info, pin_join… | about $0.002 per call |
| [`scrapecreators/pinterest-pin`](../models/scrapecreators/pinterest-pin.md) | Fetches detailed information about a single Pinterest pin by URL, returning title, description, link, dominantColor, originPinner, pinner,… | about $0.002 per call |
| [`scrapecreators/pinterest-search-pins`](../models/scrapecreators/pinterest-search-pins.md) | Searches Pinterest for pins matching a query, returning results with id, url, title, description, images, link, domain, board info, and… | about $0.002 per call |
| [`scrapecreators/reddit-post-comments`](../models/scrapecreators/reddit-post-comments.md) | Retrieves comments and post details from a Reddit post by URL. | about $0.002 per call |
| [`scrapecreators/reddit-search-posts`](../models/scrapecreators/reddit-search-posts.md) | Searches across all of Reddit for posts or comments matching a query. | about $0.002 per call |
| [`scrapecreators/reddit-subreddit-posts`](../models/scrapecreators/reddit-subreddit-posts.md) | Fetches posts from a subreddit with sorting and filtering options. | about $0.002 per call |
| [`scrapecreators/threads-post`](../models/scrapecreators/threads-post.md) | Fetches a single Threads post by URL, returning the post's caption, like_count, view_counts, reshare_count, direct_reply_count,… | about $0.002 per call |
| [`scrapecreators/threads-search-posts`](../models/scrapecreators/threads-search-posts.md) | Searches Threads for posts matching a keyword, returning up to 10 results with caption text, like_count, reshare_count,… | about $0.002 per call |
| [`scrapecreators/threads-user-posts`](../models/scrapecreators/threads-user-posts.md) | Fetches the most recent posts from a Threads user, returning id, caption text, code, like_count, reshare_count, direct_reply_count,… | about $0.002 per call |
| [`scrapecreators/tiktok-search-videos`](../models/scrapecreators/tiktok-search-videos.md) | Searches for TikTok videos by keyword or phrase — the general video search across all of TikTok. | about $0.002 per call |
| [`scrapecreators/tiktok-user-videos`](../models/scrapecreators/tiktok-user-videos.md) | Fetches videos posted by a TikTok user, sortable by latest or most popular — use this to get a creator's video feed or TikToks. | about $0.002 per call |
| [`scrapecreators/tiktok-video`](../models/scrapecreators/tiktok-video.md) | Fetches detailed data for a single TikTok video by URL, including its metadata and engagement stats. | about $0.002 per call |
| [`scrapecreators/tiktok-video-comments`](../models/scrapecreators/tiktok-video-comments.md) | Fetches comments on a TikTok video by URL — useful for reading audience reactions, replies, and engagement. | about $0.002 per call |
| [`scrapecreators/truthsocial-post`](../models/scrapecreators/truthsocial-post.md) | Fetches a single Truth Social post by URL, returning text, id, created_at, url, content, account details, media_attachments, card link… | about $0.002 per call |
| [`scrapecreators/truthsocial-user-posts`](../models/scrapecreators/truthsocial-user-posts.md) | Fetches a paginated list of posts from a Truth Social user, returning text, id, created_at, url, content, account info, media_attachments,… | about $0.002 per call |
| [`scrapecreators/x-community-posts`](../models/scrapecreators/x-community-posts.md) | Fetches tweets posted within a Twitter/X Community by URL. | about $0.002 per call |
| [`scrapecreators/x-post`](../models/scrapecreators/x-post.md) | Retrieves detailed information about a specific tweet by URL, including the author's profile and engagement metrics. | about $0.002 per call |
| [`scrapecreators/x-user-posts`](../models/scrapecreators/x-user-posts.md) | Fetches tweets from a Twitter user's profile by handle. | about $0.002 per call |
| [`scrapecreators/youtube-channel-videos`](../models/scrapecreators/youtube-channel-videos.md) | Fetches a paginated list of videos uploaded by a YouTube channel, including each video's title, URL, thumbnail, view count (views), post… | about $0.002 per call |
| [`scrapecreators/youtube-community-post`](../models/scrapecreators/youtube-community-post.md) | Retrieves the full details of a YouTube community post, including its text content, attached images, like count, post date, and associated… | about $0.002 per call |
| [`scrapecreators/youtube-community-posts`](../models/scrapecreators/youtube-community-posts.md) | Fetches community posts from a YouTube channel's Posts tab, including post ID, URL, content, images, attached video, like count, post… | about $0.002 per call |
| [`scrapecreators/youtube-search`](../models/scrapecreators/youtube-search.md) | Searches YouTube by keyword query and returns matching videos, channels, playlists, shorts, shelves, and live streams. | about $0.002 per call |
| [`scrapecreators/youtube-video`](../models/scrapecreators/youtube-video.md) | Fetches full details for a YouTube video or short, including title, description, thumbnail, view count (views), like count (likes),… | about $0.002 per call |
| [`scrapecreators/youtube-video-comments`](../models/scrapecreators/youtube-video-comments.md) | Fetches comments and replies from a YouTube video, including each comment's text content, author details, like count, reply count, and… | about $0.002 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/bluesky-post", "url": "<url>"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
