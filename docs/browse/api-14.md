# SandBase api · `polymarket/fee-rate-by-token-id` to `scrapecreators/reddit-search-posts`

[All api ranges](../INDEX.md#api) · [Previous page](api-13.md) · [Next page](api-15.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`polymarket/fee-rate-by-token-id`](../models/polymarket/fee-rate-by-token-id.md) | 0.012 / call | sync | Retrieves the base fee rate for a specific token ID using the token ID as a path parameter. |
| [`polymarket/holders`](../models/polymarket/holders.md) | 0.00044 / call (free quota) | sync | Top holders of each outcome token in a market by condition ID, with balances and optional PnL. |
| [`polymarket/last-trade-price`](../models/polymarket/last-trade-price.md) | 0.012 / call | sync | Retrieves the last trade price and side for a specific token ID. Returns default values of 0.5 for price and empty… |
| [`polymarket/leaderboard`](../models/polymarket/leaderboard.md) | 0.012 / call | sync | Polymarket trader leaderboard by PnL or volume, for a time period and category. |
| [`polymarket/live-volume`](../models/polymarket/live-volume.md) | 0.00044 / call (free quota) | sync | Live taker volume for an event by event ID, in total and per market. |
| [`polymarket/market-positions`](../models/polymarket/market-positions.md) | 0.012 / call | sync | Positions held in one market by condition ID, with each holder wallet, size, value and PnL. |
| [`polymarket/markets`](../models/polymarket/markets.md) | 0.00044 / call (free quota) | sync | List markets from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/markets-by-id`](../models/polymarket/markets-by-id.md) | 0.00044 / call (free quota) | sync | Get market by id from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/markets-by-token`](../models/polymarket/markets-by-token.md) | 0.00044 / call | sync | Get market by token from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/markets-keyset`](../models/polymarket/markets-keyset.md) | 0.00044 / call (free quota) | sync | List markets (keyset pagination) from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/markets-slug`](../models/polymarket/markets-slug.md) | 0.00044 / call | sync | Get market by slug from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/markets-tags`](../models/polymarket/markets-tags.md) | 0.00044 / call (free quota) | sync | Get market tags by id from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/midpoint`](../models/polymarket/midpoint.md) | 0.012 / call | sync | Retrieves the midpoint price for a specific token ID. The midpoint is calculated as the average of the best bid and… |
| [`polymarket/oi`](../models/polymarket/oi.md) | 0.00044 / call (free quota) | sync | Open interest in USDC for one or more markets by condition ID. |
| [`polymarket/positions`](../models/polymarket/positions.md) | 0.012 / call | sync | A wallet's positions across their lifecycle (open, redeemable, mergeable, closed), with size, average price, current… |
| [`polymarket/price`](../models/polymarket/price.md) | 0.012 / call | sync | Retrieves the best market price for a specific token ID and side (bid or ask). Returns the best bid price for BUY side… |
| [`polymarket/prices-history`](../models/polymarket/prices-history.md) | 0.012 / call | sync | Get prices history from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/public-profile`](../models/polymarket/public-profile.md) | 0.00044 / call (free quota) | sync | Get public profile by wallet address from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/public-search`](../models/polymarket/public-search.md) | 0.012 / call | sync | Search markets, events, and profiles from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/rewards-markets`](../models/polymarket/rewards-markets.md) | 0.012 / call | sync | Get raw rewards for a specific market from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/rewards-markets-current`](../models/polymarket/rewards-markets-current.md) | 0.012 / call | sync | Returns the current active rewards configurations for markets. |
| [`polymarket/rewards-markets-multi`](../models/polymarket/rewards-markets-multi.md) | 0.012 / call | sync | Returns multiple markets with rewards and supports filtering and sorting. |
| [`polymarket/sampling-markets`](../models/polymarket/sampling-markets.md) | 0.012 / call | sync | Returns sampling markets with richer descriptive metadata, token summaries, and tags. |
| [`polymarket/sampling-simplified-markets`](../models/polymarket/sampling-simplified-markets.md) | 0.012 / call | sync | Returns sampling simplified markets with reward and token summaries. |
| [`polymarket/series`](../models/polymarket/series.md) | 0.00044 / call (free quota) | sync | List series from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/series-by-id`](../models/polymarket/series-by-id.md) | 0.00044 / call (free quota) | sync | Get series by id from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/simplified-markets`](../models/polymarket/simplified-markets.md) | 0.012 / call | sync | Returns simplified CLOB markets with token and reward summaries. |
| [`polymarket/sports`](../models/polymarket/sports.md) | 0.00044 / call (free quota) | sync | Get sports metadata information from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/sports-market-types`](../models/polymarket/sports-market-types.md) | 0.00044 / call (free quota) | sync | Get valid sports market types from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/spread`](../models/polymarket/spread.md) | 0.012 / call | sync | Retrieves the spread for a specific token ID. The spread is the difference between the best ask and best bid prices. |
| [`polymarket/supported-assets`](../models/polymarket/supported-assets.md) | 0.012 / call | sync | Get supported assets for deposits and withdrawals on the bridge. |
| [`polymarket/tags`](../models/polymarket/tags.md) | 0.00044 / call (free quota) | sync | List tags from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/tags-by-id`](../models/polymarket/tags-by-id.md) | 0.00044 / call | sync | Get tag by id from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/tags-related-tags`](../models/polymarket/tags-related-tags.md) | 0.00044 / call | sync | Get related tags (relationships) by tag id from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/tags-related-tags-tags`](../models/polymarket/tags-related-tags-tags.md) | 0.00044 / call | sync | Get tags related to a tag id from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/tags-slug`](../models/polymarket/tags-slug.md) | 0.00044 / call | sync | Get tag by slug from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/tags-slug-related-tags`](../models/polymarket/tags-slug-related-tags.md) | 0.00044 / call | sync | Get related tags (relationships) by tag slug from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/tags-slug-related-tags-tags`](../models/polymarket/tags-slug-related-tags-tags.md) | 0.00044 / call | sync | Get tags related to a tag slug from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/teams`](../models/polymarket/teams.md) | 0.00044 / call | sync | List teams from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/tick-size`](../models/polymarket/tick-size.md) | 0.012 / call | sync | Retrieves the minimum tick size (price increment) for a specific token ID. The tick size can be provided either as a… |
| [`polymarket/tick-size-by-token-id`](../models/polymarket/tick-size-by-token-id.md) | 0.012 / call | sync | Retrieves the minimum tick size (price increment) for a specific token ID using the token ID as a path parameter. |
| [`polymarket/time`](../models/polymarket/time.md) | 0.012 / call | sync | Returns the current Unix timestamp of the server. This can be used to synchronize client time with server time. |
| [`polymarket/traded`](../models/polymarket/traded.md) | 0.012 / call | sync | A wallet's profile stats: total trades, biggest win, profile views and join date. |
| [`polymarket/value`](../models/polymarket/value.md) | 0.012 / call | sync | Current USD value of a wallet's open positions, optionally limited to given markets. |
| [`pubmed/article`](../models/pubmed/article.md) | ~0.01 | sync | After `search` or `resolve_ids`, to read the abstract, MeSH indexing, affiliations, funding or references of one… |
| [`pubmed/full-text`](../models/pubmed/full-text.md) | ~0.01 | sync | Read the body of an open-access paper once you have its PMCID (from `search` with `db=pmc`, `summaries`, `article`… |
| [`pubmed/related`](../models/pubmed/related.md) | ~0.01 | sync | Expand from one paper to its neighbourhood: reviews on the same topic (`similar`), later work building on it… |
| [`pubmed/resolve-ids`](../models/pubmed/resolve-ids.md) | ~0.01 | sync | Turn a DOI into a PMID before calling `article`, or a PMID into a PMCID before calling `full_text`. |
| [`pubmed/search`](../models/pubmed/search.md) | ~0.01 | sync | Start here to find PMIDs (or PMCIDs with `db=pmc`) for a topic, author or journal; then call `article` for the… |
| [`pubmed/summaries`](../models/pubmed/summaries.md) | ~0.01 | sync | Batch lookup of bibliographic metadata for known ids (from `search`, `related`, a reference list or a DOI resolved… |
| [`pypi/changelog`](../models/pypi/changelog.md) | ~0.01 | sync | Incrementally track everything that changes on PyPI: poll with the last seen serial. |
| [`pypi/files`](../models/pypi/files.md) | ~0.01 | sync | Enumerate all files across all versions of a package (for mirroring, hash pinning or compatibility scans), or get the… |
| [`pypi/project`](../models/pypi/project.md) | ~0.01 | sync | Look up a Python package by name or pasted pypi.org URL: what it is, who posts it, which Python versions and… |
| [`pypi/provenance`](../models/pypi/provenance.md) | ~0.01 | sync | Verify where a specific wheel or sdist was built and published from (GitHub/GitLab Trusted Publishing) before trusting… |
| [`pypi/recent-releases`](../models/pypi/recent-releases.md) | ~0.01 | sync | Watch for new versions of a package, or discover what was just released or created on PyPI. |
| [`pypi/release`](../models/pypi/release.md) | ~0.01 | sync | Check a specific version: dependency pins, Python compatibility, wheels/sdist available with hashes, whether it was… |
| [`pypi/stats`](../models/pypi/stats.md) | ~0.01 | sync | Size PyPI as a whole or see which projects dominate its storage. |
| [`pypi/user-projects`](../models/pypi/user-projects.md) | ~0.01 | sync | Find every package published or maintained by a given PyPI username (from a project's ownership or maintainer links). |
| [`querit/search`](../models/querit/search.md) | ~0.0048 | sync | Search the web with Querit and get ranked results with title, URL, snippet and optional page content chunks for AI… |
| [`realtor/property`](../models/realtor/property.md) | 0.00015 / call | async | Get a Realtor.com property by listing URL with price, history, beds, baths, size, lot, year built, schools, agent and… |
| [`realtor/search`](../models/realtor/search.md) | 0.00015 / call | async | Get Realtor.com listings from a search results URL with address, price, beds, baths, size, status and listing link. |
| [`recherche-entreprises/get-company`](../models/recherche-entreprises/get-company.md) | ~0.01 | sync | Due diligence or M&A screening on one French company: SIREN, headcount band, revenue and executives in one call. |
| [`recherche-entreprises/search-companies`](../models/recherche-entreprises/search-companies.md) | ~0.01 | sync | Screening and prospect lists of French companies: e.g. |
| [`recherche-entreprises/search-near-point`](../models/recherche-entreprises/search-near-point.md) | ~0.01 | sync | Local market mapping: which companies operate establishments around an address or coordinates, e.g. |
| [`reclame-aqui/company`](../models/reclame-aqui/company.md) | ~0.01 | sync | Look up a company's reputation and identity when you know its shortname (from search_companies or a pasted profile URL). |
| [`reclame-aqui/company-complaints`](../models/reclame-aqui/company-complaints.md) | ~0.01 | sync | List or paginate a company's complaints. |
| [`reclame-aqui/complaint`](../models/reclame-aqui/complaint.md) | ~0.01 | sync | Read one complaint's text, the company reply and the consumer's evaluation. |
| [`reclame-aqui/search-companies`](../models/reclame-aqui/search-companies.md) | ~0.01 | sync | Start here to resolve a company's shortname and numeric id from a name or CNPJ before calling company,… |
| [`reclame-aqui/search-complaints`](../models/reclame-aqui/search-complaints.md) | ~0.01 | sync | Find complaints about a topic ('reembolso', a product name) across Reclame Aqui or within one company. |
| [`reclame-aqui/segment-ranking`](../models/reclame-aqui/segment-ranking.md) | ~0.01 | sync | Rank companies in a category, e.g. |
| [`reclame-aqui/segments`](../models/reclame-aqui/segments.md) | ~0.01 | sync | Discover the main_segment/sub_segment pair for segment_ranking or browse Reclame Aqui's category taxonomy. |
| [`reddit/app/check-subreddit-muted`](../models/reddit/app/check-subreddit-muted.md) | 0.001 / call | sync | Checks whether a specified Reddit subreddit is muted by the current account using its ID. Supports an optional flag to… |
| [`reddit/app/comment-replies`](../models/reddit/app/comment-replies.md) | 0.001 / call | sync | Returns replies and nested sub-comments under a Reddit post comment using a continuation cursor. Supports custom… |
| [`reddit/app/community-highlights`](../models/reddit/app/community-highlights.md) | 0.001 / call | sync | Returns featured highlight content for a designated Reddit community, such as popular posts and announcements, by… |
| [`reddit/app/dynamic-search`](../models/reddit/app/dynamic-search.md) | 0.001 / call (free quota) | sync | Search Reddit posts, communities, comments, media and users with the Reddit app search. Sort by relevance, hot, top,… |
| [`reddit/app/games-feed`](../models/reddit/app/games-feed.md) | 0.001 / call | sync | Returns recommended gaming posts from Reddit app feeds. Supports filtering by sorting method and time range, with… |
| [`reddit/app/home-feed`](../models/reddit/app/home-feed.md) | 0.001 / call | sync | Returns Reddit mobile app home feed content including post metadata, author details, scores, and media links. Supports… |
| [`reddit/app/news-feed`](../models/reddit/app/news-feed.md) | 0.001 / call | sync | Returns news-related recommended content from the Reddit app, including current affairs discussions, with optional… |
| [`reddit/app/popular-feed`](../models/reddit/app/popular-feed.md) | 0.001 / call | sync | Returns trending and popular posts across Reddit with engagement metrics, subreddit details, and media metadata.… |
| [`reddit/app/post-comments`](../models/reddit/app/post-comments.md) | 0.001 / call (free quota) | sync | Returns comment trees for a specific Reddit post by its ID. Supports comment sorting by hot, new, top, best, or… |
| [`reddit/app/post-details`](../models/reddit/app/post-details.md) | 0.001 / call | sync | Returns detailed metadata for a Reddit post by ID, including engagement metrics, author info, and subreddit data.… |
| [`reddit/app/post-details-batch`](../models/reddit/app/post-details-batch.md) | 0.005 / call | sync | Returns detailed post data for up to five Reddit posts specified by ID. Supports optional comment context and… |
| [`reddit/app/post-details-batch-large`](../models/reddit/app/post-details-batch-large.md) | 0.025 / call | sync | Returns details for up to 30 Reddit posts in a single request using comma-separated post IDs. Supports optional… |
| [`reddit/app/search-typeahead`](../models/reddit/app/search-typeahead.md) | 0.001 / call | sync | Returns autocomplete suggestions for the Reddit search box based on typed input. Includes options to toggle adult… |
| [`reddit/app/subreddit-feed`](../models/reddit/app/subreddit-feed.md) | 0.001 / call | sync | Returns the post stream for a specified subreddit. Supports sorting methods, cursor pagination, and filters to exclude… |
| [`reddit/app/subreddit-info`](../models/reddit/app/subreddit-info.md) | 0.001 / call | sync | Returns detailed metadata for a Reddit subreddit, such as rules, descriptions, and app installations. Look up data by… |
| [`reddit/app/subreddit-post-channels`](../models/reddit/app/subreddit-post-channels.md) | 0.001 / call | sync | Returns post channel and flair details for a target subreddit. Supports custom sort methods and time range filters. |
| [`reddit/app/subreddit-settings`](../models/reddit/app/subreddit-settings.md) | 0.001 / call | sync | Returns settings and configuration details for a specified Reddit subreddit, including posting rules, flair settings,… |
| [`reddit/app/subreddit-style`](../models/reddit/app/subreddit-style.md) | 0.001 / call | sync | Returns rules, styling details, and moderator information for a designated Reddit subreddit. Accepts the subreddit… |
| [`reddit/app/trending-searches`](../models/reddit/app/trending-searches.md) | 0.001 / call | sync | Returns currently trending search queries and topics from the Reddit mobile application, with an option to clean and… |
| [`reddit/app/user-active-subreddits`](../models/reddit/app/user-active-subreddits.md) | 0.001 / call | sync | Returns a list of Reddit communities where a specified user participates most actively. Supports optional response… |
| [`reddit/app/user-comments`](../models/reddit/app/user-comments.md) | 0.001 / call | sync | Returns a list of comments submitted by a specified Reddit user. Supports multiple sorting options, customizable page… |
| [`reddit/app/user-posts`](../models/reddit/app/user-posts.md) | 0.001 / call | sync | Returns a list of posts submitted by a specified Reddit user. Results can be sorted by new, top, hot, or controversial… |
| [`reddit/app/user-profile`](../models/reddit/app/user-profile.md) | 0.001 / call | sync | Returns detailed profile information for a specified Reddit app user by username. Supports an optional flag to clean… |
| [`reddit/app/user-trophies`](../models/reddit/app/user-trophies.md) | 0.001 / call | sync | Returns a list of public trophies and achievements for a specified Reddit account. Users can supply a username and… |
| [`reddit/post`](../models/reddit/post.md) | ~0.0005 | sync | Fetch a single Reddit post by URL, including its full body text, score, comment count, upvote ratio, and subreddit, as… |
| [`reddit/post-comments`](../models/reddit/post-comments.md) | ~0.0006 | sync | List the comments on a Reddit post by URL (author, body, score, timestamp, parent comment). Replies carry the parentId… |
| [`reddit/post-transcript`](../models/reddit/post-transcript.md) | ~0.0012 | sync | Extract the spoken transcript from a Reddit video post by URL. |
| [`reddit/profile`](../models/reddit/profile.md) | ~0.0008 | sync | Fetch a Reddit user's public profile (karma split, post and comment counts, bio, avatar, account age) by username. |
| [`reddit/search`](../models/reddit/search.md) | 0.014286 / call | sync | Search Reddit posts by keyword with an optional continuation token. Use it to discover topic-related discussions or… |
| [`reddit/subreddit-details`](../models/reddit/subreddit-details.md) | ~0.00038 | sync | Fetch a subreddit's metadata (weekly active users, description, and category). |
| [`reddit/subreddit-posts`](../models/reddit/subreddit-posts.md) | ~0.00038 | sync | Fetch posts from a subreddit listing (hot, new, or top). |
| [`reddit/subreddit-search`](../models/reddit/subreddit-search.md) | ~0.00035 | sync | Search posts within a single subreddit by query, sort, and timeframe. |
| [`reddit/trending-posts`](../models/reddit/trending-posts.md) | ~0.0003 | sync | Get currently trending Reddit posts across all subreddits with stable cursor pagination. |
| [`reddit/user-comments`](../models/reddit/user-comments.md) | ~0.0006 | sync | List a Reddit user's comments by username, sorted by new, top, hot, or controversial, with the parent post title and… |
| [`reddit/user-posts`](../models/reddit/user-posts.md) | ~0.00038 | sync | List a Reddit user's posts by username, sorted by new, top, hot, or controversial, with cursor pagination. |
| [`redfin/property`](../models/redfin/property.md) | ~0.0008 | sync | Fetch full details for a single Redfin home by its listing URL (price, beds, baths, square feet, address, listing… |
| [`redfin/search`](../models/redfin/search.md) | 0.00015 / call | async | Search Redfin home listings by region, map bounds or search URL with price, beds, baths, size, status and property… |
| [`resident-advisor/areas`](../models/resident-advisor/areas.md) | ~0.01 | sync | First step of event discovery: you need the numeric `area_id` for `events`, or the time zone and currency of a city. |
| [`resident-advisor/artist`](../models/resident-advisor/artist.md) | ~0.01 | sync | You have an artist id (from `search` or an event's `artists[].id`), an RA slug, or a pasted `https://ra.co/dj/{slug}`… |
| [`resident-advisor/event`](../models/resident-advisor/event.md) | ~0.01 | sync | You have an RA event id (from `events`, `search`, `venue`, `artist`) or a pasted `https://ra.co/events/{id}` URL and… |
| [`resident-advisor/events`](../models/resident-advisor/events.md) | ~0.01 | sync | Discover events by city and date; take `area_id` from `areas` and chain each `events[].id` into `event` for tickets. |
| [`resident-advisor/search`](../models/resident-advisor/search.md) | ~0.01 | sync | You know a name (artist, club, party, promoter, city) and need its RA id to chain into `event`, `venue`, `artist` or… |
| [`resident-advisor/venue`](../models/resident-advisor/venue.md) | ~0.01 | sync | You have a venue id (from `search`, `events[].venue.id`, or a pasted `https://ra.co/clubs/{id}` URL) and need the… |
| [`sam-gov/detail`](../models/sam-gov/detail.md) | ~0.01 | sync | Fetch one US federal tender or solicitation (SAM.gov contract opportunity) by its 32-character notice id (the id in… |
| [`sam-gov/entities-changes`](../models/sam-gov/entities-changes.md) | ~0.01 | sync | Collect registrations updated since the last run. |
| [`sam-gov/entities-get`](../models/sam-gov/entities-get.md) | ~0.01 | sync | You have UEIs or CAGE codes and want the registration records. |
| [`sam-gov/entities-search`](../models/sam-gov/entities-search.md) | ~0.01 | sync | Find registrants by name, NAICS or state; use entities_get when you already have a UEI or CAGE. |
| [`sam-gov/entities-status`](../models/sam-gov/entities-status.md) | ~0.01 | sync | Learn whether a new monthly entity extract was published and get its URL, size, hash and record count before… |
| [`sam-gov/exclusions-get`](../models/sam-gov/exclusions-get.md) | ~0.01 | sync | Look up one exclusion record, or check whether a registrant is excluded. |
| [`sam-gov/exclusions-list`](../models/sam-gov/exclusions-list.md) | ~0.01 | sync | Collect every active exclusion, or one classification, in pages. |
| [`sam-gov/exclusions-status`](../models/sam-gov/exclusions-status.md) | ~0.01 | sync | Check for a new daily exclusions snapshot before exclusions_list, or to pin a publication. |
| [`sam-gov/search`](../models/sam-gov/search.md) | ~0.01 | sync | Search US federal procurement tenders on SAM.gov: open solicitations, RFPs, RFQs, sources sought, presolicitations,… |
| [`sams-club/product`](../models/sams-club/product.md) | ~0.00319 | sync | Fetch a SamsClub.com product by URL and get title, member price, stock, brand, model, UPC, rating, description, and… |
| [`sams-club/search`](../models/sams-club/search.md) | ~0.00319 | sync | Search SamsClub.com by keyword with optional sort, price-range, and page filters and get title, member price, stock,… |
| [`sandbase/image-to-prompt`](../models/sandbase/image-to-prompt.md) | 0.003 | sync | Turn a picture into a text-to-image prompt and a negative prompt, written for Midjourney, Stable Diffusion or plain… |
| [`sandbase/video-to-prompt`](../models/sandbase/video-to-prompt.md) | 0.01 | sync | Watch a clip and write a text-to-video prompt for Sora, Veo, Kling or any model, with a negative prompt and a shot list. |
| [`scholar/search-mixed`](../models/scholar/search-mixed.md) | 0.0036 / call | sync | Returns scholarly and academic search results matching a query. Supports filtering by publication year range and… |
| [`scholar/search-scholar`](../models/scholar/search-scholar.md) | 0.0036 / call | sync | Search academic papers on Google Scholar: titles, authors, links, citation counts and snippets, with publication-year… |
| [`scholar/search-web`](../models/scholar/search-web.md) | 0.0036 / call | sync | Returns web search results tailored to academic and research topics. Supports filtering by publication year ranges and… |
| [`scrapecreators/bluesky-post`](../models/scrapecreators/bluesky-post.md) | ~0.002 | sync | Fetches a single Bluesky post by URL, returning the post's record text, author info, embed content, replyCount,… |
| [`scrapecreators/bluesky-user-posts`](../models/scrapecreators/bluesky-user-posts.md) | ~0.002 | sync | Fetches a paginated feed of posts from a Bluesky user, returning each post's uri, record text, author info, embed… |
| [`scrapecreators/facebook-group-posts`](../models/scrapecreators/facebook-group-posts.md) | ~0.002 | sync | Fetches posts from a public Facebook group, limited to 3 posts per page due to API limitations. |
| [`scrapecreators/facebook-post`](../models/scrapecreators/facebook-post.md) | ~0.002 | sync | Retrieves a single public Facebook post or reel by URL. |
| [`scrapecreators/facebook-post-comments`](../models/scrapecreators/facebook-post-comments.md) | ~0.002 | sync | Fetches comments from a Facebook post or reel with cursor-based pagination. |
| [`scrapecreators/facebook-profile-posts`](../models/scrapecreators/facebook-profile-posts.md) | ~0.002 | sync | Returns publicly visible Facebook profile posts, limited to 3 posts per page due to API limitations. |
| [`scrapecreators/facebook-profile-reels`](../models/scrapecreators/facebook-profile-reels.md) | ~0.002 | sync | Fetches up to 10 reels per request from a public Facebook page. |
| [`scrapecreators/instagram-hashtag-posts`](../models/scrapecreators/instagram-hashtag-posts.md) | ~0.002 | sync | Use this when you know the exact hashtag and want Google-indexed public Instagram posts or reels, optional date… |
| [`scrapecreators/instagram-post`](../models/scrapecreators/instagram-post.md) | ~0.002 | sync | Fetches detailed metadata for a single Instagram post or reel by shortcode or URL. |
| [`scrapecreators/instagram-post-comments`](../models/scrapecreators/instagram-post-comments.md) | ~0.002 | sync | Retrieves comments on a public Instagram post or reel. |
| [`scrapecreators/instagram-search-reels`](../models/scrapecreators/instagram-search-reels.md) | ~0.002 | sync | Use this when you only want Google-indexed Instagram reels matching a keyword or phrase, with optional date filters… |
| [`scrapecreators/instagram-user-posts`](../models/scrapecreators/instagram-user-posts.md) | ~0.002 | sync | Returns a paginated feed of a user's public Instagram posts, including reels, photos, videos, and carousels. |
| [`scrapecreators/instagram-user-reels`](../models/scrapecreators/instagram-user-reels.md) | ~0.002 | sync | Returns a paginated list of a user's public Instagram reels (short-form videos). |
| [`scrapecreators/linkedin-company-posts`](../models/scrapecreators/linkedin-company-posts.md) | ~0.002 | sync | Retrieves paginated posts from a LinkedIn company or school page, including each post's URL, ID, publication date, and… |
| [`scrapecreators/linkedin-search-posts`](../models/scrapecreators/linkedin-search-posts.md) | ~0.002 | sync | Finds public LinkedIn posts, feed updates, and Pulse articles by keyword using Google Search, then returns post… |
| [`scrapecreators/pinterest-board`](../models/scrapecreators/pinterest-board.md) | ~0.002 | sync | Fetches a paginated list of pins from a Pinterest board by URL, returning each pin's id, description, title, images,… |
| [`scrapecreators/pinterest-pin`](../models/scrapecreators/pinterest-pin.md) | ~0.002 | sync | Fetches detailed information about a single Pinterest pin by URL, returning title, description, link, dominantColor,… |
| [`scrapecreators/pinterest-search-pins`](../models/scrapecreators/pinterest-search-pins.md) | ~0.002 | sync | Searches Pinterest for pins matching a query, returning results with id, url, title, description, images, link,… |
| [`scrapecreators/reddit-post-comments`](../models/scrapecreators/reddit-post-comments.md) | ~0.002 | sync | Retrieves comments and post details from a Reddit post by URL. |
| [`scrapecreators/reddit-search-posts`](../models/scrapecreators/reddit-search-posts.md) | ~0.002 | sync | Searches across all of Reddit for posts or comments matching a query. |

[All api ranges](../INDEX.md#api) · [Previous page](api-13.md) · [Next page](api-15.md)
