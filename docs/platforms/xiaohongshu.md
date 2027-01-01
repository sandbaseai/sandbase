# Xiaohongshu API: 74 endpoints with pricing and code examples

Call 74 Xiaohongshu endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Xiaohongshu in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Xiaohongshu%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price |
|---|---|---|
| [`xiaohongshu/app-v2/creator-hot-inspiration-feed`](../models/xiaohongshu/app-v2/creator-hot-inspiration-feed.md) | Retrieves creator center hot inspiration feed items with topic titles, popularity scores, and deeplinks. Supports pagination using a… | $0.01 per call |
| [`xiaohongshu/app-v2/creator-inspiration-feed`](../models/xiaohongshu/app-v2/creator-inspiration-feed.md) | Returns recommended inspiration feed items and trending topics from Xiaohongshu (RED). Supports cursor-based pagination and filtering by… | $0.01 per call |
| [`xiaohongshu/app-v2/image-note-detail`](../models/xiaohongshu/app-v2/image-note-detail.md) | Returns detailed information for a Xiaohongshu image note. Queries accept a specific note identifier or a post sharing link from the app… | $0.01 per call |
| [`xiaohongshu/app-v2/note-comments`](../models/xiaohongshu/app-v2/note-comments.md) | Get the comments on a Xiaohongshu note: comment text, time, likes, reply counts and location, with sorting and cursor pagination. | $0.01 per call |
| [`xiaohongshu/app-v2/product-detail`](../models/xiaohongshu/app-v2/product-detail.md) | Returns detailed product information for a specified SKU on Xiaohongshu (RED). Supply a product SKU identifier along with optional source… | $0.01 per call |
| [`xiaohongshu/app-v2/product-recommendations`](../models/xiaohongshu/app-v2/product-recommendations.md) | Returns a list of recommended products based on a specified product SKU ID. Supports region-based filtering and cursor pagination. | $0.01 per call |
| [`xiaohongshu/app-v2/product-review-overview`](../models/xiaohongshu/app-v2/product-review-overview.md) | Returns product review statistics and feedback details for a specific item on Xiaohongshu (RED), filtered by SKU identifier and tab type. | $0.01 per call |
| [`xiaohongshu/app-v2/product-reviews`](../models/xiaohongshu/app-v2/product-reviews.md) | Returns customer reviews for a specified Xiaohongshu e-commerce SKU. Supports pagination, sorting strategy selection, and filtering for… | $0.01 per call |
| [`xiaohongshu/app-v2/search-groups`](../models/xiaohongshu/app-v2/search-groups.md) | Searches Xiaohongshu community groups by keyword with support for pagination, recommendation flags, and search filters. | $0.01 per call |
| [`xiaohongshu/app-v2/search-images`](../models/xiaohongshu/app-v2/search-images.md) | Returns image notes and matching post metadata for a specified search keyword. Results include image URLs, engagement metrics, note… | $0.01 per call |
| [`xiaohongshu/app-v2/search-notes`](../models/xiaohongshu/app-v2/search-notes.md) | Search Xiaohongshu (RED / Little Red Book) notes by keyword and get titles, authors, cover images and like, collect, comment and share… | $0.01 per call |
| [`xiaohongshu/app-v2/search-products`](../models/xiaohongshu/app-v2/search-products.md) | Returns Xiaohongshu product search results based on a target keyword. Includes product card details, goods identifiers, stock status, and… | $0.01 per call |
| [`xiaohongshu/app-v2/search-users`](../models/xiaohongshu/app-v2/search-users.md) | Returns Xiaohongshu user profiles matching a specified query term. Includes user identifiers, verification details, and follower count… | $0.01 per call |
| [`xiaohongshu/app-v2/topic-feed`](../models/xiaohongshu/app-v2/topic-feed.md) | Returns a list of notes listed under a specified topic page on Xiaohongshu (RED). Supports sorting options and cursor pagination using… | $0.01 per call |
| [`xiaohongshu/app-v2/topic-info`](../models/xiaohongshu/app-v2/topic-info.md) | Returns topic page details such as topic name, view count, discussion count, and share info by topic page ID. Supports passing optional… | $0.01 per call |
| [`xiaohongshu/app-v2/user-faved-notes`](../models/xiaohongshu/app-v2/user-faved-notes.md) | Returns a paginated list of notes favorited by a specified Xiaohongshu (RED) user. Supports querying by user ID or profile share link,… | $0.01 per call |
| [`xiaohongshu/app-v2/user-info`](../models/xiaohongshu/app-v2/user-info.md) | Returns detailed profile data for a Xiaohongshu user. Look up accounts by providing either a specific user identifier or a profile share… | $0.01 per call |
| [`xiaohongshu/app-v2/user-posted-notes`](../models/xiaohongshu/app-v2/user-posted-notes.md) | Retrieves a list of notes posted by a specific Xiaohongshu user with cursor pagination. Query by providing a user identifier or a shared… | $0.01 per call |
| [`xiaohongshu/app-v2/video-note-detail`](../models/xiaohongshu/app-v2/video-note-detail.md) | Returns detailed metadata for a video note on Xiaohongshu (RED) using an identifier or a share link. | $0.01 per call |
| [`xiaohongshu/creator-hot-inspiration-feed`](../models/xiaohongshu/creator-hot-inspiration-feed.md) | Get the Xiaohongshu (RedNote) creator center hot inspiration feed with cursor pagination. Use it to discover inspiration for content… | $0.021429 per call |
| [`xiaohongshu/ec/product-detail`](../models/xiaohongshu/ec/product-detail.md) | Get a Xiaohongshu (RedNote) shop product by SKU ID, with title, price, images, specifications, seller and sales information. | $0.028571 per call |
| [`xiaohongshu/ec/search-products`](../models/xiaohongshu/ec/search-products.md) | Search products sold in Xiaohongshu (RedNote) shops by keyword, with price, sales and shop info. | $0.028571 per call |
| [`xiaohongshu/followers-list`](../models/xiaohongshu/followers-list.md) | List followers of a specified Xiaohongshu account using a user ID or profile URL. Returns follower profile information, note counts, and… | $0.008334 per run in this example (actual price may vary) |
| [`xiaohongshu/following-list`](../models/xiaohongshu/following-list.md) | List the accounts followed by a specific Xiaohongshu user using their profile ID or profile URL. | $0.008334 per run in this example (actual price may vary) |
| [`xiaohongshu/hot-search`](../models/xiaohongshu/hot-search.md) | Search Xiaohongshu (RedNote) hot-content entries with optional keyword, content-category path, pagination, ranking metric, and time-range… | $0.021429 per call |
| [`xiaohongshu/note-comment`](../models/xiaohongshu/note-comment.md) | Get comments for a Xiaohongshu (RedNote) note with cursor pagination and normal, latest, or like-count sorting. Use it to support feedback… | $0.021429 per call |
| [`xiaohongshu/note-detail`](../models/xiaohongshu/note-detail.md) | Get Xiaohongshu (RedNote) details for a note identified by a note ID or supported explore URL. Use it to perform direct note lookup and… | $0.021429 per call |
| [`xiaohongshu/note-location`](../models/xiaohongshu/note-location.md) | Look up the geographical location details tagged on a specific Xiaohongshu note using its URL. | $0.008334 per run in this example (actual price may vary) |
| [`xiaohongshu/note-read-count`](../models/xiaohongshu/note-read-count.md) | Get detailed metadata and available read count statistics for a specific Xiaohongshu post using its note ID. | $0.071429 per call |
| [`xiaohongshu/pgy-v2/blogger-user-id`](../models/xiaohongshu/pgy-v2/blogger-user-id.md) | Get a Xiaohongshu Pugongying creator profile and cooperation quote information for a known user ID. Use it to review a creator before… | $0.021429 per call |
| [`xiaohongshu/pgy-v2/blogger-v2`](../models/xiaohongshu/pgy-v2/blogger-v2.md) | Search Xiaohongshu Pugongying creators with campaign filters and sorting by followers, daily-note median reads or interactions, or quoted… | $0.071429 per call |
| [`xiaohongshu/pgy-v2/content-square-search-note-v2`](../models/xiaohongshu/pgy-v2/content-square-search-note-v2.md) | Search Xiaohongshu Pugongying Content Square notes by keyword or browse all notes, with business-category, ranking, time-window, and page… | $0.021429 per call |
| [`xiaohongshu/pgy-v2/data-core-data`](../models/xiaohongshu/pgy-v2/data-core-data.md) | Get Xiaohongshu Pugongying core data for a creator with business, note-type, date-range, and advertisement filters. Use it to compare… | $0.021429 per call |
| [`xiaohongshu/pgy-v2/data-v2-cost-effective`](../models/xiaohongshu/pgy-v2/data-v2-cost-effective.md) | Get the Xiaohongshu Pugongying cost-effectiveness analysis for a known creator. Use it to assess cooperation efficiency when comparing… | $0.021429 per call |
| [`xiaohongshu/pgy-v2/data-v2-kol-content-tags`](../models/xiaohongshu/pgy-v2/data-v2-kol-content-tags.md) | Content category tags of a Xiaohongshu (RedNote) Pugongying creator by user ID, showing which subjects the creator publishes about. | $0.021429 per call |
| [`xiaohongshu/pgy-v2/data-v2-notes-detail`](../models/xiaohongshu/pgy-v2/data-v2-notes-detail.md) | Get a paginated Xiaohongshu Pugongying creator note list with advertisement, sort-order, note-type, and third-platform filters. Use it to… | $0.021429 per call |
| [`xiaohongshu/pgy-v2/data-v3-data-summary`](../models/xiaohongshu/pgy-v2/data-v3-data-summary.md) | Get the Xiaohongshu Pugongying data summary for a creator's daily or cooperation notes. Use it to compare aggregate creator performance… | $0.021429 per call |
| [`xiaohongshu/pgy-v2/data-v3-fans-summary`](../models/xiaohongshu/pgy-v2/data-v3-fans-summary.md) | Get the Xiaohongshu Pugongying follower summary for a known creator. Use it to review the account's aggregate audience status before… | $0.021429 per call |
| [`xiaohongshu/pgy-v2/data-v3-notes-rate`](../models/xiaohongshu/pgy-v2/data-v3-notes-rate.md) | Get Xiaohongshu Pugongying aggregate note performance metrics for a creator with business, note-type, date-range, and advertisement… | $0.021429 per call |
| [`xiaohongshu/pgy-v2/kol-similar-kol`](../models/xiaohongshu/pgy-v2/kol-similar-kol.md) | Get paginated Xiaohongshu Pugongying creators similar to a known creator. Use it to expand a campaign shortlist from an existing reference… | $0.021429 per call |
| [`xiaohongshu/pgy-v2/note-id-detail`](../models/xiaohongshu/pgy-v2/note-id-detail.md) | Get Xiaohongshu Pugongying details for a known note ID. Use it to review an individual note during creator or campaign research. | $0.021429 per call |
| [`xiaohongshu/pgy-v2/user-id-fans-overall-new-history`](../models/xiaohongshu/pgy-v2/user-id-fans-overall-new-history.md) | Get Xiaohongshu Pugongying follower history for a creator over the selected 30- or 90-day period. Use it to track total followers or… | $0.021429 per call |
| [`xiaohongshu/pgy-v2/user-id-fans-profile`](../models/xiaohongshu/pgy-v2/user-id-fans-profile.md) | Get Xiaohongshu Pugongying follower profile data for a known creator. Use it to review a creator's audience profile during campaign… | $0.021429 per call |
| [`xiaohongshu/pgy/blogger-core-data`](../models/xiaohongshu/pgy/blogger-core-data.md) | Returns Pugongying core performance metrics and daily trend data for a specified Xiaohongshu blogger, filterable by date range, note type,… | $0.02 per call |
| [`xiaohongshu/pgy/blogger-data-summary`](../models/xiaohongshu/pgy/blogger-data-summary.md) | Returns an account-level data summary for a Xiaohongshu blogger on the Pugongying (PGY) platform based on the specified blogger user ID. | $0.02 per call |
| [`xiaohongshu/pgy/blogger-detail`](../models/xiaohongshu/pgy/blogger-detail.md) | Retrieves detailed profile information for a specific Xiaohongshu blogger on the PGY platform using their user ID. Returns creator metrics… | $0.02 per call |
| [`xiaohongshu/pgy/blogger-fans-history`](../models/xiaohongshu/pgy/blogger-fans-history.md) | Returns historical follower growth counts for a Xiaohongshu Pugongying blogger over time based on user ID and a selected date range. | $0.02 per call |
| [`xiaohongshu/pgy/blogger-fans-profile`](../models/xiaohongshu/pgy/blogger-fans-profile.md) | Returns demographic distributions for a blogger's follower base, including gender, age, region, interests, and device types, filtered by… | $0.02 per call |
| [`xiaohongshu/pgy/blogger-fans-summary`](../models/xiaohongshu/pgy/blogger-fans-summary.md) | Returns an overview of a Xiaohongshu blogger audience on PGY, including fan scale and activity metrics. Looks up fan statistics for a… | $0.02 per call |
| [`xiaohongshu/pgy/blogger-filter-options`](../models/xiaohongshu/pgy/blogger-filter-options.md) | Get PGY blogger filter options on Xiaohongshu. Returns the platform data as structured JSON. | $0.02 per call |
| [`xiaohongshu/pgy/blogger-list`](../models/xiaohongshu/pgy/blogger-list.md) | Returns a paginated list of cooperable Xiaohongshu Pugongying bloggers matched under a specific brand. Filter candidate creators using… | $0.02 per call |
| [`xiaohongshu/pgy/blogger-notes`](../models/xiaohongshu/pgy/blogger-notes.md) | Returns notes posted by a specific blogger on the Xiaohongshu Pugongying platform. Supports filtering by note type, content tag, feature… | $0.02 per call |
| [`xiaohongshu/pgy/blogger-notes-rate`](../models/xiaohongshu/pgy/blogger-notes-rate.md) | Returns overall note performance metrics from a creator's data overview on Pugongying. Supports filtering by date range, note format, and… | $0.02 per call |
| [`xiaohongshu/pgy/blogger-notes-v2`](../models/xiaohongshu/pgy/blogger-notes-v2.md) | Get PGY blogger note cases v2 (cross-platform) on Xiaohongshu. Returns the platform data as structured JSON. | $0.02 per call |
| [`xiaohongshu/pgy/blogger-similar`](../models/xiaohongshu/pgy/blogger-similar.md) | Get PGY similar bloggers on Xiaohongshu. Returns the platform data as structured JSON. | $0.02 per call |
| [`xiaohongshu/pgy/content-square`](../models/xiaohongshu/pgy/content-square.md) | PGY content square leaderboards on Xiaohongshu. Returns the platform data as structured JSON. | $0.02 per call |
| [`xiaohongshu/pgy/keyword-daily`](../models/xiaohongshu/pgy/keyword-daily.md) | PGY keyword daily trend on Xiaohongshu. Returns the platform data as structured JSON. | $0.02 per call |
| [`xiaohongshu/pgy/keyword-related`](../models/xiaohongshu/pgy/keyword-related.md) | PGY related keywords on Xiaohongshu. Returns the platform data as structured JSON. | $0.02 per call |
| [`xiaohongshu/pgy/keyword-stat`](../models/xiaohongshu/pgy/keyword-stat.md) | PGY keyword overview on Xiaohongshu. Returns the platform data as structured JSON. | $0.02 per call |
| [`xiaohongshu/pgy/live-blogger-list`](../models/xiaohongshu/pgy/live-blogger-list.md) | PGY live blogger square on Xiaohongshu. Returns the platform data as structured JSON. | $0.02 per call |
| [`xiaohongshu/pgy/note-comments`](../models/xiaohongshu/pgy/note-comments.md) | Get PGY note featured comments on Xiaohongshu. Returns the platform data as structured JSON. | $0.01 per call |
| [`xiaohongshu/pgy/note-detail`](../models/xiaohongshu/pgy/note-detail.md) | Returns detailed information for a specific Pugongying (PGY) note on Xiaohongshu (RED). Look up content and metadata using a note… | $0.02 per call |
| [`xiaohongshu/search-note`](../models/xiaohongshu/search-note.md) | Search Xiaohongshu (RedNote) notes by keyword with page-based pagination, sorting and note-type filters. The V2 noteTime filter may return… | $0.021429 per call |
| [`xiaohongshu/search-recommend`](../models/xiaohongshu/search-recommend.md) | Get Xiaohongshu (RedNote) search keyword suggestions for a submitted seed term. Use it to expand query sets, refine content-research… | $0.021429 per call |
| [`xiaohongshu/search-user`](../models/xiaohongshu/search-user.md) | Search Xiaohongshu (RedNote) users by keyword with page-based pagination. Use it to support creator discovery, account research, and… | $0.021429 per call |
| [`xiaohongshu/share-url-resolve`](../models/xiaohongshu/share-url-resolve.md) | Resolve a Xiaohongshu short share link to obtain its full public redirect URL. Supply a standard xhslink.com share URL to retrieve the… | $0.071429 per call |
| [`xiaohongshu/transcript`](../models/xiaohongshu/transcript.md) | Get transcripts and structured text analysis from Xiaohongshu video notes using a note link or identifier. | $0.025001 per run in this example (actual price may vary) |
| [`xiaohongshu/user`](../models/xiaohongshu/user.md) | Get a Xiaohongshu (RedNote) user profile from a user ID or supported profile URL. Use it to support creator discovery, account research,… | $0.021429 per call |
| [`xiaohongshu/user-note-list`](../models/xiaohongshu/user-note-list.md) | Get a user's published public Xiaohongshu (RedNote) notes by user ID or supported profile URL, with lastCursor pagination. This endpoint… | $0.021429 per call |
| [`xiaohongshu/web-v3/homefeed`](../models/xiaohongshu/web-v3/homefeed.md) | Retrieves recommended notes from the Xiaohongshu homepage feed. Supports filtering by category channel, restricting results to image… | $0.01 per call |
| [`xiaohongshu/web-v3/homefeed-categories`](../models/xiaohongshu/web-v3/homefeed-categories.md) | Returns a list of available homefeed category channels on Xiaohongshu (RED). Use this endpoint to inspect valid category identifiers for… | $0.01 per call |
| [`xiaohongshu/web-v3/note-detail`](../models/xiaohongshu/web-v3/note-detail.md) | Returns detailed information for a specific Xiaohongshu note using its identifier and security token obtained from a web share link. | $0.01 per call |
| [`xiaohongshu/web-v3/search-suggest`](../models/xiaohongshu/web-v3/search-suggest.md) | Returns search query suggestions and autocomplete terms from Xiaohongshu (RED). Accepts an optional search query prefix to surface… | $0.01 per call |
| [`xiaohongshu/web-v3/user-info`](../models/xiaohongshu/web-v3/user-info.md) | Returns public profile details and interaction metrics for a specific Xiaohongshu account based on the provided user ID. | $0.01 per call |

## Quick start

[Preview `xiaohongshu/app-v2/creator-hot-inspiration-feed` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=xiaohongshu%2Fapp-v2%2Fcreator-hot-inspiration-feed) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xiaohongshu/app-v2/creator-hot-inspiration-feed", "cursor": "股票"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
