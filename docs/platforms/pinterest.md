# Pinterest API: 56 endpoints with pricing and code examples

Call 56 Pinterest endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Pinterest in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Pinterest%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price |
|---|---|---|
| [`pinterest/ad-detail`](../models/pinterest/ad-detail.md) | Retrieve targeting criteria, estimated reach, and creative metadata for a specific Pinterest advertisement using its numeric ad ID. | $0.001 per run in this example (actual price may vary) |
| [`pinterest/ads`](../models/pinterest/ads.md) | List advertisements running on Pinterest filtered by country, date range, and demographic targeting criteria. | $0.002396 per run in this example (actual price may vary) |
| [`pinterest/advertiser-search`](../models/pinterest/advertiser-search.md) | Search for Pinterest advertisers by name prefix and retrieve matching account names with their search ranks. | $0.002396 per run in this example (actual price may vary) |
| [`pinterest/board`](../models/pinterest/board.md) | Returns a paginated list of pins from a specified Pinterest board URL, including pin metadata, images, and aggregated pin metrics. | $0.018 per call |
| [`pinterest/board-collaborators`](../models/pinterest/board-collaborators.md) | List the collaborators of a Pinterest group board using its URL or path. Returns user profile details, follower counts, and verification… | $0.045 per run in this example (actual price may vary) |
| [`pinterest/board-detail`](../models/pinterest/board-detail.md) | Get metadata and statistics for a Pinterest board using its URL. | $0.002084 per run in this example (actual price may vary) |
| [`pinterest/board-recent-pins`](../models/pinterest/board-recent-pins.md) | List recent pins from a Pinterest board using a board URL or path. | $0.002084 per run in this example (actual price may vary) |
| [`pinterest/board-recommendations`](../models/pinterest/board-recommendations.md) | List recommended pins suggested for a specific Pinterest board using its URL. Returns image URLs, engagement metrics, author profiles, and… | $0.026396 per run in this example (actual price may vary) |
| [`pinterest/board-search`](../models/pinterest/board-search.md) | Search Pinterest boards by keyword and retrieve board metadata, pin counts, and owner details. | $0.036 per run in this example (actual price may vary) |
| [`pinterest/board-sections`](../models/pinterest/board-sections.md) | List the sections organized within a specific Pinterest board using its URL or path. | $0.06 per run in this example (actual price may vary) |
| [`pinterest/comment-likers`](../models/pinterest/comment-likers.md) | List users who liked a specific Pinterest comment using its comment identifier. Returns profile details such as usernames, follower… | $0.025001 per run in this example (actual price may vary) |
| [`pinterest/comment-replies`](../models/pinterest/comment-replies.md) | List replies to a specific Pinterest comment using its comment ID. Returns reply message text, author profile metadata, posting dates, and… | $0.048 per run in this example (actual price may vary) |
| [`pinterest/comments`](../models/pinterest/comments.md) | List user comments, feedback, and reaction metrics for a specified Pinterest pin using its thread ID or pin URL. | $0.024 per run in this example (actual price may vary) |
| [`pinterest/domain-info`](../models/pinterest/domain-info.md) | Look up Pinterest platform metadata, internal identifiers, and associated pin thumbnails for a target website domain. | $0.009 per run in this example (actual price may vary) |
| [`pinterest/featured-boards`](../models/pinterest/featured-boards.md) | List currently featured boards on Pinterest along with engagement counts, descriptions, and owner details. | $0.045 per run in this example (actual price may vary) |
| [`pinterest/followers-list`](../models/pinterest/followers-list.md) | List followers of a specific Pinterest account using their username. Returns profile details, follower counts, and verification status for… | $0.071749 per run in this example (actual price may vary) |
| [`pinterest/following-list`](../models/pinterest/following-list.md) | List the accounts that a target Pinterest user follows using their profile handle. | $0.045 per run in this example (actual price may vary) |
| [`pinterest/image-search`](../models/pinterest/image-search.md) | Search Pinterest pins that visually match an input image or cropped region. Returns pin details including image links, external source… | $0.045 per run in this example (actual price may vary) |
| [`pinterest/interest-search`](../models/pinterest/interest-search.md) | Search Pinterest's official interest categories by keyword to retrieve matching taxonomy topics and their IDs. | $0.045 per run in this example (actual price may vary) |
| [`pinterest/keyword-audience`](../models/pinterest/keyword-audience.md) | Get the age and gender breakdown of users who searched for a specific keyword on Pinterest over the past year. | $0.024 per run in this example (actual price may vary) |
| [`pinterest/keyword-trend`](../models/pinterest/keyword-trend.md) | Get historical weekly search trend metrics and predictions for specific Pinterest keywords across target regions. | $0.001188 per run in this example (actual price may vary) |
| [`pinterest/merchant-info`](../models/pinterest/merchant-info.md) | Look up verified merchant details, compliance records, and profile badges for a Pinterest account using its username. | $0.009 per run in this example (actual price may vary) |
| [`pinterest/pin`](../models/pinterest/pin.md) | Returns detailed information for a single Pinterest pin using its page URL. Supports an optional setting to return a trimmed response… | $0.018 per call |
| [`pinterest/pin-keywords`](../models/pinterest/pin-keywords.md) | Get keyword tags and search guide phrases linked to a specific Pinterest pin using its URL or numeric ID. | $0.045 per run in this example (actual price may vary) |
| [`pinterest/pin-stats`](../models/pinterest/pin-stats.md) | Look up engagement metrics for a specific Pinterest pin using its thread identifier. Returns save, comment, and tried counts alongside… | $0.001 per run in this example (actual price may vary) |
| [`pinterest/product-categories`](../models/pinterest/product-categories.md) | List the taxonomy of Pinterest product categories including category identifiers, hierarchical relationships, and display ranks without… | $0.001 per run in this example (actual price may vary) |
| [`pinterest/product-category-trends`](../models/pinterest/product-category-trends.md) | Get historical weekly trend metrics for a specific Pinterest product category using its numeric category identifier. | $0.0045 per run in this example (actual price may vary) |
| [`pinterest/product-search`](../models/pinterest/product-search.md) | Search Pinterest for shoppable product pins matching specific keywords, price boundaries, and retailer domains. | $0.032396 per run in this example (actual price may vary) |
| [`pinterest/profile`](../models/pinterest/profile.md) | Get public profile metrics, account metadata, and content totals for a Pinterest user by their handle. | $0.002084 per run in this example (actual price may vary) |
| [`pinterest/related-keyword-trends`](../models/pinterest/related-keyword-trends.md) | Look up search terms related to a specified keyword along with their weekly relative search volume over time. Filter results by… | $0.001 per run in this example (actual price may vary) |
| [`pinterest/related-pins`](../models/pinterest/related-pins.md) | Get Pins related to a target Pin using its URL or numeric ID. | $0.002876 per run in this example (actual price may vary) |
| [`pinterest/resolve-pin`](../models/pinterest/resolve-pin.md) | Look up standard numeric Pin IDs and direct Pin links using an encrypted identifier, author username, and image URL. | $0.001 per run in this example (actual price may vary) |
| [`pinterest/search`](../models/pinterest/search.md) | Search Pinterest pins by keyword and get pin IDs, URLs, titles, descriptions and images, with cursor pagination. | $0.018 per call |
| [`pinterest/search-refinements`](../models/pinterest/search-refinements.md) | Get suggested search guide filters, attribute categories, and related search phrases for a specified keyword on Pinterest. | $0.002396 per run in this example (actual price may vary) |
| [`pinterest/search-suggest`](../models/pinterest/search-suggest.md) | Get autocomplete search queries and account suggestions for a specified keyword on Pinterest. | $0.003583 per run in this example (actual price may vary) |
| [`pinterest/seasonal-moment-trends`](../models/pinterest/seasonal-moment-trends.md) | Look up seasonal engagement timelines and trend metrics for specific holidays or events on Pinterest by moment name and geographic region. | $0.025001 per run in this example (actual price may vary) |
| [`pinterest/seasonal-moments`](../models/pinterest/seasonal-moments.md) | List ranked seasonal events and holiday trends on Pinterest with timing milestones like takeoff dates, peak dates, and activity phases. | $0.001 per run in this example (actual price may vary) |
| [`pinterest/section-pins`](../models/pinterest/section-pins.md) | List pins located within a specific Pinterest board section using its section ID. | $0.024 per run in this example (actual price may vary) |
| [`pinterest/shop-search`](../models/pinterest/shop-search.md) | Search shoppable product Pins from Pinterest's Window Shop by keyword. Returns product listings with merchant links, images, titles, and… | $0.045 per run in this example (actual price may vary) |
| [`pinterest/similar-pins`](../models/pinterest/similar-pins.md) | Get visually and contextually similar Pinterest pins based on an existing pin URL or identifier. | $0.048 per run in this example (actual price may vary) |
| [`pinterest/today-articles`](../models/pinterest/today-articles.md) | List curated editorial articles and trending stories featured on the Pinterest Today tab without requiring any input parameters. | $0.045 per run in this example (actual price may vary) |
| [`pinterest/topic-categories`](../models/pinterest/topic-categories.md) | List featured topic categories on Pinterest along with category identifiers, ranks, and cover images without requiring input parameters. | $0.001 per run in this example (actual price may vary) |
| [`pinterest/topic-info`](../models/pinterest/topic-info.md) | Look up topic information from Pinterest, including follower counts, related boards, subtopics, and trending searches using a topic ID or… | $0.001188 per run in this example (actual price may vary) |
| [`pinterest/topic-pins`](../models/pinterest/topic-pins.md) | List pins associated with a specific Pinterest topic using a topic ID or topic URL. | $0.036 per run in this example (actual price may vary) |
| [`pinterest/trend-reports`](../models/pinterest/trend-reports.md) | Retrieve curated Pinterest trend reports containing trending topics, descriptions, related search terms, and sample pin identifiers. | $0.001 per run in this example (actual price may vary) |
| [`pinterest/trending-keywords`](../models/pinterest/trending-keywords.md) | List trending search terms and keyword growth metrics on Pinterest by geographic region and trend timeframe. | $0.06 per run in this example (actual price may vary) |
| [`pinterest/trending-product-categories`](../models/pinterest/trending-product-categories.md) | List trending product categories on Pinterest with growth metrics filtered by geographic region, age, and gender. | $0.001 per run in this example (actual price may vary) |
| [`pinterest/trending-topics`](../models/pinterest/trending-topics.md) | List current trending topics on Pinterest by geographic region, including monthly growth metrics, related keywords, and sample image links. | $0.001 per run in this example (actual price may vary) |
| [`pinterest/user-boards`](../models/pinterest/user-boards.md) | Get a Pinterest user's boards by username: board name, URL, description, pin and follower counts, cover images and creation date. | $0.018 per call |
| [`pinterest/user-created-pins`](../models/pinterest/user-created-pins.md) | List original Pins attributed to a specific Pinterest profile using an account username. Returns media links, engagement counts, product… | $0.003583 per run in this example (actual price may vary) |
| [`pinterest/user-following-boards`](../models/pinterest/user-following-boards.md) | List the Pinterest boards that a specific user follows using their username. Returns board metadata, follower counts, pin totals, and… | $0.045 per run in this example (actual price may vary) |
| [`pinterest/user-pin-search`](../models/pinterest/user-pin-search.md) | Search for pins saved by a specific Pinterest user matching a keyword query. | $0.045 per run in this example (actual price may vary) |
| [`pinterest/user-posts`](../models/pinterest/user-posts.md) | Retrieve pins posted by a specified Pinterest profile using their username handle. Returns media links, engagement metrics, board details,… | $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) |
| [`pinterest/user-saved-pins`](../models/pinterest/user-saved-pins.md) | Retrieve pins saved by a specific Pinterest user profile. Provide a username to fetch pin details, board associations, media links, and… | $0.001 per run in this example (actual price may vary) |
| [`pinterest/user-search`](../models/pinterest/user-search.md) | Search Pinterest profiles by keyword to retrieve account metrics, verification badges, and profile details. | $0.036 per run in this example (actual price may vary) |
| [`pinterest/user-story-pins`](../models/pinterest/user-story-pins.md) | Lists Idea Pins published by a specific Pinterest user handle with engagement counts, media URLs, and linked boards. | $0.045 per run in this example (actual price may vary) |

## Quick start

[Preview `pinterest/ad-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=pinterest%2Fad-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/ad-detail", "ad_id": "4598808636507155712"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
