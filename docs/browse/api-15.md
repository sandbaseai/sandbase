# SandBase api · `scrapecreators/reddit-subreddit-posts` to `taobao/item/reviews`

[All api ranges](../INDEX.md#api) · [Previous page](api-14.md) · [Next page](api-16.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`scrapecreators/reddit-subreddit-posts`](../models/scrapecreators/reddit-subreddit-posts.md) | ~0.002 | sync | Fetches posts from a subreddit with sorting and filtering options. |
| [`scrapecreators/threads-post`](../models/scrapecreators/threads-post.md) | ~0.002 | sync | Fetches a single Threads post by URL, returning the post's caption, like_count, view_counts, reshare_count,… |
| [`scrapecreators/threads-search-posts`](../models/scrapecreators/threads-search-posts.md) | ~0.002 | sync | Searches Threads for posts matching a keyword, returning up to 10 results with caption text, like_count,… |
| [`scrapecreators/threads-user-posts`](../models/scrapecreators/threads-user-posts.md) | ~0.002 | sync | Fetches the most recent posts from a Threads user, returning id, caption text, code, like_count, reshare_count,… |
| [`scrapecreators/tiktok-search-videos`](../models/scrapecreators/tiktok-search-videos.md) | ~0.002 | sync | Searches for TikTok videos by keyword or phrase — the general video search across all of TikTok. |
| [`scrapecreators/tiktok-user-videos`](../models/scrapecreators/tiktok-user-videos.md) | ~0.002 | sync | Fetches videos posted by a TikTok user, sortable by latest or most popular — use this to get a creator's video feed or… |
| [`scrapecreators/tiktok-video`](../models/scrapecreators/tiktok-video.md) | ~0.002 | sync | Fetches detailed data for a single TikTok video by URL, including its metadata and engagement stats. |
| [`scrapecreators/tiktok-video-comments`](../models/scrapecreators/tiktok-video-comments.md) | ~0.002 | sync | Fetches comments on a TikTok video by URL — useful for reading audience reactions, replies, and engagement. |
| [`scrapecreators/truthsocial-user-posts`](../models/scrapecreators/truthsocial-user-posts.md) | ~0.002 | sync | Fetches a paginated list of posts from a Truth Social user, returning text, id, created_at, url, content, account… |
| [`scrapecreators/x-post`](../models/scrapecreators/x-post.md) | ~0.002 | sync | Retrieves detailed information about a specific tweet by URL, including the author's profile and engagement metrics. |
| [`scrapecreators/x-user-posts`](../models/scrapecreators/x-user-posts.md) | ~0.002 | sync | Fetches tweets from a Twitter user's profile by handle. |
| [`scrapecreators/youtube-channel-videos`](../models/scrapecreators/youtube-channel-videos.md) | ~0.002 | sync | Fetches a paginated list of videos uploaded by a YouTube channel, including each video's title, URL, thumbnail, view… |
| [`scrapecreators/youtube-community-posts`](../models/scrapecreators/youtube-community-posts.md) | ~0.002 | sync | Fetches community posts from a YouTube channel's Posts tab, including post ID, URL, content, images, attached video,… |
| [`scrapecreators/youtube-search`](../models/scrapecreators/youtube-search.md) | ~0.002 | sync | Searches YouTube by keyword query and returns matching videos, channels, playlists, shorts, shelves, and live streams. |
| [`scrapecreators/youtube-video`](../models/scrapecreators/youtube-video.md) | ~0.002 | sync | Fetches full details for a YouTube video or short, including title, description, thumbnail, view count (views), like… |
| [`scrapecreators/youtube-video-comments`](../models/scrapecreators/youtube-video-comments.md) | ~0.002 | sync | Fetches comments and replies from a YouTube video, including each comment's text content, author details, like count,… |
| [`sec-edgar/companies-get`](../models/sec-edgar/companies-get.md) | ~0.01 | sync | A single filer's profile or its complete filing history page by page. |
| [`sec-edgar/companies-list`](../models/sec-edgar/companies-list.md) | ~0.01 | sync | Bulk collection of every listed filer's profile. |
| [`sec-edgar/companies-status`](../models/sec-edgar/companies-status.md) | ~0.01 | sync | Before a bulk run of companies_list, or to detect that the ticker index changed. |
| [`sec-edgar/company`](../models/sec-edgar/company.md) | ~0.01 | sync | Resolve a ticker, CIK or company name to its EDGAR filer profile: CIK, name, tickers, exchanges, SIC, filer category,… |
| [`sec-edgar/concept`](../models/sec-edgar/concept.md) | ~0.01 | sync | Every reported value of one XBRL concept for a filer (Revenues, NetIncomeLoss, Assets, EarningsPerShareDiluted ...)… |
| [`sec-edgar/daily-index-changes`](../models/sec-edgar/daily-index-changes.md) | ~0.01 | sync | Incremental collection of new filings since a date; filter forms and 8-K items for M&A events. |
| [`sec-edgar/daily-index-get`](../models/sec-edgar/daily-index-get.md) | ~0.01 | sync | Details of one accession seen in daily_index_list or daily_index_changes. |
| [`sec-edgar/daily-index-list`](../models/sec-edgar/daily-index-list.md) | ~0.01 | sync | Collect every filing of a business day, or the day's 8-Ks with given items. |
| [`sec-edgar/daily-index-status`](../models/sec-edgar/daily-index-status.md) | ~0.01 | sync | To learn which day's index exists before daily_index_list, or to pin a publication. |
| [`sec-edgar/facts-list`](../models/sec-edgar/facts-list.md) | ~0.01 | sync | Bulk collection of a filer's financial facts. |
| [`sec-edgar/facts-status`](../models/sec-edgar/facts-status.md) | ~0.01 | sync | Before paging facts_list for a CIK, or to detect that a filer's facts changed. |
| [`sec-edgar/filing`](../models/sec-edgar/filing.md) | ~0.01 | sync | One filing by accession number: its submission metadata (form, dates, 8-K items) and every document in the filing… |
| [`sec-edgar/filings`](../models/sec-edgar/filings.md) | ~0.01 | sync | List a filer's EDGAR filings newest first, filtered by form type (10-K, 10-Q, 8-K, S-1, 13F-HR, 4, DEF 14A ...) and… |
| [`sec-edgar/form-d`](../models/sec-edgar/form-d.md) | ~0.01 | sync | After form_d_search, or with an accession number from a Form D link: how much a startup or fund raised or is raising,… |
| [`sec-edgar/form-d-search`](../models/sec-edgar/form-d-search.md) | ~0.01 | sync | Private fundraising disclosed to the SEC: which startups or funds filed a Form D this week, a company's Form D history… |
| [`sec-edgar/holdings-13f`](../models/sec-edgar/holdings-13f.md) | ~0.01 | sync | Form 13F-HR holdings of an institutional investment manager: every position from the XML information table (issuer,… |
| [`sec-edgar/insider-transactions-get`](../models/sec-edgar/insider-transactions-get.md) | ~0.01 | sync | To read one filing's complete structured content, footnotes included, after insider_transactions_list. |
| [`sec-edgar/insider-transactions-list`](../models/sec-edgar/insider-transactions-list.md) | ~0.01 | sync | To collect every insider transaction of a quarter in order, or to dump one raw table (DERIV_TRANS, NONDERIV_HOLDING,… |
| [`sec-edgar/insider-transactions-status`](../models/sec-edgar/insider-transactions-status.md) | ~0.01 | sync | To learn which quarters exist and whether a quarter was re-posted before insider_transactions_list, or to hand the… |
| [`sec-edgar/ownership-13d13g-changes`](../models/sec-edgar/ownership-13d13g-changes.md) | ~0.01 | sync | To catch up on every 13D/13G filed since a date without re-reading whole days. |
| [`sec-edgar/ownership-13d13g-get`](../models/sec-edgar/ownership-13d13g-get.md) | ~0.01 | sync | To read one filing's reporting persons and ownership figures when its accession is known. |
| [`sec-edgar/ownership-13d13g-list`](../models/sec-edgar/ownership-13d13g-list.md) | ~0.01 | sync | To collect every 13D/13G filed on a day; follow next_cursor until has_more is false. |
| [`sec-edgar/ownership-13d13g-status`](../models/sec-edgar/ownership-13d13g-status.md) | ~0.01 | sync | To learn which day's index exists and how many 13D/13G filings it holds before ownership_13d13g_list, or to pin a… |
| [`sec-edgar/product-revenue`](../models/sec-edgar/product-revenue.md) | ~0.01 | sync | Reported sales of a named drug or product (Keytruda, Opdivo, Enhertu, Trikafta) by quarter, half-year or year as the… |
| [`sec-edgar/search`](../models/sec-edgar/search.md) | ~0.01 | sync | Primary-source deal terms across companies: licensing, collaboration, merger and acquisition agreements as filed, with… |
| [`sec-edgar/sections`](../models/sec-edgar/sections.md) | ~0.01 | sync | Item sections of a 10-K or 10-Q as plain text: Item 1 Business, 1A Risk Factors, 7 MD&A, 8 Financial Statements and so… |
| [`sec/filings`](../models/sec/filings.md) | ~0.00132 | sync | List a public company's SEC EDGAR filings - form type, filing date, accession number, and document links - by ticker,… |
| [`secform4/13d-filings`](../models/secform4/13d-filings.md) | 0.01 / call | async | Returns recent Schedule 13D filings showing significant ownership positions (>5%) in public companies. 13D filers are… |
| [`secform4/13g-filings`](../models/secform4/13g-filings.md) | 0.01 / call | async | Returns recent Schedule 13G filings showing passive ownership positions (>5%) in public companies. 13G filers are… |
| [`secform4/company-insider-trading`](../models/secform4/company-insider-trading.md) | 0.01 / call | async | Returns the full insider trading history for a specific company identified by its SEC CIK number. Includes all buy,… |
| [`secform4/insider-buy-sell-ratios`](../models/secform4/insider-buy-sell-ratios.md) | 0.01 / call | async | Returns aggregate insider buy/sell ratio data with daily data points going back to 2003. Includes buy count, sell… |
| [`secform4/insider-buys`](../models/secform4/insider-buys.md) | 0.01 / call | async | Returns recent insider purchase transactions from SEC Form 4 filings. Data is delayed by 6 months for public users. |
| [`secform4/insider-sales`](../models/secform4/insider-sales.md) | 0.01 / call | async | Returns recent insider sale transactions from SEC Form 4 filings. Each transaction includes company info, insider… |
| [`secform4/search`](../models/secform4/search.md) | 0.01 / call | async | Searches for insider trading activity by company ticker symbol, CIK number, or company name. Returns all matching… |
| [`secform4/significant-insider-buys`](../models/secform4/significant-insider-buys.md) | 0.01 / call | async | Returns insider purchase transactions filtered to significant buys only (larger dollar amounts). Same fields as… |
| [`secform4/stock-options`](../models/secform4/stock-options.md) | 0.01 / call | async | Returns recent stock option transactions including exercises, awards, grants, conversions, and tax withholdings from… |
| [`segari/scrape/product`](../models/segari/scrape/product.md) | 0.024 / call | async | Extract structured data from a Segari product page URL: price, availability and product details. |
| [`semrush/backlink-anchors`](../models/semrush/backlink-anchors.md) | ~0.08 | sync | Anchor texts used in backlinks to a domain or URL, with backlink counts per anchor. |
| [`semrush/backlink-competitors`](../models/semrush/backlink-competitors.md) | ~0.08 | sync | Domains with a backlink profile similar to the target, ranked by similarity. |
| [`semrush/backlinks`](../models/semrush/backlinks.md) | ~0.08 | sync | Backlinks pointing to a domain or URL, with source URL, target URL and anchor text. |
| [`semrush/backlinks-overview`](../models/semrush/backlinks-overview.md) | 0.004 / call | sync | Backlink summary for a domain or URL: Authority Score, total backlinks, referring domains, URLs and IPs. |
| [`semrush/broad-match-keywords`](../models/semrush/broad-match-keywords.md) | ~0.04 | sync | Broad-match keyword ideas for a seed phrase with search volume, CPC and competition, from a regional database. |
| [`semrush/domain-organic-competitors`](../models/semrush/domain-organic-competitors.md) | ~0.08 | sync | Domains competing with the target in Google organic results, with relevance and common keywords. |
| [`semrush/domain-organic-keywords`](../models/semrush/domain-organic-keywords.md) | ~0.02 | sync | Keywords a domain ranks for in Google organic search, with position, search volume, CPC and URL. |
| [`semrush/domain-overview`](../models/semrush/domain-overview.md) | 0.001 / call (free quota) | sync | Semrush rank, organic keywords, organic traffic, traffic cost and paid keywords for a domain. |
| [`semrush/domain-paid-keywords`](../models/semrush/domain-paid-keywords.md) | ~0.04 | sync | Keywords a domain bids on in Google Ads, with ad position, search volume, CPC and landing URL. |
| [`semrush/domain-rank-history`](../models/semrush/domain-rank-history.md) | ~0.02 | sync | Monthly history of a domain's Semrush rank, organic keywords, organic traffic and traffic cost. |
| [`semrush/domain-vs-domain`](../models/semrush/domain-vs-domain.md) | ~0.16 | sync | Keyword gap between domains: shared and unique keywords with each domain's ranking position. |
| [`semrush/indexed-pages`](../models/semrush/indexed-pages.md) | ~0.08 | sync | Pages of a domain that receive backlinks, with the backlink count of each page. |
| [`semrush/keyword-difficulty`](../models/semrush/keyword-difficulty.md) | ~0.005 | sync | Keyword difficulty score (0-100) for a phrase in a regional Semrush database. |
| [`semrush/keyword-organic-results`](../models/semrush/keyword-organic-results.md) | ~0.02 | sync | Domains and URLs ranking in Google organic results for a keyword, by position. |
| [`semrush/keyword-overview`](../models/semrush/keyword-overview.md) | 0.001 / call (free quota) | sync | Search volume, CPC, competition and number of results for a keyword in a regional database. |
| [`semrush/keyword-paid-results`](../models/semrush/keyword-paid-results.md) | ~0.04 | sync | Advertisers bidding on a keyword in Google Ads, with ad position and landing URL. |
| [`semrush/question-keywords`](../models/semrush/question-keywords.md) | ~0.08 | sync | Question-form keyword ideas for a seed phrase, with search volume, CPC and competition. |
| [`semrush/referring-domains`](../models/semrush/referring-domains.md) | ~0.08 | sync | Domains linking to the target, with the number of backlinks from each domain. |
| [`semrush/url-organic-keywords`](../models/semrush/url-organic-keywords.md) | ~0.02 | sync | Keywords a single URL ranks for in Google organic search, with position, search volume and CPC. |
| [`shop-app/categories`](../models/shop-app/categories.md) | 0.03 / call | sync | Returns all top-level shopping categories available on shop.app. Categories include a Shopify GID, display name, and… |
| [`shop-app/homepage-featured-products`](../models/shop-app/homepage-featured-products.md) | 0.03 / call | sync | Retrieves featured products from the shop.app homepage feed (the product shelves shown to an anonymous visitor, such… |
| [`shop-app/merchant-info`](../models/shop-app/merchant-info.md) | 0.03 / call | sync | Retrieves merchant profile information including name, website, reviews, contacts, store sections, and visual theme.… |
| [`shop-app/merchant-products`](../models/shop-app/merchant-products.md) | 0.03 / call | sync | Retrieves one page of a merchant's in-stock product listing, sorted by the site's most-sales order, in a single… |
| [`shop-app/product-details`](../models/shop-app/product-details.md) | 0.03 / call | sync | Retrieves full details for a single product including current price, original price (if discounted), images, rating,… |
| [`shop-app/search-autocomplete`](../models/shop-app/search-autocomplete.md) | 0.03 / call | sync | Fetches search autocomplete suggestions for a query prefix. Returns both query suggestions (text completions) and… |
| [`shop-app/search-merchants-by-category`](../models/shop-app/search-merchants-by-category.md) | 0.03 / call | sync | Searches for merchants within a shop.app category page. |
| [`shop-app/search-products`](../models/shop-app/search-products.md) | 0.03 / call | sync | Searches shop.app products globally by a free-text keyword and returns one page of matching products from the site's… |
| [`shopee/search/facets`](../models/shopee/search/facets.md) | 0.028571 / call | sync | Get the category facets Shopee shows for a search keyword, to see which categories a query maps to on each site. |
| [`shopify/catalog-lookup-catalog`](../models/shopify/catalog-lookup-catalog.md) | ~0.01 | sync | Look up 1–50 products using product_ids returned by search, or product URLs. |
| [`shopify/catalog-search-catalog`](../models/shopify/catalog-search-catalog.md) | ~0.01 | sync | Search products across Shopify merchants by query, such as trail running shoes under $150. |
| [`shopify/product`](../models/shopify/product.md) | ~0.00085 | sync | Look up one product on any public Shopify store by its handle or product page URL and get title, vendor, type, tags,… |
| [`shopify/products`](../models/shopify/products.md) | ~0.00085 | sync | List the products of any public Shopify store by its domain, a page at a time, with title, vendor, type, tags, price… |
| [`shopify/search`](../models/shopify/search.md) | ~0.00085 | sync | Search one public Shopify store's products by keyword with the store's own search and get its top matches with title,… |
| [`shopify/store`](../models/shopify/store.md) | ~0.00085 | sync | Look up any public Shopify store by its domain and get its name, description, currency, country and city, the… |
| [`shopify/storefront-lookup-catalog`](../models/shopify/storefront-lookup-catalog.md) | ~0.01 | sync | Look up 1–10 product_ids within store_domain. |
| [`shopify/storefront-search-catalog`](../models/shopify/storefront-search-catalog.md) | ~0.01 | sync | Search products in a Shopify store by store_domain and query, or leave query empty to browse. |
| [`similarweb/marketing-channel-share`](../models/similarweb/marketing-channel-share.md) | ~0.5 | sync | Get the share of a website's visits from each marketing channel (direct, search, social, referrals, mail, display) for… |
| [`similarweb/outgoing-referrals`](../models/similarweb/outgoing-referrals.md) | ~0.3 | sync | Get the websites a site's visitors go to next, with visits, share and change for each destination. |
| [`similarweb/ppc-spend`](../models/similarweb/ppc-spend.md) | ~0.075 | sync | Get a website's estimated monthly paid-search (PPC) ad spend in USD. |
| [`similarweb/referrals`](../models/similarweb/referrals.md) | ~0.3 | sync | Get the websites a site's referral traffic comes from, with visits, share and change for each referrer. |
| [`similarweb/traffic-engagement`](../models/similarweb/traffic-engagement.md) | ~0.075 | sync | Get a website's traffic and engagement metrics month by month: visits, page views, visit duration, bounce rate and more. |
| [`similarweb/website-top-geographies`](../models/similarweb/website-top-geographies.md) | ~0.225 | sync | Get the countries a website's traffic comes from, with share and visits for each country. |
| [`slickdeals/deal`](../models/slickdeals/deal.md) | ~0.00213 | sync | Fetch one Slickdeals deal by URL and get title, price, list price, store, coupon code, score, views, comments, and… |
| [`slickdeals/search`](../models/slickdeals/search.md) | ~0.00213 | sync | Search Slickdeals deals by keyword with optional sort, price, discount, and page filters and get title, price, list… |
| [`smartrecruiters/find-companies`](../models/smartrecruiters/find-companies.md) | ~0.01 | sync | When you know an employer's name but not its SmartRecruiters identifier. |
| [`smartrecruiters/get-job`](../models/smartrecruiters/get-job.md) | ~0.01 | sync | For a pasted posting URL in any SmartRecruiters shape (jobs.smartrecruiters.com/<company>/<id>-<slug>,… |
| [`smartrecruiters/list-company-jobs`](../models/smartrecruiters/list-company-jobs.md) | ~0.01 | sync | To enumerate a company's openings, e.g. |
| [`smartrecruiters/search-jobs`](../models/smartrecruiters/search-jobs.md) | ~0.01 | sync | Start here for a keyword or cross-company search, or for a company's newest openings. |
| [`snapchat/profile`](../models/snapchat/profile.md) | ~0.0011 | sync | Fetch a Snapchat user's public profile by username: display name, bio, subscriber count, and recent public content. |
| [`soundcloud/track`](../models/soundcloud/track.md) | 0.00015 / call | async | Get a SoundCloud track by artist and track slug with title, duration, plays, likes, reposts, comments, genre, artwork… |
| [`spotify/album`](../models/spotify/album.md) | ~0.0012 | sync | Fetch a Spotify album's tracklist, play counts, label, and release details by album URL or ID. |
| [`spotify/artist`](../models/spotify/artist.md) | ~0.0012 | sync | Fetch a Spotify artist's discography (albums, singles, top tracks) and metadata by artist URL or ID. |
| [`spotify/play-count`](../models/spotify/play-count.md) | ~0.0022 | sync | Fetch stream counts and stats for a Spotify track, album, or artist URL. |
| [`spotify/podcast`](../models/spotify/podcast.md) | ~0.0012 | sync | Fetch a Spotify podcast show's name, publisher, description, rating, and topics by show URL or ID. |
| [`spotify/podcast-episodes`](../models/spotify/podcast-episodes.md) | ~0.0012 | sync | List a Spotify podcast show's episodes with titles, durations, descriptions, and release dates by show URL or ID. |
| [`spotify/search`](../models/spotify/search.md) | ~0.0012 | sync | Search Spotify for matching tracks, albums, artists, podcasts, and playlists by keyword. |
| [`spotify/track`](../models/spotify/track.md) | ~0.0012 | sync | Fetch a Spotify track's play count, popularity, duration, and album details by track URL or ID. |
| [`sprouts/product`](../models/sprouts/product.md) | 0.00015 / call | async | Get a Sprouts Farmers Market product by URL with name, price, size, description and store availability. |
| [`sprouts/search`](../models/sprouts/search.md) | 0.00015 / call | async | Search Sprouts Farmers Market grocery products by keyword with name, price, size and product URL, optionally for a… |
| [`statcan/changed-tables`](../models/statcan/changed-tables.md) | ~0.01 | sync | To see what was published on a given day, or to check whether a table was refreshed before re-reading it. |
| [`statcan/daily-release`](../models/statcan/daily-release.md) | ~0.01 | sync | To read or cite a StatCan release (CPI, Labour Force Survey, GDP) as published, and to find the tables behind it. |
| [`statcan/daily-releases`](../models/statcan/daily-releases.md) | ~0.01 | sync | To see what Statistics Canada released most recently. |
| [`statcan/search-tables`](../models/statcan/search-tables.md) | ~0.01 | sync | Start here to find the table for a topic (CPI, population estimates, labour force, farm cash receipts) or to resolve a… |
| [`statcan/table-data`](../models/statcan/table-data.md) | ~0.01 | sync | To get numbers from a table: CPI for Edmonton, Alberta population, labour force by province, farm cash receipts. |
| [`statcan/table-metadata`](../models/statcan/table-metadata.md) | ~0.01 | sync | After search_tables, to see a table's dimensions and member names before calling table_data; or to resolve a table… |
| [`statcan/vector-data`](../models/statcan/vector-data.md) | ~0.01 | sync | When a vector id is already known (from table_data, a StatCan page or a citation), e.g. |
| [`steam/app`](../models/steam/app.md) | 0.00015 / call | async | Get a Steam game or app by app ID with title, price, discount, release date, developer, publisher, genres, review… |
| [`steam/app-reviews`](../models/steam/app-reviews.md) | 0.03 / call | sync | Get user reviews for a Steam product with filtering and cursor-based pagination. Returns reviews with author info… |
| [`steam/featured`](../models/steam/featured.md) | 0.03 / call | sync | Get featured, special, trending, and top-selling products from the Steam store. Returns products grouped by category… |
| [`steam/search`](../models/steam/search.md) | 0.00015 / call | async | Search the Steam store by keyword and get games and apps with app ID, title, price, discount, release date and review… |
| [`stockanalysis/market-movers-premarket`](../models/stockanalysis/market-movers-premarket.md) | 0.01 / call | async | Top gainers, losers, and most active stocks in the pre-market session. Each category contains query metadata and a… |
| [`stockanalysis/search-stocks`](../models/stockanalysis/search-stocks.md) | 0.01 / call | async | Full-text search for stocks and ETFs by company name or ticker symbol. Returns matches across multiple global… |
| [`stockanalysis/stock-financials-income`](../models/stockanalysis/stock-financials-income.md) | 0.01 / call | async | Detailed income statement for a stock. Returns annual financial data including revenue, gross profit, operating… |
| [`stockanalysis/stock-list`](../models/stockanalysis/stock-list.md) | 0.01 / call | async | Stocks from a curated stock list by URL slug. Returns the list title, description, stock count, and an array of stock… |
| [`stockanalysis/stock-overview`](../models/stockanalysis/stock-overview.md) | 0.01 / call | async | Real-time quote overview for a stock symbol. Returns current price, change, volume, exchange, market status, 52-week… |
| [`stockanalysis/stock-statistics`](../models/stockanalysis/stock-statistics.md) | 0.01 / call | async | Comprehensive statistics for a stock organized into categorized sections. Each section contains a text summary and a… |
| [`stockx/browse-options`](../models/stockx/browse-options.md) | ~0.01 | sync | Look up valid sort ids and brand aliases before calling search_products or browse_products. |
| [`stockx/browse-products`](../models/stockx/browse-products.md) | ~0.01 | sync | Walk a catalogue slice by category, brand, size, price range or gender instead of free text. |
| [`stockx/get-price-levels`](../models/stockx/get-price-levels.md) | ~0.01 | sync | Market depth for a product or one size variant. |
| [`stockx/get-product`](../models/stockx/get-product.md) | ~0.01 | sync | Price and market check for one known product. |
| [`stockx/get-sales`](../models/stockx/get-sales.md) | ~0.01 | sync | Recent sale prices for a product or one size. |
| [`stockx/search-products`](../models/stockx/search-products.md) | ~0.01 | sync | Find products and their url_key by keyword. |
| [`stubhub/search`](../models/stubhub/search.md) | ~0.01 | sync | Search public StubHub events by keywords such as an artist, team, venue or city. |
| [`substack/posts`](../models/substack/posts.md) | ~0.0444 | sync | Pull posts from any Substack publication by its URL, or pass a single post URL (…/p/slug) to fetch just that one… |
| [`successfactors/get-job`](../models/successfactors/get-job.md) | ~0.01 | sync | With a pasted SuccessFactors posting URL (https://{site}/[...]/job/{slug}/{id}/), or career_site plus a search_jobs… |
| [`successfactors/search-jobs`](../models/successfactors/search-jobs.md) | ~0.01 | sync | Start here with any career-site URL running on SAP SuccessFactors / jobs2web (rmkcdn.successfactors.com assets,… |
| [`sunbiz/entity`](../models/sunbiz/entity.md) | ~0.01 | sync | Look up a Florida corporate registration by document number. |
| [`sunbiz/fictitious-name`](../models/sunbiz/fictitious-name.md) | ~0.01 | sync | Resolve a DBA registration number from fictitious_names or fictitious_names_by_owner to its owning entity or individual. |
| [`sunbiz/fictitious-name-events`](../models/sunbiz/fictitious-name-events.md) | ~0.01 | sync | Inspect the amendments filed against a DBA registration; the detail function's events_filed says whether any exist. |
| [`sunbiz/fictitious-names`](../models/sunbiz/fictitious-names.md) | ~0.01 | sync | Find a Florida trade name / DBA and the registration number behind it; then call fictitious_name for the owner entity. |
| [`sunbiz/fictitious-names-by-owner`](../models/sunbiz/fictitious-names-by-owner.md) | ~0.01 | sync | Reverse lookup: from a Florida entity (document number or FEI/EIN) to the trade names it operates under. |
| [`sunbiz/search`](../models/sunbiz/search.md) | ~0.01 | sync | Browse the official alphabetical entity name list from a query. |
| [`taobao/item/description-images`](../models/taobao/item/description-images.md) | 0.021429 / call | sync | Get the description HTML and the list of description images for a Taobao or Tmall product by item ID, for catalog… |
| [`taobao/item/detail`](../models/taobao/item/detail.md) | 0.021429 / call | sync | Get a Taobao or Tmall product by item ID: title, images, price, SKU options, delivery and seller details. |
| [`taobao/item/detail-v2`](../models/taobao/item/detail-v2.md) | 0.02 / call | sync | Get a Taobao or Tmall product by item ID: title, images, video, prices, attributes, SKU options with stock, shop and… |
| [`taobao/item/questions`](../models/taobao/item/questions.md) | 0.021429 / call | sync | Get buyer questions and answers for a Taobao or Tmall product by item ID, page by page. |
| [`taobao/item/reviews`](../models/taobao/item/reviews.md) | 0.028571 / call | sync | Get Taobao and Tmall product reviews by item ID with pagination, sorted by latest or default, for customer feedback… |

[All api ranges](../INDEX.md#api) · [Previous page](api-14.md) · [Next page](api-16.md)
