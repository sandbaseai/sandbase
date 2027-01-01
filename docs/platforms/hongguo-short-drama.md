# Hongguo Short Drama API: 27 endpoints with pricing and code examples

Call 27 Hongguo Short Drama endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Hongguo Short Drama in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Hongguo%20Short%20Drama%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price |
|---|---|---|
| [`hongguo/categories`](../models/hongguo/categories.md) | List genre categories for Hongguo short dramas, optionally filtered by production type such as live-action, animated, or AI-generated. | $0.002396 per run in this example (actual price may vary) |
| [`hongguo/category-series`](../models/hongguo/category-series.md) | List Hongguo short drama series filtered by genre, production type, target audience, and release window. Returns series metadata,… | $0.012 per run in this example (actual price may vary) |
| [`hongguo/comment-replies`](../models/hongguo/comment-replies.md) | List replies under a Hongguo series review or episode comment using its comment ID. Returns up to 20 replies per page with text, author… | $0.012 per run in this example (actual price may vary) |
| [`hongguo/community-feed`](../models/hongguo/community-feed.md) | List recommended community posts and fan-made videos from Hongguo Short Drama with optional content type filtering. | $0.045 per run in this example (actual price may vary) |
| [`hongguo/community-video`](../models/hongguo/community-video.md) | Look up metadata and metrics for a single Hongguo fan-made video using its ID or community web link. | $0.002396 per run in this example (actual price may vary) |
| [`hongguo/community-videos`](../models/hongguo/community-videos.md) | Retrieve fan-made videos from the Hongguo Short Drama community recommendation feed using optional pagination tokens. | $0.012 per run in this example (actual price may vary) |
| [`hongguo/danmaku`](../models/hongguo/danmaku.md) | List timed on-screen bullet comments for a specific episode of a Hongguo short drama series using its series ID or URL. | $0.012 per run in this example (actual price may vary) |
| [`hongguo/danmaku-stats`](../models/hongguo/danmaku-stats.md) | Get bullet-comment counts, 30-second timeline distributions, and durations for a Hongguo short drama episode using a series ID or link. | $0.002396 per run in this example (actual price may vary) |
| [`hongguo/episode-comments`](../models/hongguo/episode-comments.md) | List viewer comments for a specific episode of a Hongguo short drama series using its series ID, website link, or app share link. Returns… | $0.012 per run in this example (actual price may vary) |
| [`hongguo/episode-stats`](../models/hongguo/episode-stats.md) | Get engagement metrics, including like and comment counts, for a specific episode of a Hongguo drama series using a series URL or ID. | $0.002396 per run in this example (actual price may vary) |
| [`hongguo/episodes`](../models/hongguo/episodes.md) | Retrieve episode counts, completion status, and initial episode identifiers for a Hongguo short drama series using its ID or URL. | $0.003583 per run in this example (actual price may vary) |
| [`hongguo/library-search`](../models/hongguo/library-search.md) | Search Hongguo short dramas matching keywords across titles, cast names, and genre tags. Returns series metadata, episode counts, heat… | $0.045 per run in this example (actual price may vary) |
| [`hongguo/performer-profile`](../models/hongguo/performer-profile.md) | Get profile information and audience engagement metrics for a Hongguo Short Drama actor or director using their profile link or ID. | $0.002396 per run in this example (actual price may vary) |
| [`hongguo/performer-search`](../models/hongguo/performer-search.md) | Search for Hongguo Short Drama performers and directors by name to retrieve profiles, engagement metrics, and notable series. Returns… | $0.045 per run in this example (actual price may vary) |
| [`hongguo/performer-works`](../models/hongguo/performer-works.md) | List short drama series associated with a specific performer or director on Hongguo using their profile link or ID. Returns up to 70… | $0.012 per run in this example (actual price may vary) |
| [`hongguo/post`](../models/hongguo/post.md) | Retrieve content, engagement metrics, and referenced drama series for a specific Hongguo community post or video using its ID or link. | $0.025001 per run in this example (actual price may vary) |
| [`hongguo/post-comments`](../models/hongguo/post-comments.md) | List comments on a Hongguo Short Drama community post or fan-made video using its post ID or web link. | $0.025001 per run in this example (actual price may vary) |
| [`hongguo/post-replies`](../models/hongguo/post-replies.md) | Fetch threaded replies under a specific comment on a Hongguo Short Drama post or fan-made video. Requires a comment ID and optionally… | $0.025001 per run in this example (actual price may vary) |
| [`hongguo/related-series`](../models/hongguo/related-series.md) | List recommended short dramas related to a target series using a series ID, web link, or mobile share URL. | $0.012 per run in this example (actual price may vary) |
| [`hongguo/release-calendar`](../models/hongguo/release-calendar.md) | List upcoming short drama series from Hongguo's reservation chart sorted by expected release date, with an optional limit parameter to cap… | $0.012 per run in this example (actual price may vary) |
| [`hongguo/search`](../models/hongguo/search.md) | Search Hongguo short drama series by keyword and retrieve series metadata, heat scores, episode counts, and engagement figures. Returns 10… | $0.024 per run in this example (actual price may vary) |
| [`hongguo/search-suggest`](../models/hongguo/search-suggest.md) | Get real-time autocomplete suggestions and related entities from the Hongguo search box for any given text prefix or keyword. | $0.002396 per run in this example (actual price may vary) |
| [`hongguo/series-detail`](../models/hongguo/series-detail.md) | Retrieve metadata, performance metrics, episode counts, and cast information for a Hongguo short drama using its series ID or URL. | $0.002396 per run in this example (actual price may vary) |
| [`hongguo/series-index`](../models/hongguo/series-index.md) | List all series on Hongguo with their identifiers, web links, and platform modification timestamps using cursor pagination. | $0.012 per run in this example (actual price may vary) |
| [`hongguo/series-reviews`](../models/hongguo/series-reviews.md) | Retrieve user reviews, ratings, and engagement metrics for a Hongguo drama series using its series ID or web link. | $0.012 per run in this example (actual price may vary) |
| [`hongguo/series-seasons`](../models/hongguo/series-seasons.md) | List all available seasons of a Hongguo short drama series ordered by season number using any season ID or series link. | $0.045 per run in this example (actual price may vary) |
| [`hongguo/toplist`](../models/hongguo/toplist.md) | List top-ranking short drama series across Hongguo leaderboard categories such as hot, prestige, new, and bookmarked dramas. | $0.012 per run in this example (actual price may vary) |

## Quick start

[Preview `hongguo/categories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hongguo%2Fcategories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/categories"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
