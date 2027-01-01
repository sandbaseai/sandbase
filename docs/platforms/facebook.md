# Facebook API: 34 endpoints with pricing and code examples

Call 34 Facebook endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Facebook in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Facebook%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`facebook/ad-details`](../models/facebook/ad-details.md) | Look up a single Meta Ad Library ad by ID or URL and get the advertiser, creative text, call-to-action, platforms, and run dates as clean… | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=facebook%2Fad-details#inspect) |
| [`facebook/ad-details-full`](../models/facebook/ad-details-full.md) | Pull one Meta Ad Library ad with its creative: every carousel variant, image and video URL, headline, body, and call to action. | [variable (reference: $0.00462)](https://sandbaseai.github.io/cli/?model=facebook%2Fad-details-full#inspect) |
| [`facebook/ad-transcript`](../models/facebook/ad-transcript.md) | Get the spoken-word transcript of a Meta Ad Library video ad by ad ID or URL. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=facebook%2Fad-transcript#inspect) |
| [`facebook/ads-search`](../models/facebook/ads-search.md) | Search the Meta Ad Library by keyword and get matching ads (advertiser, creative text, CTA, platforms, and run dates) with cursor… | [variable (reference: $0.0011)](https://sandbaseai.github.io/cli/?model=facebook%2Fads-search#inspect) |
| [`facebook/company-ads`](../models/facebook/company-ads.md) | List the Meta Ad Library ads a company is running by page ID or company name (creative text, format, platforms, and run dates) with cursor… | [variable (reference: $0.0011)](https://sandbaseai.github.io/cli/?model=facebook%2Fcompany-ads#inspect) |
| [`facebook/event-details`](../models/facebook/event-details.md) | Fetch full details for a single Facebook event by ID or URL (name, schedule, venue, hosts, and attendance) as normalized JSON. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=facebook%2Fevent-details#inspect) |
| [`facebook/events`](../models/facebook/events.md) | List public Facebook events for a city or place by its events-page URL (event name, date, venue, and attendance) as normalized JSON. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=facebook%2Fevents#inspect) |
| [`facebook/events-search`](../models/facebook/events-search.md) | Search public Facebook events by keyword and get structured event records (name, schedule, venue, pricing, and attendance) as normalized… | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=facebook%2Fevents-search#inspect) |
| [`facebook/followers`](../models/facebook/followers.md) | List the public followers (or accounts followed) of any Facebook page or profile URL as normalized JSON records. | [variable (reference: $0.12)](https://sandbaseai.github.io/cli/?model=facebook%2Ffollowers#inspect) |
| [`facebook/group-detail`](../models/facebook/group-detail.md) | Get public profile details, membership counts, and settings for a Facebook group using its unique group identifier. | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=facebook%2Fgroup-detail#inspect) |
| [`facebook/group-posts`](../models/facebook/group-posts.md) | Fetch recent posts from any public Facebook group by URL: text, author, reactions, and comment counts. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=facebook%2Fgroup-posts#inspect) |
| [`facebook/group-search`](../models/facebook/group-search.md) | Search Facebook groups by keyword. Returns matching group IDs, UI layout trees, and pagination cursors. | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=facebook%2Fgroup-search#inspect) |
| [`facebook/marketplace`](../models/facebook/marketplace.md) | Search Facebook Marketplace listings by keyword near a location, filter by price, condition, delivery, recency, and availability, and get… | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=facebook%2Fmarketplace#inspect) |
| [`facebook/marketplace-item`](../models/facebook/marketplace-item.md) | Fetch full details for a single Facebook Marketplace listing by ID or URL (title, price, location, photos, and attributes) as normalized… | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=facebook%2Fmarketplace-item#inspect) |
| [`facebook/marketplace-location-search`](../models/facebook/marketplace-location-search.md) | Resolve a place name to Facebook Marketplace locations with coordinates and metadata as normalized JSON. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=facebook%2Fmarketplace-location-search#inspect) |
| [`facebook/page-contact`](../models/facebook/page-contact.md) | Look up a Facebook Page's public contact details (email, phone, website, and address) by page URL or ID. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=facebook%2Fpage-contact#inspect) |
| [`facebook/page-lookup`](../models/facebook/page-lookup.md) | Look up Facebook Pages and profiles by name with Facebook's own quick search. A name lookup that returns basic identity fields only: name,… | [variable (reference: $0.00975)](https://sandbaseai.github.io/cli/?model=facebook%2Fpage-lookup#inspect) |
| [`facebook/page-reviews`](../models/facebook/page-reviews.md) | List public reviews and recommendations for a Facebook page using its URL. | [variable (reference: $0.06108)](https://sandbaseai.github.io/cli/?model=facebook%2Fpage-reviews#inspect) |
| [`facebook/photos`](../models/facebook/photos.md) | Fetch recent photos posted by any public Facebook page or profile (image URLs, captions, and dimensions) as normalized JSON. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=facebook%2Fphotos#inspect) |
| [`facebook/post`](../models/facebook/post.md) | Fetch a single Facebook post by URL with its text and engagement counts (likes, comments, shares, views). | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=facebook%2Fpost#inspect) |
| [`facebook/post-comments`](../models/facebook/post-comments.md) | Get comments for a Facebook post ID with cursor pagination. Use it to review discussion associated with a known public post or continue… | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=facebook%2Fpost-comments#inspect) |
| [`facebook/post-transcript`](../models/facebook/post-transcript.md) | Get the spoken-word transcript of any public Facebook video post by URL as normalized JSON. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=facebook%2Fpost-transcript#inspect) |
| [`facebook/posts-batch`](../models/facebook/posts-batch.md) | Retrieve content, author details, and engagement metrics for multiple Facebook posts using an array of post links. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=facebook%2Fposts-batch#inspect) |
| [`facebook/profile`](../models/facebook/profile.md) | Fetch a Facebook page's public profile (likes, followers, category, about) by URL or handle. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=facebook%2Fprofile#inspect) |
| [`facebook/profile-events`](../models/facebook/profile-events.md) | List upcoming and past events hosted by any public Facebook page by URL (name, schedule, venue, and host) as normalized JSON. | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=facebook%2Fprofile-events#inspect) |
| [`facebook/profile-id`](../models/facebook/profile-id.md) | Resolve the numeric Facebook profile ID behind a profile path such as "zuck", for use with endpoints that need a profile ID. | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=facebook%2Fprofile-id#inspect) |
| [`facebook/profile-posts`](../models/facebook/profile-posts.md) | Get public posts for a Facebook profile ID with cursor pagination. Use it to browse a known profile's public posting history or continue… | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=facebook%2Fprofile-posts#inspect) |
| [`facebook/profile-reels`](../models/facebook/profile-reels.md) | List a Facebook page's reels by URL with cursor pagination (caption, view count, permalink, thumbnail). | [variable (reference: $0.0012)](https://sandbaseai.github.io/cli/?model=facebook%2Fprofile-reels#inspect) |
| [`facebook/profile-videos`](../models/facebook/profile-videos.md) | List uploaded videos from a Facebook profile using a profile ID and cursor pagination. | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=facebook%2Fprofile-videos#inspect) |
| [`facebook/reel-detail`](../models/facebook/reel-detail.md) | Get video information and engagement metrics for a public Facebook Reel using its unique Reel ID. | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=facebook%2Freel-detail#inspect) |
| [`facebook/search-companies`](../models/facebook/search-companies.md) | Search the Meta Ad Library for advertisers by keyword and get matching pages: page ID, category, verification, follower counts, and linked… | [variable (reference: $0.0011)](https://sandbaseai.github.io/cli/?model=facebook%2Fsearch-companies#inspect) |
| [`facebook/search-pages`](../models/facebook/search-pages.md) | Search Facebook Pages by keyword, optionally narrowed to a location, and get structured page profiles (name, category, followers, contact… | [variable (reference: $0.123)](https://sandbaseai.github.io/cli/?model=facebook%2Fsearch-pages#inspect) |
| [`facebook/search-post`](../models/facebook/search-post.md) | Search public Facebook posts by keyword with optional inclusive date-range filters and cursor pagination. Use it to find topic-related… | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=facebook%2Fsearch-post#inspect) |
| [`facebook/search-posts`](../models/facebook/search-posts.md) | Search public Facebook posts by keyword, optionally filtered by location, and get structured post records (text, author, engagement). | [variable (reference: $0.03)](https://sandbaseai.github.io/cli/?model=facebook%2Fsearch-posts#inspect) |

## Quick start

[Preview `facebook/ad-details` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=facebook%2Fad-details) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "facebook/ad-details", "id": "962050096457659"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
