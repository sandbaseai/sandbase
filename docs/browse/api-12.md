# SandBase api · `levels-fyi/salary-summary-md` to `opoint/search-headlines`

[All api ranges](../INDEX.md#api) · [Previous page](api-11.md) · [Next page](api-13.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`levels-fyi/salary-summary-md`](../models/levels-fyi/salary-summary-md.md) | 0.01 / call | async | Retrieve an aggregate salary summary in Markdown format for a given company and optional job family. Includes median… |
| [`linkedin/ad`](../models/linkedin/ad.md) | ~0.0012 | sync | Look up a single LinkedIn Ad Library ad by URL and get the advertiser, headline, creative text, format, CTA,… |
| [`linkedin/ads`](../models/linkedin/ads.md) | ~0.0331 | sync | Search the LinkedIn Ad Library by search URL and list the matching ads (advertiser, creative text, format). |
| [`linkedin/ads-search`](../models/linkedin/ads-search.md) | ~0.0012 | sync | Search the LinkedIn Ad Library by company or keyword and list matching ads (advertiser, headline, creative text,… |
| [`linkedin/article`](../models/linkedin/article.md) | ~0.00569 | sync | Read a public LinkedIn article or newsletter issue by URL, including its full body text, author, publication time, and… |
| [`linkedin/comment-reactions`](../models/linkedin/comment-reactions.md) | ~0.0026 | sync | List who reacted to a comment on a LinkedIn post - reactor name, profile URL, job title, and reaction type, 100 per… |
| [`linkedin/comment-replies`](../models/linkedin/comment-replies.md) | ~0.0026 | sync | List up to the 10 newest replies to a comment on a LinkedIn post - reply text, replier name/URL/job title, timestamps,… |
| [`linkedin/company`](../models/linkedin/company.md) | ~0.0011 | sync | Fetch a full LinkedIn company page by URL: name, description, industry, employee count and range, follower count,… |
| [`linkedin/company-employees`](../models/linkedin/company-employees.md) | ~0.006 | sync | List the employees of a LinkedIn company by name or company URL, with optional job-title filtering. |
| [`linkedin/company-posts`](../models/linkedin/company-posts.md) | ~0.0029 | sync | List a LinkedIn company page's recent posts by URL: full text, canonical link, publish date, author, engagement counts… |
| [`linkedin/company-posts-thin`](../models/linkedin/company-posts-thin.md) | ~0.0012 | sync | Post text and link only. No engagement counts, author details, media, or reaction breakdown - for those use… |
| [`linkedin/company-thin`](../models/linkedin/company-thin.md) | ~0.001 | sync | Basic company: name, description, employee count, industry, logo, website, tagline. No follower count, founded year,… |
| [`linkedin/group`](../models/linkedin/group.md) | ~0.0013 | sync | Fetch one LinkedIn group by URL or id: name, description, rules, member count, logo and cover image, creation date,… |
| [`linkedin/group-posts`](../models/linkedin/group-posts.md) | ~0.0026 | sync | List the posts in a LinkedIn group by group URL, newest first: full text, canonical link, publish date, author,… |
| [`linkedin/jobs`](../models/linkedin/jobs.md) | ~0.0195 | sync | Search LinkedIn job listings by title and location - full records with description, salary, applicant count,… |
| [`linkedin/jobs-thin`](../models/linkedin/jobs-thin.md) | ~0.00066 | sync | Cheap job index: title, company, location, posted date, URL. No description, salary, applicant counts, or seniority -… |
| [`linkedin/post`](../models/linkedin/post.md) | ~0.0008 | sync | Fetch a single LinkedIn post or article by URL (title, text, author, like and comment counts, publish date). |
| [`linkedin/post-comments`](../models/linkedin/post-comments.md) | ~0.0029 | sync | List comments on a LinkedIn post - full text, commenter name/URL/job title, timestamps, and engagement. |
| [`linkedin/post-reactions`](../models/linkedin/post-reactions.md) | ~0.0029 | sync | List who reacted to a LinkedIn post - reactor name, profile URL, job title, and reaction type. Lead-gen grade. |
| [`linkedin/post-transcript`](../models/linkedin/post-transcript.md) | ~0.0012 | sync | Get the spoken transcript of a LinkedIn video post by URL. |
| [`linkedin/profile-comments`](../models/linkedin/profile-comments.md) | ~0.0029 | sync | List the comments a LinkedIn member has left on other people's posts - the comment text, its permalink and timestamp,… |
| [`linkedin/profile-posts-full`](../models/linkedin/profile-posts-full.md) | ~0.005 | sync | Fetch recent public LinkedIn profile posts with enriched author, engagement, article, newsletter, media, annotation,… |
| [`linkedin/profile-posts-thin`](../models/linkedin/profile-posts-thin.md) | ~0.005 | sync | Fetch recent public LinkedIn profile posts with portable identity, author, engagement, article, image, video, and… |
| [`linkedin/profile-reactions`](../models/linkedin/profile-reactions.md) | ~0.0029 | sync | List the posts a LinkedIn member has reacted to - the reaction, its timestamp, and the full post it was made on with… |
| [`linkedin/search-companies`](../models/linkedin/search-companies.md) | ~0.005 | sync | Search LinkedIn companies by keyword with optional location filtering, returning normalized company records. |
| [`linkedin/search-groups`](../models/linkedin/search-groups.md) | ~0.0013 | sync | Search LinkedIn groups by keyword, 10 per page: group name, URL, member count, summary, and logo. |
| [`linkedin/search-leads`](../models/linkedin/search-leads.md) | ~0.07 | sync | LinkedIn lead search with Sales Navigator's search and filters: one call returns a page of up to 25 people matching a… |
| [`linkedin/search-posts`](../models/linkedin/search-posts.md) | ~0.0012 | sync | Search public LinkedIn posts by keyword (text, link, publish date). Results come from search-engine matches over… |
| [`linkedin/search-posts-full`](../models/linkedin/search-posts-full.md) | ~0.004 | sync | Search public LinkedIn posts with rich author, engagement, attachment, and poll details. |
| [`linkedin/search-profiles`](../models/linkedin/search-profiles.md) | ~0.198 | sync | Search LinkedIn profiles by keyword with optional location and job-title filters. Each match returns a full profile… |
| [`linkedin/search-profiles-thin`](../models/linkedin/search-profiles-thin.md) | ~0.036 | sync | Cheap people search: name/handle, headline, VANITY profile URL, location. No full profile or email - for full profiles… |
| [`linkedin/user-detail`](../models/linkedin/user-detail.md) | 0.028571 / call | sync | Get a LinkedIn profile by username, including documented core profile fields such as name and headline. Use it to… |
| [`linkedin/web-v2/company-posts`](../models/linkedin/web-v2/company-posts.md) | 0.05 / call | sync | Returns posts from a LinkedIn organization page using the company URL. Supports ordering by top or recent posts and… |
| [`linkedin/web-v2/company-profile`](../models/linkedin/web-v2/company-profile.md) | 0.008 / call | sync | Returns LinkedIn company profile details, including affiliated organizations, using a direct company page URL. |
| [`linkedin/web-v2/job-detail`](../models/linkedin/web-v2/job-detail.md) | 0.05 / call | sync | Returns detailed information for a specific LinkedIn job posting via its URL. Allows optional inclusion of required… |
| [`linkedin/web-v2/post-comments`](../models/linkedin/web-v2/post-comments.md) | 0.05 / call | sync | Returns comments for a specific LinkedIn post using its activity URN. Supports filtering by share URN, sorting by… |
| [`linkedin/web-v2/post-detail`](../models/linkedin/web-v2/post-detail.md) | 0.008 / call | sync | Returns content and metadata for a LinkedIn post or article using its web address. Works with both standard post and… |
| [`linkedin/web-v2/user-posts`](../models/linkedin/web-v2/user-posts.md) | 0.05 / call | sync | Retrieves a member's posts, commented posts, or reacted posts using their profile URL. Supports filtering by activity… |
| [`linkedin/web-v2/user-profile`](../models/linkedin/web-v2/user-profile.md) | 0.008 / call | sync | Retrieves public profile details for a LinkedIn member. Input the full profile link to look up member information. |
| [`linktree/profile`](../models/linktree/profile.md) | ~0.0011 | sync | Get a public Linktree page by URL: title, bio, picture, contact email, linked social accounts, and every link card… |
| [`lmarena/list-available-models`](../models/lmarena/list-available-models.md) | 0.01 / call | async | List all models available for direct interaction on LMArena, including their capabilities (input/output modalities),… |
| [`loopnet/broker-profile`](../models/loopnet/broker-profile.md) | 0.03 / call | async | Get broker profile and contact information including phone numbers, company name, and professional designations. The… |
| [`marketbeat/analyst-ratings`](../models/marketbeat/analyst-ratings.md) | 0.02 / call | async | Get historical monthly analyst rating counts and breakdown. Returns time series data with buy, hold, sell, strong buy… |
| [`marketbeat/competitors`](../models/marketbeat/competitors.md) | 0.01 / call | async | Get competitor comparison data for a stock. Returns multiple comparison tables covering earnings/valuation,… |
| [`marketbeat/earnings`](../models/marketbeat/earnings.md) | 0.01 / call | async | Get earnings estimates and historical earnings data including EPS estimates (low, high, average), number of analyst… |
| [`marketbeat/financial-statements`](../models/marketbeat/financial-statements.md) | 0.02 / call | async | Get financial statements including annual and quarterly income statements, cash flow statements, balance sheets, and… |
| [`marketbeat/insider-trades`](../models/marketbeat/insider-trades.md) | 0.01 / call | async | Get recent insider transactions for a stock including transaction dates, insider names, buy/sell actions, share… |
| [`marketbeat/institutional-ownership`](../models/marketbeat/institutional-ownership.md) | 0.01 / call | async | Get institutional ownership data including top institutional holders, their share positions, market value, portfolio… |
| [`marketbeat/marketrank`](../models/marketbeat/marketrank.md) | 0.01 / call | async | Get MarketRank scores and component details for a stock. Includes overall percentile score and individual category… |
| [`marketbeat/profitability-metrics`](../models/marketbeat/profitability-metrics.md) | 0.01 / call | async | Get key profitability, valuation, debt, and other financial metrics for a stock. Returns a flat key-value mapping of… |
| [`marketbeat/search-stocks`](../models/marketbeat/search-stocks.md) | 0.01 / call | async | Search for stock tickers by company name or symbol. Returns matching stocks with ticker, exchange, name, and URL path. |
| [`marketbeat/short-interest`](../models/marketbeat/short-interest.md) | 0.01 / call | async | Get short interest statistics and historical short interest data for a stock. Summary includes current short interest,… |
| [`marketbeat/stock-forecast`](../models/marketbeat/stock-forecast.md) | 0.01 / call | async | Get analyst forecast data including consensus rating breakdown over time periods, consensus comparison against sector… |
| [`marketbeat/stock-headlines`](../models/marketbeat/stock-headlines.md) | 0.01 / call | async | Get recent news headlines for a stock from various sources. Each headline includes the title, URL, relative date, and… |
| [`marketbeat/stock-overview`](../models/marketbeat/stock-overview.md) | 0.01 / call | async | Get comprehensive stock overview including current price, day change, key stats, company description, and company… |
| [`meijer/scrape/product`](../models/meijer/scrape/product.md) | 0.01 / call | async | Extract structured data from a Meijer product page URL: price, availability and product details, optionally localized… |
| [`mercari/product`](../models/mercari/product.md) | ~0.0012 | sync | Get one Mercari US or Japan listing by item id or URL: title, description, price, original price, status, condition,… |
| [`mercari/search`](../models/mercari/search.md) | ~0.0012 | sync | Search active Mercari US or Japan listings for sale by keyword with optional price-range, condition, category, brand,… |
| [`mercari/sold-listings`](../models/mercari/sold-listings.md) | ~0.0012 | sync | Search Mercari US or Japan sold listings by keyword with optional price-range, condition, category, brand, and sort… |
| [`namecheap/auction-detail`](../models/namecheap/auction-detail.md) | ~0.01 | sync | Inspect one auction or buy-now sale returned by search_auctions or auctions, or a pasted… |
| [`namecheap/auctions`](../models/namecheap/auctions.md) | ~0.01 | sync | List currently running Namecheap Market auctions; optionally filter by TLD. |
| [`namecheap/check-domains`](../models/namecheap/check-domains.md) | ~0.01 | sync | You already know the exact names to check. |
| [`namecheap/market-overview`](../models/namecheap/market-overview.md) | ~0.01 | sync | Get per-collection match counts and a preview for a keyword, or the Market home without a keyword. |
| [`namecheap/marketplace-listings`](../models/namecheap/marketplace-listings.md) | ~0.01 | sync | See which registered names on a keyword are for sale and at what asking price. |
| [`namecheap/search-auctions`](../models/namecheap/search-auctions.md) | ~0.01 | sync | Find current expired-domain auctions or buy-now domains matching keywords (e.g. |
| [`namecheap/search-domains`](../models/namecheap/search-domains.md) | ~0.01 | sync | Start here with a brand or keyword to see which extensions are free and what Namecheap displays for them. |
| [`namecheap/tld-pricing`](../models/namecheap/tld-pricing.md) | ~0.01 | sync | Compare extension prices or look up renewal/transfer cost for a TLD. |
| [`napa/search`](../models/napa/search.md) | 0.01 / call | sync | Search NAPA auto parts by keyword with part number, brand, price, rating and store availability. |
| [`nasdaq/cryptocurrency-quote`](../models/nasdaq/cryptocurrency-quote.md) | 0.01 / call | async | Real-time cryptocurrency price and daily change. Coverage limited to major coins supported by Nasdaq (confirmed: BTC,… |
| [`nasdaq/earnings-calendar`](../models/nasdaq/earnings-calendar.md) | 0.01 / call | async | Earnings calendar for a specified date. Past dates include actual EPS and surprise; future dates include EPS forecasts… |
| [`nasdaq/etf-quote`](../models/nasdaq/etf-quote.md) | 0.01 / call | async | Real-time quote and details for an ETF including price, net change, percentage change, volume, and market status. |
| [`nasdaq/index-detail`](../models/nasdaq/index-detail.md) | 0.01 / call | async | Detailed quote data for a specific market index including price, net change, percentage change, volume, and daily… |
| [`nasdaq/market-indices`](../models/nasdaq/market-indices.md) | 0.01 / call | async | Current values for the NASDAQ Composite index (COMP) including last price, net change, percentage change, volume, and… |
| [`nasdaq/mutual-fund-quote`](../models/nasdaq/mutual-fund-quote.md) | 0.01 / call | async | Quote and details for a mutual fund including NAV and daily change. Mutual funds show isRealTime=false and have no… |
| [`nasdaq/retail-trading-activity`](../models/nasdaq/retail-trading-activity.md) | 0.01 / call | async | Retail Trading Activity Tracker (RTAT) showing the top 5 stocks by percent of retail equity flow, with activity… |
| [`nasdaq/search-symbols`](../models/nasdaq/search-symbols.md) | 0.01 / call | async | Full-text search across stocks, ETFs, funds, and indices by symbol or company name. Returns scored results with… |
| [`nasdaq/stock-dividend-history`](../models/nasdaq/stock-dividend-history.md) | 0.01 / call | async | Dividend history for a stock including ex-dividend date, current yield, annualized dividend, payout ratio, and… |
| [`nasdaq/stock-earnings`](../models/nasdaq/stock-earnings.md) | 0.01 / call | async | Earnings data for a stock: EPS history (previous and upcoming quarters with consensus vs actual) and upcoming earnings… |
| [`nasdaq/stock-financials`](../models/nasdaq/stock-financials.md) | 0.01 / call | async | Financial statements for a stock: Income Statement, Balance Sheet, Cash Flow, and Financial Ratios. Returns 4 periods… |
| [`nasdaq/stock-historical-quotes`](../models/nasdaq/stock-historical-quotes.md) | 0.01 / call | async | Historical OHLCV price data for a symbol. Without explicit date range, defaults to one year ending today. |
| [`nasdaq/stock-institutional-holdings`](../models/nasdaq/stock-institutional-holdings.md) | 0.01 / call | async | Institutional holdings data for a stock: ownership summary, active/new/sold-out position counts, and individual holder… |
| [`nasdaq/stock-news`](../models/nasdaq/stock-news.md) | 0.01 / call | async | Latest news headlines for a stock symbol. Returns articles where the symbol appears as primary or related symbol, with… |
| [`nasdaq/stock-quote`](../models/nasdaq/stock-quote.md) | 0.01 / call | async | Real-time quote for a single equity including last sale price, net change, percentage change, bid/ask, volume, 52-week… |
| [`nasdaq/stock-screener`](../models/nasdaq/stock-screener.md) | 0.01 / call | async | Screen stocks by exchange and market capitalization. Returns paginated results with symbol, name, last sale, change,… |
| [`nasdaq/stock-sec-filings`](../models/nasdaq/stock-sec-filings.md) | 0.01 / call | async | SEC filings for a stock symbol including 10-K, 10-Q, 8-K, and other filing types. Returns filing metadata with links… |
| [`naver/ai-mode`](../models/naver/ai-mode.md) | 0.01 / call | sync | Get Naver's AI-generated answer for a query with the answer text, cited sources and follow-up token for continuing the… |
| [`naver/ai-overview`](../models/naver/ai-overview.md) | 0.015 / call | sync | Naver's AI-generated overview answer for a search query, with the cited sources. |
| [`naver/blog-search`](../models/naver/blog-search.md) | ~0.032 | sync | Search up to five enriched Naver blog results by keyword with stable cursor pagination: result rank, title, excerpt,… |
| [`naver/maps`](../models/naver/maps.md) | 0.01 / call | sync | Search places on Naver Maps by keyword around a location, with name, category, rating, reviews, address, phone and… |
| [`naver/search`](../models/naver/search.md) | 0.01 / call | sync | Get Naver web results for a query with organic results, news, blogs, knowledge panels and other Naver sections. |
| [`newegg/open-box`](../models/newegg/open-box.md) | ~0.01 | sync | Open-box availability on Newegg US for a model number or product keywords: the retailer's Open Box facet, only… |
| [`newegg/product`](../models/newegg/product.md) | ~0.01 | sync | Live price and stock for one Newegg US item number (N82E16814932771, 14-932-771, open-box variant 14-932-771R, or… |
| [`newegg/reviews`](../models/newegg/reviews.md) | ~0.01 | sync | Every written customer review for a Newegg US item, 100 per page: rating, title, text, pros, cons, public display… |
| [`newegg/search`](../models/newegg/search.md) | ~0.01 | sync | Search Newegg US by model number, SKU-like keyword or product name. |
| [`nextdoor/business`](../models/nextdoor/business.md) | ~0.00242 | sync | Fetch one Nextdoor business page by its slug, with phone, email, website, and street address. |
| [`nike/availability`](../models/nike/availability.md) | ~0.01 | sync | Stock bands per size for one style/color or a product family; no exact inventory counts. |
| [`nike/product`](../models/nike/product.md) | ~0.01 | sync | One known style/color or a nike.com/t/ product URL. |
| [`nike/review-summary`](../models/nike/review-summary.md) | ~0.01 | sync | Rating histogram and fit/comfort summary for a style; cheaper than paging reviews. |
| [`nike/reviews`](../models/nike/reviews.md) | ~0.01 | sync | One page of recent public reviews; use review_summary for the histogram, review_photos for images. |
| [`nike/search`](../models/nike/search.md) | ~0.01 | sync | Search Nike US products with query or browse path. |
| [`nike/suggestions`](../models/nike/suggestions.md) | ~0.01 | sync | Autocomplete or popular searches; call before search when the query is uncertain. |
| [`npm/get-download-range`](../models/npm/get-download-range.md) | ~0.01 | sync | Chart or trend a package's downloads day by day; periods up to 18 months per request. |
| [`npm/get-downloads`](../models/npm/get-downloads.md) | ~0.01 | sync | Compare popularity of a few packages or get the weekly/monthly/yearly download total of one; use `get_download_range`… |
| [`npm/get-package`](../models/npm/get-package.md) | ~0.01 | sync | Look up an npm package by name or pasted npmjs.com URL: what it is, who maintains it, which versions exist and which… |
| [`npm/get-package-version`](../models/npm/get-package-version.md) | ~0.01 | sync | Resolve exactly what `name@version` (or `name@latest`, `name@next`) installs: its dependencies, engines, tarball and… |
| [`npm/get-version-downloads`](../models/npm/get-version-downloads.md) | ~0.01 | sync | See which versions of a package are actually installed this week (major-version adoption, whether a deprecated line is… |
| [`npm/list-dependents`](../models/npm/list-dependents.md) | ~0.01 | sync | Find who uses a package (recent adopters, plugins, wrappers); the total dependents count is in `search_packages`… |
| [`npm/list-owner-packages`](../models/npm/list-owner-packages.md) | ~0.01 | sync | List everything a maintainer or an organization posts; provide exactly one of `user` or `org`. |
| [`npm/search-packages`](../models/npm/search-packages.md) | ~0.01 | sync | Find npm packages by words, keyword, author or scope before looking one up by name; the registry returns up to 250… |
| [`npm/suggest-packages`](../models/npm/suggest-packages.md) | ~0.01 | sync | Resolve a partial or misspelled package name to real package names quickly; use `search_packages` for full result pages. |
| [`nvd/cve`](../models/nvd/cve.md) | ~0.01 | sync | You have a CVE id (CVE-2021-44228) or an nvd.nist.gov/vuln/detail URL and need its severity, weakness, affected… |
| [`nvd/recent`](../models/nvd/recent.md) | ~0.01 | sync | Monitoring: what NVD published or changed recently, e.g. |
| [`nvd/search`](../models/nvd/search.md) | ~0.01 | sync | Find CVEs affecting a product or version (cpe_match cpe:2.3:a:apache:log4j:2.14.1), with a weakness (CWE-79), that are… |
| [`ofac/entity`](../models/ofac/entity.md) | ~0.01 | sync | You have an OFAC entity id (from `search`, `record` or elsewhere) and want the structured, machine-readable record… |
| [`ofac/publications`](../models/ofac/publications.md) | ~0.01 | sync | Track when OFAC published list changes, or find the publication id of a change to fetch its delta. |
| [`ofac/record`](../models/ofac/record.md) | ~0.01 | sync | You have an entity_id from `search` (or an SLS entity id) and want the human-readable record as OFAC's search tool… |
| [`ofac/records-changes`](../models/ofac/records-changes.md) | ~0.01 | sync | Apply OFAC's own change history publication by publication instead of diffing snapshots. |
| [`ofac/records-list`](../models/ofac/records-list.md) | ~0.01 | sync | Collect the whole SDN or Consolidated list record by record. |
| [`ofac/reference-lists`](../models/ofac/reference-lists.md) | ~0.01 | sync | Before filtering by program, or to map a program code or list name seen in a record. |
| [`ofac/search`](../models/ofac/search.md) | ~0.01 | sync | Screen a name, ID number, digital currency address or address against OFAC's lists, or list the records of a program /… |
| [`ofac/source-status`](../models/ofac/source-status.md) | ~0.01 | sync | Before `records_list` or `records_changes`, to decide whether the list moved (compare publication_id / sha256 with the… |
| [`open-meteo/air-quality`](../models/open-meteo/air-quality.md) | 0.0001 / call | sync | Hourly air quality forecast for any coordinates: PM2.5, PM10, ozone, NO2, CO, dust, pollen and European/US AQI. |
| [`open-meteo/archive`](../models/open-meteo/archive.md) | 0.0001 / call | sync | Historical weather by coordinates and date range from the ERA5 reanalysis, back to 1940, with hourly and daily… |
| [`open-meteo/climate`](../models/open-meteo/climate.md) | 0.0001 / call | sync | Daily climate model projections to 2050 for any coordinates, from CMIP6 high-resolution models. |
| [`open-meteo/elevation`](../models/open-meteo/elevation.md) | 0.0001 / call | sync | Terrain elevation in meters for one or more coordinates, from a 90 m digital elevation model. |
| [`open-meteo/ensemble`](../models/open-meteo/ensemble.md) | 0.0001 / call | sync | Ensemble weather forecasts by coordinates with every member of a chosen model, for forecast uncertainty and… |
| [`open-meteo/flood`](../models/open-meteo/flood.md) | 0.0001 / call | sync | Daily river discharge forecast and history for any coordinates from the GloFAS flood model. |
| [`open-meteo/forecast`](../models/open-meteo/forecast.md) | 0.0001 / call | sync | Up to 16-day hourly, daily and current weather forecast by coordinates: temperature, precipitation, wind, cloud cover… |
| [`open-meteo/geocoding`](../models/open-meteo/geocoding.md) | 0.0001 / call | sync | Look up places by name and get coordinates, country, timezone, population and elevation for use with the weather APIs. |
| [`open-meteo/historical-forecast`](../models/open-meteo/historical-forecast.md) | 0.0001 / call | sync | Archived high-resolution weather model forecasts by coordinates and date range, as they were issued. |
| [`open-meteo/marine`](../models/open-meteo/marine.md) | 0.0001 / call | sync | Hourly and daily marine forecast by coordinates: wave height, direction and period, swell and ocean currents. |
| [`open-meteo/previous-runs`](../models/open-meteo/previous-runs.md) | 0.0001 / call | sync | Weather forecasts from earlier model runs for the same coordinates, to compare how forecasts changed day by day. |
| [`open-meteo/seasonal`](../models/open-meteo/seasonal.md) | 0.0001 / call | sync | Seasonal weather forecast up to several months ahead by coordinates, from the ECMWF seasonal model. |
| [`openai/moderations`](../models/openai/moderations.md) | 0 / call | sync | Classifies text and images for potentially harmful content with OpenAI's omni-moderation model. Returns a flag,… |
| [`opensanctions/get-dataset`](../models/opensanctions/get-dataset.md) | ~0.01 | sync | With a dataset name from list_datasets, search facets or an entity's data sources. |
| [`opensanctions/get-entity`](../models/opensanctions/get-entity.md) | ~0.01 | sync | After search_entities, with an entity_id. |
| [`opensanctions/list-datasets`](../models/opensanctions/list-datasets.md) | ~0.01 | sync | To discover dataset names for search_entities (datasets / scope) and get_dataset. |
| [`opensanctions/search-entities`](../models/opensanctions/search-entities.md) | ~0.01 | sync | Start here to find an entity_id for get_entity, or to browse a dataset or program with filters only (no q). |
| [`openstreetmap/changesets`](../models/openstreetmap/changesets.md) | ~0.01 | sync | See who edited an area recently and with which tools; auditing a local copy. |
| [`openstreetmap/element-history`](../models/openstreetmap/element-history.md) | ~0.01 | sync | Audit how an element changed over time, or find who last edited it. |
| [`openstreetmap/geocode`](../models/openstreetmap/geocode.md) | ~0.01 | sync | Start here to turn a place name (city, neighbourhood, street, POI) into OSM ids, coordinates, a bbox or a boundary… |
| [`openstreetmap/get-element`](../models/openstreetmap/get-element.md) | ~0.01 | sync | Detail for an id returned by `search_elements`, `geocode` or `map_bbox`; `full` for a way or boundary geometry. |
| [`openstreetmap/map-bbox`](../models/openstreetmap/map-bbox.md) | ~0.01 | sync | A complete dump of a block or plaza for a local database; for category queries over a larger area use `search_elements`. |
| [`openstreetmap/notes`](../models/openstreetmap/notes.md) | ~0.01 | sync | Find open data-quality reports in an area before or after importing it. |
| [`openstreetmap/reverse-geocode`](../models/openstreetmap/reverse-geocode.md) | ~0.01 | sync | You have a lat/lon and need the OSM object and address there. |
| [`opentable/reviews`](../models/opentable/reviews.md) | 0.01 / call | sync | Get diner reviews for a restaurant on OpenTable by restaurant ID, with overall and sub-ratings, text, date and diner… |
| [`opoint/search`](../models/opoint/search.md) | 0.06 / call | async | Search global news by keyword, phrase, or boolean query with filters. |
| [`opoint/search-advanced`](../models/opoint/search-advanced.md) | 0.06 / call | async | Search news with structured expression lines and typed filter ids. |
| [`opoint/search-by-ids`](../models/opoint/search-by-ids.md) | 0.06 / call | async | Fetch specific articles by their site and article id pairs. |
| [`opoint/search-headlines`](../models/opoint/search-headlines.md) | 0.06 / call | async | Search global news and return headlines only, without article text. |

[All api ranges](../INDEX.md#api) · [Previous page](api-11.md) · [Next page](api-13.md)
