# SandBase api · `weibo/app/search-all` to `xiaohongshu/pgy-v2/data-v3-notes-rate`

[All api ranges](../INDEX.md#api) · [Previous page](api-18.md) · [Next page](api-20.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`weibo/app/search-all`](../models/weibo/app/search-all.md) | 0.001 / call | sync | Returns comprehensive search results from Weibo for a specified keyword. Supports pagination and filtering by search… |
| [`weibo/app/status-comments`](../models/weibo/app/status-comments.md) | 0.001 / call | sync | Returns the first-level comments for a designated post or video on Weibo. Supports sorting options and cursor-based… |
| [`weibo/app/status-detail`](../models/weibo/app/status-detail.md) | 0.001 / call (free quota) | sync | Returns detailed post information from the Weibo app based on a specified post identifier. Use this endpoint to… |
| [`weibo/app/status-likes`](../models/weibo/app/status-likes.md) | 0.001 / call (free quota) | sync | Returns the list of likes for a specified Weibo post or video. Supports filtering reactions using an attitude type… |
| [`weibo/app/status-reposts`](../models/weibo/app/status-reposts.md) | 0.001 / call | sync | Returns a list of reposts for a specified Weibo post or video. Output includes repost details and engagement metrics… |
| [`weibo/app/user-album`](../models/weibo/app/user-album.md) | 0.001 / call | sync | Returns the photo and media album content of a specified Weibo user. Supports cursor-based pagination using the… |
| [`weibo/app/user-articles`](../models/weibo/app/user-articles.md) | 0.001 / call | sync | Returns a list of articles released by a specified Weibo user. Supports pagination via a cursor parameter. |
| [`weibo/app/user-following`](../models/weibo/app/user-following.md) | 0.001 / call | sync | Get user following on Weibo. Returns the platform data as structured JSON. |
| [`weibo/app/user-info`](../models/weibo/app/user-info.md) | 0.001 / call | sync | Returns basic profile information for a Weibo user, including nickname, avatar, biography, follower counts, and… |
| [`weibo/app/user-info-detail`](../models/weibo/app/user-info-detail.md) | 0.001 / call | sync | Returns comprehensive profile information for a Weibo user, including verification status, account level, and tags… |
| [`weibo/app/user-profile-feed`](../models/weibo/app/user-profile-feed.md) | 0.001 / call | sync | Retrieves the profile feed cards for a specified user on Weibo. Query by target user identifier with support for… |
| [`weibo/app/user-super-topics`](../models/weibo/app/user-super-topics.md) | 0.001 / call | sync | Returns the list of super topics that a specified Weibo user has joined or participated in, with optional pagination… |
| [`weibo/app/user-timeline`](../models/weibo/app/user-timeline.md) | 0.001 / call (free quota) | sync | Get the posts on a Weibo user's timeline: text, publish time, region, images and repost, comment and like counts, with… |
| [`weibo/app/user-videos`](../models/weibo/app/user-videos.md) | 0.001 / call | sync | Returns the video feed for a specified Weibo user in a waterfall layout. Accepts a user identifier and an optional… |
| [`weibo/app/video-detail`](../models/weibo/app/video-detail.md) | 0.001 / call (free quota) | sync | Retrieves detailed information for a single Weibo video, including playback URLs and metadata, based on a specified… |
| [`weibo/app/video-featured-feed`](../models/weibo/app/video-featured-feed.md) | 0.001 / call | sync | Returns featured video feed cards from the Weibo video section. Supports pagination using page numbers to browse… |
| [`weibo/fans`](../models/weibo/fans.md) | 0.014286 / call | sync | Get a page of fan accounts that follow a Weibo user identified by UID. Use it to browse the account's follower… |
| [`weibo/followers`](../models/weibo/followers.md) | 0.014286 / call | sync | Get a page of accounts followed by a Weibo user identified by UID. Use it to examine the account's outgoing follow… |
| [`weibo/hot-search`](../models/weibo/hot-search.md) | 0.014286 / call | sync | Get the current Weibo hot-search ranking. Use it to identify trending topics for newsroom monitoring, content… |
| [`weibo/post-comments`](../models/weibo/post-comments.md) | 0.014286 / call | sync | Get comments for a Weibo post identified by MID, with optional maxId cursor pagination and time or hot sorting. |
| [`weibo/search-all`](../models/weibo/search-all.md) | 0.014286 / call | sync | Search Weibo posts by keyword within a required day-and-hour time range, with page-based pagination, hot or time… |
| [`weibo/tv-component`](../models/weibo/tv-component.md) | 0.014286 / call | sync | Get Weibo TV video details for a colon-delimited object ID (OID). Use it to look up a known TV video for content… |
| [`weibo/user-detail`](../models/weibo/user-detail.md) | 0.014286 / call | sync | Get a Weibo user profile identified by UID. Use it to look up a known account for creator research, profile review, or… |
| [`weibo/user-post`](../models/weibo/user-post.md) | 0.014286 / call | sync | Get posts published by a Weibo user identified by UID, using page numbers and a required sinceId cursor after the… |
| [`weibo/user-video-list`](../models/weibo/user-video-list.md) | 0.014286 / call | sync | Get a Weibo user's video waterfall feed by UID, with an optional cursor from a prior response. Use it to browse videos… |
| [`weibo/web-v2/advanced-search`](../models/weibo/web-v2/advanced-search.md) | 0.001 / call (free quota) | sync | Search Weibo posts by keyword with filters for time range, post type (hot, original, verified, media) and content type… |
| [`weibo/web-v2/ai-related-search`](../models/weibo/web-v2/ai-related-search.md) | 0.001 / call | sync | Returns AI-generated content extensions for a keyword, including related questions, recommended bloggers, and… |
| [`weibo/web-v2/ai-search`](../models/weibo/web-v2/ai-search.md) | 0.001 / call | sync | Returns multimodal search results and relevance scores from Weibo intelligent search for a specified keyword or topic… |
| [`weibo/web-v2/all-groups`](../models/weibo/web-v2/all-groups.md) | 0.001 / call | sync | Retrieves complete group information on the Weibo platform. Returns details for both default system groups and… |
| [`weibo/web-v2/check-allow-comment-with-pic`](../models/weibo/web-v2/check-allow-comment-with-pic.md) | 0.001 / call | sync | Checks whether a specific Weibo post permits image attachments in user comments. Returns the image comment eligibility… |
| [`weibo/web-v2/city-list`](../models/weibo/web-v2/city-list.md) | 0.001 / call | sync | Returns a directory of provinces and cities on Weibo. Supports toggling a normalized data structure via the normalized… |
| [`weibo/web-v2/entertainment-ranking`](../models/weibo/web-v2/entertainment-ranking.md) | 0.001 / call | sync | Returns Weibo entertainment ranking data across entertainment, film, television, and variety shows. Provides current… |
| [`weibo/web-v2/hot-ranking-timeline`](../models/weibo/web-v2/hot-ranking-timeline.md) | 0.001 / call | sync | Returns popular posts from Weibo hot rankings based on a specified ranking type. Supports pagination using cursor and… |
| [`weibo/web-v2/hot-search`](../models/weibo/web-v2/hot-search.md) | 0.001 / call (free quota) | sync | Get the Weibo real-time hot search ranking: trending keywords with rank, heat value and labels such as new or hot. |
| [`weibo/web-v2/hot-search-index`](../models/weibo/web-v2/hot-search-index.md) | 0.001 / call | sync | Returns the top 10 hot search ranking items currently trending on Weibo. It delivers active search topics without… |
| [`weibo/web-v2/hot-search-summary`](../models/weibo/web-v2/hot-search-summary.md) | 0.0015 / call (free quota) | sync | Get the complete real-time Weibo hot search ranking (top 50): keyword, rank, heat tag and search link for each… |
| [`weibo/web-v2/life-ranking`](../models/weibo/web-v2/life-ranking.md) | 0.001 / call | sync | Returns Weibo life ranking data across categories such as food, travel, health, and fashion. Retrieves trending… |
| [`weibo/web-v2/pic-search`](../models/weibo/web-v2/pic-search.md) | 0.001 / call | sync | Returns picture content and associated post details matching a search query on Weibo. Results include image URLs, post… |
| [`weibo/web-v2/post-comments`](../models/weibo/web-v2/post-comments.md) | 0.001 / call (free quota) | sync | Get the first-level comments on a Weibo post: comment text, author, time, likes and reply counts, with cursor… |
| [`weibo/web-v2/post-detail`](../models/weibo/web-v2/post-detail.md) | 0.001 / call (free quota) | sync | Get the full data of a single Weibo post by its ID: text (including long posts), author, publish time, location and… |
| [`weibo/web-v2/post-sub-comments`](../models/weibo/web-v2/post-sub-comments.md) | 0.001 / call (free quota) | sync | Returns the list of sub-comments or replies for a specific Weibo comment. Supports pagination cursors and adjustable… |
| [`weibo/web-v2/realtime-search`](../models/weibo/web-v2/realtime-search.md) | 0.001 / call (free quota) | sync | Search the latest Weibo posts for a keyword, sorted by time: post text, author, publish time and interaction counts. |
| [`weibo/web-v2/search-user-posts`](../models/weibo/web-v2/search-user-posts.md) | 0.001 / call (free quota) | sync | Returns posts from a specified Weibo user matching optional search keywords. Supports filtering by post types such as… |
| [`weibo/web-v2/similar-search`](../models/weibo/web-v2/similar-search.md) | 0.001 / call | sync | Returns related search keyword recommendations and hot query suggestions based on a target query. Supports topic tag… |
| [`weibo/web-v2/social-ranking`](../models/weibo/web-v2/social-ranking.md) | 0.001 / call | sync | Returns Weibo social ranking data covering current affairs, social hotspots, and livelihood topics. Call this endpoint… |
| [`weibo/web-v2/topic-search`](../models/weibo/web-v2/topic-search.md) | 0.001 / call | sync | Searches Weibo topics matching a keyword and returns topic names, URLs, discussion counts, and read metrics across… |
| [`weibo/web-v2/user-basic-info`](../models/weibo/web-v2/user-basic-info.md) | 0.001 / call | sync | Returns lightweight basic profile information for a specified Weibo user. Provide the target account identifier to… |
| [`weibo/web-v2/user-fans`](../models/weibo/web-v2/user-fans.md) | 0.001 / call | sync | Returns a paginated list of accounts following a specified Weibo user profile by ID, including follower metrics and… |
| [`weibo/web-v2/user-following`](../models/weibo/web-v2/user-following.md) | 0.001 / call | sync | Returns the list of accounts that a specified Weibo user follows. Accepts a user identifier and supports page-based… |
| [`weibo/web-v2/user-info`](../models/weibo/web-v2/user-info.md) | 0.001 / call (free quota) | sync | Returns detailed Weibo user profile information including nickname, avatar, bio, following count, and followers count… |
| [`weibo/web-v2/user-original-posts`](../models/weibo/web-v2/user-original-posts.md) | 0.001 / call | sync | Returns original posts shared by a specified user, excluding reposts. Results support pagination by page number or… |
| [`weibo/web-v2/user-posts`](../models/weibo/web-v2/user-posts.md) | 0.001 / call (free quota) | sync | Get the posts published by a Weibo user: text, publish time, images, videos and repost, comment and like counts, with… |
| [`weibo/web-v2/user-recommend-timeline`](../models/weibo/web-v2/user-recommend-timeline.md) | 0.001 / call | sync | Returns recommended timeline posts from the Weibo homepage feed. Supports filtering by group ID or container ID,… |
| [`weibo/web-v2/user-search`](../models/weibo/web-v2/user-search.md) | 0.001 / call | sync | Search Weibo users using keywords or profile attributes such as company, school, tags, gender, age range, and… |
| [`weibo/web-v2/user-video-collection-detail`](../models/weibo/web-v2/user-video-collection-detail.md) | 0.001 / call | sync | Retrieves detailed information and video listings for a specified Weibo video collection. Supports sorting by default,… |
| [`weibo/web-v2/user-video-collection-list`](../models/weibo/web-v2/user-video-collection-list.md) | 0.001 / call | sync | Returns the video collection list belonging to a specified Weibo user. Provide the target account identifier using the… |
| [`weibo/web-v2/user-video-list`](../models/weibo/web-v2/user-video-list.md) | 0.001 / call | sync | Retrieves a waterfall list of videos posted by a specified user. Supports pagination via cursor parameters to browse… |
| [`weibo/web-v2/video-search`](../models/weibo/web-v2/video-search.md) | 0.001 / call | sync | Searches Weibo video posts by keyword with sorting options for popular or all results, returning matching posts, user… |
| [`wellfound/company-jobs`](../models/wellfound/company-jobs.md) | 0.02 / call | async | List all open job positions at a specific company. Returns job listings with title, compensation, location, and job… |
| [`wellfound/company-profile`](../models/wellfound/company-profile.md) | 0.02 / call | async | Retrieve a company profile by slug, including description, size, badges, and basic info. Returns stale_input if the… |
| [`wellfound/job-autocomplete-roles`](../models/wellfound/job-autocomplete-roles.md) | 0.01 / call | async | Get a list of common job role slugs available on Wellfound. These slugs can be used to construct Wellfound role search… |
| [`wellfound/trending-jobs`](../models/wellfound/trending-jobs.md) | 0.01 / call | async | Fetch featured/trending jobs from the Wellfound homepage, organized by category (trending, engineering, product,… |
| [`wellfound/trending-startups`](../models/wellfound/trending-startups.md) | 0.02 / call | async | Fetch trending startups currently hiring from the Wellfound homepage. Returns a curated list of startups that… |
| [`whole-foods/product`](../models/whole-foods/product.md) | 0.00015 / call | async | Get a Whole Foods Market product by URL with name, brand, price, size, ingredients, nutrition and dietary labels. |
| [`whole-foods/search`](../models/whole-foods/search.md) | 0.00015 / call | async | Search Whole Foods Market grocery products by keyword with name, brand, price, size and product URL, optionally for a… |
| [`wikipedia/reference-languages`](../models/wikipedia/reference-languages.md) | ~0.001 | sync | List the language codes Wikimedia projects use, with names and writing direction, to choose the language option or… |
| [`wikipedia/reference-projects`](../models/wikipedia/reference-projects.md) | ~0.001 | sync | List the Wikimedia projects available for lookup, to find the project identifier for a language and project type, such… |
| [`wikipedia/wikidata-item`](../models/wikipedia/wikidata-item.md) | ~0.002 | sync | Read a Wikidata item by QID: labels, descriptions and aliases in every language, all statements (property values with… |
| [`wikipedia/wikidata-labels`](../models/wikipedia/wikidata-labels.md) | ~0.002 | sync | Get the name of a Wikidata item or property in every language, keyed by language code. |
| [`wikipedia/wikidata-property`](../models/wikipedia/wikidata-property.md) | ~0.002 | sync | Read a Wikidata property by PID: its labels, descriptions, datatype and statements. |
| [`wipo/get-coverage`](../models/wipo/get-coverage.md) | ~0.01 | sync | To list the office codes accepted by search_trademarks and see how fresh each collection is. |
| [`wipo/get-database-stats`](../models/wipo/get-database-stats.md) | ~0.01 | sync | For the size of the database and the distribution of records by office or country. |
| [`wipo/get-trademark`](../models/wipo/get-trademark.md) | ~0.01 | sync | After search_trademarks, with a result's st13. |
| [`wipo/search-trademarks`](../models/wipo/search-trademarks.md) | ~0.01 | sync | Start here to find trademark records and their st13 identifiers; pass an st13 to get_trademark for the full record. |
| [`wipo/suggest-terms`](../models/wipo/suggest-terms.md) | ~0.01 | sync | To expand a goods/services keyword before search_trademarks. |
| [`workable/board-job`](../models/workable/board-job.md) | ~0.01 | sync | Full text of a posting found with search. |
| [`workable/company-jobs`](../models/workable/company-jobs.md) | ~0.01 | sync | List every board posting of an employer found through search (pass its company.id) or from a pasted… |
| [`workable/employer`](../models/workable/employer.md) | ~0.01 | sync | Resolve a careers URL or slug to the employer and learn which country/city, worktype and workplace values… |
| [`workable/employer-job`](../models/workable/employer-job.md) | ~0.01 | sync | Full text, application link and application questions for a job listed by employer_jobs. |
| [`workable/employer-jobs`](../models/workable/employer-jobs.md) | ~0.01 | sync | List an employer's open roles when you know its Workable account slug or careers URL. |
| [`workable/search`](../models/workable/search.md) | ~0.002 | sync | Discovery across employers. |
| [`workday-jobs/get-job`](../models/workday-jobs/get-job.md) | ~0.01 | sync | With a pasted Workday posting URL, or career_site plus an external_path from search_jobs. |
| [`world-bank/concept-values`](../models/world-bank/concept-values.md) | ~0.01 | sync | Enumerate what a source can be queried by, e.g. |
| [`world-bank/countries`](../models/world-bank/countries.md) | ~0.01 | sync | Resolve country codes for `data`, or enumerate the members of a region or income group. |
| [`world-bank/country`](../models/world-bank/country.md) | ~0.01 | sync | Confirm a code and read its region, income level and lending type before querying data. |
| [`world-bank/data`](../models/world-bank/data.md) | ~0.01 | sync | Fetch the actual numbers once you know the indicator id(s) and country code(s). |
| [`world-bank/indicator`](../models/world-bank/indicator.md) | ~0.01 | sync | You have an indicator id and need its definition or its source before calling `data`. |
| [`world-bank/indicators`](../models/world-bank/indicators.md) | ~0.01 | sync | Discover indicator ids for `indicator` and `data`; browse a topic (see `reference` kind topic) or a database. |
| [`world-bank/metadata`](../models/world-bank/metadata.md) | ~0.01 | sync | Read the definition, license or methodology notes behind a series, or an economy's statistical profile. |
| [`world-bank/reference`](../models/world-bank/reference.md) | ~0.01 | sync | Find valid `topic_id`, `region`, `income_level` or `lending_type` codes. |
| [`world-bank/source-concepts`](../models/world-bank/source-concepts.md) | ~0.01 | sync | Before `concept_values` or `source_data` on an unfamiliar source. |
| [`world-bank/source-data`](../models/world-bank/source-data.md) | ~0.01 | sync | Use for IDS (source 6) series, or when you want the dimension-keyed form of a series from any source. |
| [`world-bank/sources`](../models/world-bank/sources.md) | ~0.01 | sync | Start here to find the source id of a database (2 WDI, 6 IDS, 15 GEM) or to read its vintage. |
| [`x-rates/24h-percent-changes`](../models/x-rates/24h-percent-changes.md) | 0.03 / call | sync | Extracts the 'Percent Change in the Last 24 Hours' widget data for major currency pairs from the homepage. Returns ~8… |
| [`x-rates/convert-currency`](../models/x-rates/convert-currency.md) | 0.03 / call | sync | Performs a currency conversion from one currency to another for a given amount. Returns the converted value and a text… |
| [`x-rates/current-rates-table`](../models/x-rates/current-rates-table.md) | 0.03 / call | sync | Fetches the current exchange rates table for a given base currency against all other supported currencies. Returns… |
| [`x-rates/graph-data`](../models/x-rates/graph-data.md) | 0.03 / call | sync | Returns exchange rate trend data points for a currency pair for the current year, suitable for generating graphs. Each… |
| [`x-rates/historical-rates-table`](../models/x-rates/historical-rates-table.md) | 0.03 / call | sync | Fetches historical exchange rates for a base currency against all supported currencies on a specific date. The date… |
| [`x-rates/monthly-average`](../models/x-rates/monthly-average.md) | 0.03 / call | sync | Retrieves monthly average exchange rates for a specific currency pair for a given year. Returns up to 12 monthly data… |
| [`x-rates/supported-currencies`](../models/x-rates/supported-currencies.md) | 0.03 / call | sync | Retrieves the full list of supported currencies and their codes from x-rates.com. Returns approximately 54 currencies… |
| [`xe/all-rates`](../models/xe/all-rates.md) | 0.06 / call | sync | Get all mid-market exchange rates relative to USD. Returns a timestamp and a rates object mapping every supported… |
| [`xe/convert`](../models/xe/convert.md) | ~0.01 | sync | A single pair's current rate or a converted amount. |
| [`xe/convert-currency`](../models/xe/convert-currency.md) | 0.03 / call | sync | Convert a specific amount from source to target currency. Returns the same structure as get_live_exchange_rate with… |
| [`xe/currency-details`](../models/xe/currency-details.md) | 0.03 / call | sync | Get the ISO 2-letter country code associated with a specific currency. Useful for mapping currencies to their issuing… |
| [`xe/currency-profile`](../models/xe/currency-profile.md) | ~0.01 | sync | Reference facts about a currency. |
| [`xe/currency-symbols`](../models/xe/currency-symbols.md) | 0.03 / call | sync | Get metadata and classification for all supported currencies. Each currency includes flags for obsolete status, crypto… |
| [`xe/historical-chart-data`](../models/xe/historical-chart-data.md) | 0.03 / call | sync | Retrieve historical exchange rate data points for a currency pair. Returns multiple time-series batches at different… |
| [`xe/historical-table`](../models/xe/historical-table.md) | ~0.01 | sync | What a rate was on a given day, or a whole day's table. |
| [`xe/list-currencies`](../models/xe/list-currencies.md) | ~0.01 | sync | Discover valid codes and slugs before calling the other functions. |
| [`xe/live-exchange-rate`](../models/xe/live-exchange-rate.md) | 0.03 / call | sync | Get the live mid-market exchange rate for a specific currency pair. Computes the cross-rate from USD-based rates. When… |
| [`xe/live-rates`](../models/xe/live-rates.md) | ~0.01 | sync | Many rates against one base in one call. |
| [`xe/popular-currency-pairings`](../models/xe/popular-currency-pairings.md) | 0.03 / call | sync | Get popular currency pairings for a base currency with real-time rates and trend data including rate change,… |
| [`xe/rate-history`](../models/xe/rate-history.md) | ~0.01 | sync | Charting or trend analysis of one pair. |
| [`xianyu/item/detail`](../models/xianyu/item/detail.md) | 0.028571 / call | sync | Get a Xianyu (Goofish) second-hand listing by item ID: title, price, description, images, seller and location. |
| [`xianyu/search/items`](../models/xianyu/search/items.md) | 0.028571 / call | sync | Search Xianyu (Goofish) second-hand listings by keyword, sorted by activity, recency, seller credit or price. |
| [`xiaohongshu/app-v2/creator-hot-inspiration-feed`](../models/xiaohongshu/app-v2/creator-hot-inspiration-feed.md) | 0.01 / call | sync | Retrieves creator center hot inspiration feed items with topic titles, popularity scores, and deeplinks. Supports… |
| [`xiaohongshu/app-v2/creator-inspiration-feed`](../models/xiaohongshu/app-v2/creator-inspiration-feed.md) | 0.01 / call | sync | Returns recommended inspiration feed items and trending topics from Xiaohongshu (RED). Supports cursor-based… |
| [`xiaohongshu/app-v2/image-note-detail`](../models/xiaohongshu/app-v2/image-note-detail.md) | 0.01 / call | sync | Returns detailed information for a Xiaohongshu image note. Queries accept a specific note identifier or a post sharing… |
| [`xiaohongshu/app-v2/note-comments`](../models/xiaohongshu/app-v2/note-comments.md) | 0.01 / call | sync | Get the comments on a Xiaohongshu note: comment text, time, likes, reply counts and location, with sorting and cursor… |
| [`xiaohongshu/app-v2/product-detail`](../models/xiaohongshu/app-v2/product-detail.md) | 0.01 / call | sync | Returns detailed product information for a specified SKU on Xiaohongshu (RED). Supply a product SKU identifier along… |
| [`xiaohongshu/app-v2/product-recommendations`](../models/xiaohongshu/app-v2/product-recommendations.md) | 0.01 / call | sync | Returns a list of recommended products based on a specified product SKU ID. Supports region-based filtering and cursor… |
| [`xiaohongshu/app-v2/product-review-overview`](../models/xiaohongshu/app-v2/product-review-overview.md) | 0.01 / call | sync | Returns product review statistics and feedback details for a specific item on Xiaohongshu (RED), filtered by SKU… |
| [`xiaohongshu/app-v2/product-reviews`](../models/xiaohongshu/app-v2/product-reviews.md) | 0.01 / call | sync | Returns customer reviews for a specified Xiaohongshu e-commerce SKU. Supports pagination, sorting strategy selection,… |
| [`xiaohongshu/app-v2/search-groups`](../models/xiaohongshu/app-v2/search-groups.md) | 0.01 / call | sync | Searches Xiaohongshu community groups by keyword with support for pagination, recommendation flags, and search filters. |
| [`xiaohongshu/app-v2/search-images`](../models/xiaohongshu/app-v2/search-images.md) | 0.01 / call | sync | Returns image notes and matching post metadata for a specified search keyword. Results include image URLs, engagement… |
| [`xiaohongshu/app-v2/search-notes`](../models/xiaohongshu/app-v2/search-notes.md) | 0.01 / call | sync | Search Xiaohongshu (RED / Little Red Book) notes by keyword and get titles, authors, cover images and like, collect,… |
| [`xiaohongshu/app-v2/search-products`](../models/xiaohongshu/app-v2/search-products.md) | 0.01 / call | sync | Returns Xiaohongshu product search results based on a target keyword. Includes product card details, goods… |
| [`xiaohongshu/app-v2/search-users`](../models/xiaohongshu/app-v2/search-users.md) | 0.01 / call | sync | Returns Xiaohongshu user profiles matching a specified query term. Includes user identifiers, verification details,… |
| [`xiaohongshu/app-v2/topic-feed`](../models/xiaohongshu/app-v2/topic-feed.md) | 0.01 / call | sync | Returns a list of notes listed under a specified topic page on Xiaohongshu (RED). Supports sorting options and cursor… |
| [`xiaohongshu/app-v2/topic-info`](../models/xiaohongshu/app-v2/topic-info.md) | 0.01 / call | sync | Returns topic page details such as topic name, view count, discussion count, and share info by topic page ID. Supports… |
| [`xiaohongshu/app-v2/user-faved-notes`](../models/xiaohongshu/app-v2/user-faved-notes.md) | 0.01 / call | sync | Returns a paginated list of notes favorited by a specified Xiaohongshu (RED) user. Supports querying by user ID or… |
| [`xiaohongshu/app-v2/user-info`](../models/xiaohongshu/app-v2/user-info.md) | 0.01 / call | sync | Returns detailed profile data for a Xiaohongshu user. Look up accounts by providing either a specific user identifier… |
| [`xiaohongshu/app-v2/user-posted-notes`](../models/xiaohongshu/app-v2/user-posted-notes.md) | 0.01 / call | sync | Retrieves a list of notes posted by a specific Xiaohongshu user with cursor pagination. Query by providing a user… |
| [`xiaohongshu/app-v2/video-note-detail`](../models/xiaohongshu/app-v2/video-note-detail.md) | 0.01 / call | sync | Returns detailed metadata for a video note on Xiaohongshu (RED) using an identifier or a share link. |
| [`xiaohongshu/creator-hot-inspiration-feed`](../models/xiaohongshu/creator-hot-inspiration-feed.md) | 0.021429 / call | sync | Get the Xiaohongshu (RedNote) creator center hot inspiration feed with cursor pagination. Use it to discover… |
| [`xiaohongshu/ec/product-detail`](../models/xiaohongshu/ec/product-detail.md) | 0.028571 / call | sync | Get a Xiaohongshu (RedNote) shop product by SKU ID, with title, price, images, specifications, seller and sales… |
| [`xiaohongshu/ec/search-products`](../models/xiaohongshu/ec/search-products.md) | 0.028571 / call | sync | Search products sold in Xiaohongshu (RedNote) shops by keyword, with price, sales and shop info. |
| [`xiaohongshu/hot-search`](../models/xiaohongshu/hot-search.md) | 0.021429 / call | sync | Search Xiaohongshu (RedNote) hot-content entries with optional keyword, content-category path, pagination, ranking… |
| [`xiaohongshu/note-comment`](../models/xiaohongshu/note-comment.md) | 0.021429 / call | sync | Get comments for a Xiaohongshu (RedNote) note with cursor pagination and normal, latest, or like-count sorting. Use it… |
| [`xiaohongshu/note-detail`](../models/xiaohongshu/note-detail.md) | 0.021429 / call | sync | Get Xiaohongshu (RedNote) details for a note identified by a note ID or supported explore URL. Use it to perform… |
| [`xiaohongshu/pgy-v2/blogger-user-id`](../models/xiaohongshu/pgy-v2/blogger-user-id.md) | 0.021429 / call | sync | Get a Xiaohongshu Pugongying creator profile and cooperation quote information for a known user ID. Use it to review a… |
| [`xiaohongshu/pgy-v2/blogger-v2`](../models/xiaohongshu/pgy-v2/blogger-v2.md) | 0.071429 / call | sync | Search Xiaohongshu Pugongying creators with campaign filters and sorting by followers, daily-note median reads or… |
| [`xiaohongshu/pgy-v2/content-square-search-note-v2`](../models/xiaohongshu/pgy-v2/content-square-search-note-v2.md) | 0.021429 / call | sync | Search Xiaohongshu Pugongying Content Square notes by keyword or browse all notes, with business-category, ranking,… |
| [`xiaohongshu/pgy-v2/data-core-data`](../models/xiaohongshu/pgy-v2/data-core-data.md) | 0.021429 / call | sync | Get Xiaohongshu Pugongying core data for a creator with business, note-type, date-range, and advertisement filters.… |
| [`xiaohongshu/pgy-v2/data-v2-cost-effective`](../models/xiaohongshu/pgy-v2/data-v2-cost-effective.md) | 0.021429 / call | sync | Get the Xiaohongshu Pugongying cost-effectiveness analysis for a known creator. Use it to assess cooperation… |
| [`xiaohongshu/pgy-v2/data-v2-kol-content-tags`](../models/xiaohongshu/pgy-v2/data-v2-kol-content-tags.md) | 0.021429 / call | sync | Content category tags of a Xiaohongshu (RedNote) Pugongying creator by user ID, showing which subjects the creator… |
| [`xiaohongshu/pgy-v2/data-v2-notes-detail`](../models/xiaohongshu/pgy-v2/data-v2-notes-detail.md) | 0.021429 / call | sync | Get a paginated Xiaohongshu Pugongying creator note list with advertisement, sort-order, note-type, and third-platform… |
| [`xiaohongshu/pgy-v2/data-v3-data-summary`](../models/xiaohongshu/pgy-v2/data-v3-data-summary.md) | 0.021429 / call | sync | Get the Xiaohongshu Pugongying data summary for a creator's daily or cooperation notes. Use it to compare aggregate… |
| [`xiaohongshu/pgy-v2/data-v3-fans-summary`](../models/xiaohongshu/pgy-v2/data-v3-fans-summary.md) | 0.021429 / call | sync | Get the Xiaohongshu Pugongying follower summary for a known creator. Use it to review the account's aggregate audience… |
| [`xiaohongshu/pgy-v2/data-v3-notes-rate`](../models/xiaohongshu/pgy-v2/data-v3-notes-rate.md) | 0.021429 / call | sync | Get Xiaohongshu Pugongying aggregate note performance metrics for a creator with business, note-type, date-range, and… |

[All api ranges](../INDEX.md#api) · [Previous page](api-18.md) · [Next page](api-20.md)
