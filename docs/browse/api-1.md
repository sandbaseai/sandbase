# SandBase api · `1688/category/info` to `baidu/homepage-summary`

[All api ranges](../INDEX.md#api) · [Next page](api-2.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`1688/category/info`](../models/1688/category/info.md) | 0.014286 / call | sync | Get a 1688 category and its child categories by category ID, or the root categories when no ID is given. |
| [`1688/category/items`](../models/1688/category/items.md) | 0.014286 / call | sync | List 1688 wholesale products in a category with output language, sort, price, dropshipping and factory filters. |
| [`1688/item/description-images`](../models/1688/item/description-images.md) | 0.014286 / call | sync | Get the description images of a 1688 product listing by item ID, for catalog preparation and product research. |
| [`1688/item/detail`](../models/1688/item/detail.md) | 0.014286 / call | sync | Get a 1688 wholesale product by item ID: images, video, SKU options and prices, tiered pricing, minimum order, seller… |
| [`1688/item/detail-by-url`](../models/1688/item/detail-by-url.md) | 0.014286 / call | sync | Get 1688 product details from a product URL: prices by quantity, SKUs, MOQ and supplier, in the chosen language. |
| [`1688/item/reviews`](../models/1688/item/reviews.md) | 0.014286 / call | sync | Get buyer reviews for a 1688 product by item ID with pagination and default or latest sorting, for supplier and… |
| [`1688/item/shipping`](../models/1688/item/shipping.md) | 0.014286 / call | sync | Estimate domestic shipping for a 1688 product to a Chinese province, by quantity and optional total weight. |
| [`1688/search/by-image`](../models/1688/search/by-image.md) | 0.014286 / call | sync | Find 1688 wholesale products that match an image URL, with prices, minimum order quantity and supplier info. Sort and… |
| [`1688/search/cross-border`](../models/1688/search/cross-border.md) | 0.014286 / call | sync | Search 1688 cross-border products by keyword or category with translated titles, sort and sourcing filters. |
| [`1688/search/cross-border-by-image`](../models/1688/search/cross-border-by-image.md) | 0.014286 / call | sync | Find 1688 cross-border products that match an image URL, with translated titles, sorting and sourcing filters such as… |
| [`1688/search/factories`](../models/1688/search/factories.md) | 0.014286 / call | sync | Search 1688 factories and manufacturers by keyword, sorted by default order or repurchase rate. |
| [`1688/search/items`](../models/1688/search/items.md) | 0.014286 / call | sync | Search 1688 wholesale products by keyword with price, minimum order quantity, tiered prices, sales, repurchase rate… |
| [`1688/shop/categories`](../models/1688/shop/categories.md) | 0.014286 / call | sync | List all product categories of a 1688 shop by shop URL or seller member ID. |
| [`1688/shop/info`](../models/1688/shop/info.md) | 0.014286 / call | sync | Get 1688 shop information by shop URL or seller member ID: company, location, ratings and business type. |
| [`1688/shop/items-by-url`](../models/1688/shop/items-by-url.md) | 0.014286 / call | sync | List a 1688 shop's products from its homepage URL, with sort, page size and category filters. |
| [`aaa/ev-charging-prices`](../models/aaa/ev-charging-prices.md) | 0.01 / call | async | Returns national and per-state EV charging price data including cost per kWh and total charger counts for each state.… |
| [`aaa/highest-recorded-prices`](../models/aaa/highest-recorded-prices.md) | 0.01 / call | async | Returns all-time highest recorded average gas prices for a specific state or nationally. If no state_code is provided,… |
| [`aaa/lowest-metro-prices`](../models/aaa/lowest-metro-prices.md) | 0.01 / call | async | Returns metro areas within a state sorted by lowest regular gas price ascending. Useful for finding the cheapest… |
| [`aaa/lowest-state-prices`](../models/aaa/lowest-state-prices.md) | 0.01 / call | async | Returns all states sorted by lowest average regular gas price ascending. Useful for identifying the cheapest states… |
| [`aaa/metro-prices-by-state`](../models/aaa/metro-prices-by-state.md) | 0.01 / call | async | Returns gas price data for all metro/city areas within a given state, including current and historical prices… |
| [`aaa/national-average`](../models/aaa/national-average.md) | 0.02 / call | async | Returns today's AAA national average gas price for all fuel grades (Regular, Mid-Grade, Premium, Diesel) with… |
| [`aaa/news-article-detail`](../models/aaa/news-article-detail.md) | 0.01 / call | async | Returns the full content of a specific news article identified by its URL slug. The slug is obtainable from… |
| [`aaa/news-articles`](../models/aaa/news-articles.md) | 0.01 / call | async | Returns recent AAA gas price news articles with pagination support. Results include article title, publication date,… |
| [`aaa/price-change-by-metro`](../models/aaa/price-change-by-metro.md) | 0.01 / call | async | Returns price changes for all metro areas within a given state, showing the difference between current and historical… |
| [`aaa/price-change-by-state`](../models/aaa/price-change-by-state.md) | 0.02 / call | async | Returns the price change (delta) for a state between the current price and historical averages (day, week, month,… |
| [`aaa/search-news-articles`](../models/aaa/search-news-articles.md) | 0.01 / call | async | Searches the AAA gas price news archive (weekly national reports and state-specific releases going back years) by… |
| [`aaa/state-gas-prices`](../models/aaa/state-gas-prices.md) | 0.01 / call | async | Returns current average gas prices for all 50 US states plus DC across all four fuel grades (Regular, Mid-Grade,… |
| [`aaa/state-price-details`](../models/aaa/state-price-details.md) | 0.01 / call | async | Returns detailed gas price data for a specific state including current prices for all fuel grades, historical averages… |
| [`accuweather/list-cities`](../models/accuweather/list-cities.md) | 0.01 / call | async | List all provinces or major administrative divisions within a country by its ISO 2-letter code. Searches across… |
| [`accuweather/search-locations`](../models/accuweather/search-locations.md) | 0.01 / call | async | Search for location keys and metadata by query string. Returns matching cities with their AccuWeather location keys,… |
| [`accuweather/weather`](../models/accuweather/weather.md) | 0.05 / call | async | Get comprehensive weather data for a city including current conditions, daily and hourly forecasts, alerts, allergens,… |
| [`adyntel/google-ads`](../models/adyntel/google-ads.md) | ~0.112 | sync | Read one page of Google search, image, or video ads for a company domain. |
| [`adyntel/google-keywords`](../models/adyntel/google-keywords.md) | ~0.112 | sync | Compare paid and organic keyword counts, traffic, budget, and CPC for one domain. |
| [`adyntel/linkedin-company-ads`](../models/adyntel/linkedin-company-ads.md) | ~0.112 | sync | Read one page of LinkedIn ads for a company domain or a LinkedIn page id. |
| [`adyntel/linkedin-keyword-search`](../models/adyntel/linkedin-keyword-search.md) | ~0.112 | sync | Search the LinkedIn ad library by keyword and read one page. |
| [`adyntel/meta-ads-library-advertiser`](../models/adyntel/meta-ads-library-advertiser.md) | ~0.112 | sync | Read one page of Facebook and Instagram ads for a company domain or a Facebook page. |
| [`adyntel/meta-ads-library-search`](../models/adyntel/meta-ads-library-search.md) | ~0.112 | sync | Search the Meta ad library by keyword and read one page. |
| [`adyntel/tiktok-ads-company`](../models/adyntel/tiktok-ads-company.md) | ~0.112 | sync | Read TikTok brand ads for a company domain. |
| [`agoda/property-faq`](../models/agoda/property-faq.md) | ~0.01 | sync | Quick facts and policy Q&A for a known property id. |
| [`agoda/property-reviews`](../models/agoda/property-reviews.md) | ~0.01 | sync | Review text and score breakdown for a known property id; Agoda-only counts with provider_id 332. |
| [`agoda/property-rooms`](../models/agoda/property-rooms.md) | ~0.01 | sync | Exact-date, room-type-level, tax-inclusive totals with cancellation terms for a known property id. |
| [`agoda/search`](../models/agoda/search.md) | ~0.01 | sync | Compare properties for exact dates and guests; get property ids for the detail functions. |
| [`agoda/suggest`](../models/agoda/suggest.md) | ~0.01 | sync | Start here to turn a place or property name into Agoda ids. |
| [`agoda/top-destinations`](../models/agoda/top-destinations.md) | ~0.01 | sync | Discover city ids to search without a free-text query. |
| [`ahrefs/batch-analysis-batch-analysis`](../models/ahrefs/batch-analysis-batch-analysis.md) | ~0.013545 | async | Get Domain Rating, backlinks, and traffic metrics for up to 100 targets at once. |
| [`ahrefs/domain-rating`](../models/ahrefs/domain-rating.md) | 0.08 / call | sync | Return the Ahrefs Domain Rating (0-100 authority score) and Ahrefs Rank for a target domain on a given date. 4xx/5xx… |
| [`ahrefs/keywords-explorer-matching-terms`](../models/ahrefs/keywords-explorer-matching-terms.md) | ~0.01419 | async | Find keyword ideas containing seed terms, with volume and difficulty. |
| [`ahrefs/keywords-explorer-overview`](../models/ahrefs/keywords-explorer-overview.md) | ~0.02709 | async | Get volume, difficulty, traffic potential, intent, and CPC for up to 100 keywords. |
| [`ahrefs/keywords-explorer-related-terms`](../models/ahrefs/keywords-explorer-related-terms.md) | ~0.01419 | async | Find keywords related to seed terms, with volume and difficulty. |
| [`ahrefs/keywords-explorer-search-suggestions`](../models/ahrefs/keywords-explorer-search-suggestions.md) | ~0.00774 | async | Get autocomplete-style keyword suggestions for seeds, with volume and CPC. |
| [`ahrefs/keywords-explorer-volume-by-country`](../models/ahrefs/keywords-explorer-volume-by-country.md) | ~0.007095 | async | Split a keyword's search volume across countries. |
| [`ahrefs/keywords-explorer-volume-history`](../models/ahrefs/keywords-explorer-volume-history.md) | ~0.00129 | async | Track a keyword's monthly search volume over time in one country. |
| [`ahrefs/metrics`](../models/ahrefs/metrics.md) | 0.08 / call | sync | Return core Site Explorer metrics for a target domain on a given date: organic and paid keyword counts, top-3 keyword… |
| [`ahrefs/serp-overview-serp-overview`](../models/ahrefs/serp-overview-serp-overview.md) | ~0.0129 | async | Get the top organic results for a keyword with ratings, backlinks, and traffic. |
| [`ahrefs/site-explorer-ai-responses-count`](../models/ahrefs/site-explorer-ai-responses-count.md) | ~0.087075 | async | Count how often eight AI assistants cite a target in generated answers. |
| [`ahrefs/site-explorer-all-backlinks`](../models/ahrefs/site-explorer-all-backlinks.md) | ~0.00645 | async | List a target's backlinks with anchors, source ratings, and link attributes. |
| [`ahrefs/site-explorer-anchors`](../models/ahrefs/site-explorer-anchors.md) | ~0.005805 | async | Break down a target's backlinks by anchor text with referring-domain counts. |
| [`ahrefs/site-explorer-backlinks-stats`](../models/ahrefs/site-explorer-backlinks-stats.md) | ~0.00774 | async | Get a target's live and all-time backlink and referring-domain totals. |
| [`ahrefs/site-explorer-broken-backlinks`](../models/ahrefs/site-explorer-broken-backlinks.md) | ~0.005805 | async | List backlinks pointing at a target's broken (non-200) pages. |
| [`ahrefs/site-explorer-crawled-pages`](../models/ahrefs/site-explorer-crawled-pages.md) | ~0.00645 | async | List a target's pages known to the crawler with URL Rating and HTTP codes. |
| [`ahrefs/site-explorer-domain-rating`](../models/ahrefs/site-explorer-domain-rating.md) | ~0.00129 | async | Get a target's Domain Rating (0-100 link authority) and its global rank. |
| [`ahrefs/site-explorer-domain-rating-history`](../models/ahrefs/site-explorer-domain-rating-history.md) | ~0.00129 | async | Track a target's Domain Rating over time, one row per date bucket. |
| [`ahrefs/site-explorer-keywords-history`](../models/ahrefs/site-explorer-keywords-history.md) | ~0.00387 | async | Track a target's ranking keyword counts by position bucket over time. |
| [`ahrefs/site-explorer-linked-anchors-external`](../models/ahrefs/site-explorer-linked-anchors-external.md) | ~0.003225 | async | Break down a target's outbound external links by anchor text. |
| [`ahrefs/site-explorer-linked-anchors-internal`](../models/ahrefs/site-explorer-linked-anchors-internal.md) | ~0.00258 | async | Break down a target's internal links by anchor text. |
| [`ahrefs/site-explorer-linkeddomains`](../models/ahrefs/site-explorer-linkeddomains.md) | ~0.00258 | async | List domains a target links out to, with link and page counts. |
| [`ahrefs/site-explorer-metrics`](../models/ahrefs/site-explorer-metrics.md) | ~0.02838 | async | Get a target's organic and paid keywords, traffic, and cost estimates. |
| [`ahrefs/site-explorer-metrics-by-country`](../models/ahrefs/site-explorer-metrics-by-country.md) | ~0.014835 | async | Split a target's organic and paid keywords and traffic by country. |
| [`ahrefs/site-explorer-metrics-history`](../models/ahrefs/site-explorer-metrics-history.md) | ~0.013545 | async | Track a target's organic and paid traffic estimates over time. |
| [`ahrefs/site-explorer-organic-competitors`](../models/ahrefs/site-explorer-organic-competitors.md) | ~0.00903 | async | Find domains competing with a target in organic search, with keyword overlap. |
| [`ahrefs/site-explorer-organic-keywords`](../models/ahrefs/site-explorer-organic-keywords.md) | ~0.01548 | async | List keywords a target ranks for with position, volume, and traffic estimates. |
| [`ahrefs/site-explorer-outlinks-stats`](../models/ahrefs/site-explorer-outlinks-stats.md) | ~0.00258 | async | Get a target's outbound link totals: external, internal, and dofollow counts. |
| [`ahrefs/site-explorer-pages-by-backlinks`](../models/ahrefs/site-explorer-pages-by-backlinks.md) | ~0.00516 | async | List a target's pages ordered by backlink and referring-domain counts. |
| [`ahrefs/site-explorer-pages-by-internal-links`](../models/ahrefs/site-explorer-pages-by-internal-links.md) | ~0.001935 | async | List a target's pages ordered by incoming internal link counts. |
| [`ahrefs/site-explorer-pages-by-traffic`](../models/ahrefs/site-explorer-pages-by-traffic.md) | ~0.03612 | async | Bucket a target's pages into organic-traffic ranges with totals per range. |
| [`ahrefs/site-explorer-pages-history`](../models/ahrefs/site-explorer-pages-history.md) | ~0.00129 | async | Track how many of a target's pages rank in organic search over time. |
| [`ahrefs/site-explorer-paid-pages`](../models/ahrefs/site-explorer-paid-pages.md) | ~0.008385 | async | List a target's paid-search landing pages with traffic and ad counts. |
| [`ahrefs/site-explorer-refdomains`](../models/ahrefs/site-explorer-refdomains.md) | ~0.00387 | async | List domains linking to a target with Domain Rating and link counts. |
| [`ahrefs/site-explorer-refdomains-history`](../models/ahrefs/site-explorer-refdomains-history.md) | ~0.00387 | async | Track a target's referring-domain count over time. |
| [`ahrefs/site-explorer-top-pages`](../models/ahrefs/site-explorer-top-pages.md) | ~0.014835 | async | List a target's pages by estimated organic traffic and top keyword. |
| [`ahrefs/site-explorer-total-search-volume-history`](../models/ahrefs/site-explorer-total-search-volume-history.md) | ~0.007095 | async | Track total search volume of keywords a target ranks for over time. |
| [`ahrefs/site-explorer-url-rating-history`](../models/ahrefs/site-explorer-url-rating-history.md) | ~0.00129 | async | Track a target URL's rating over time, one row per date bucket. |
| [`airbnb/search`](../models/airbnb/search.md) | 0.01 / call | sync | Search Airbnb stays by location and dates, with listing name, price, rating, reviews, room type, photos and coordinates. |
| [`akta/companies`](../models/akta/companies.md) | ~0.01 | async | Build a list of companies matching industry, location and funding filters. |
| [`akta/company-headcount-trends`](../models/akta/company-headcount-trends.md) | 0.125 / call | async | Get a company's employee count and growth trends by department. |
| [`akta/company-website-traffic`](../models/akta/company-website-traffic.md) | 0.075 / call | async | Get a company website's monthly visits, engagement and traffic sources. |
| [`akta/concise`](../models/akta/concise.md) | 0.15 / call | async | Get a condensed all-section company profile at a flat price. |
| [`akta/filters-list`](../models/akta/filters-list.md) | 0 | async | List every filter key accepted by company list generation. Free. |
| [`akta/filters-options`](../models/akta/filters-options.md) | 0 | async | Get the allowed values for company list filter keys. Free. |
| [`akta/markdown`](../models/akta/markdown.md) | ~0.025 | async | Get selected company profile sections as one Markdown document. |
| [`akta/news-by-id`](../models/akta/news-by-id.md) | ~0.0005 | async | Fetch complete news article records by their article ids. |
| [`alibaba/b2b-price-tiers`](../models/alibaba/b2b-price-tiers.md) | ~0.01 | sync | Read advertised unit prices in USD from source dollarPrice fields: quantity tiers when the product posts a ladder,… |
| [`alibaba/b2b-product`](../models/alibaba/b2b-product.md) | ~0.01 | sync | Read an Alibaba wholesale product title, MOQ, quantity unit, supplier identity and ordered original-resolution gallery… |
| [`alibaba/b2b-search`](../models/alibaba/b2b-search.md) | ~0.01 | sync | Find wholesale products and suppliers in Alibaba's public keyword search (/trade/search, relevance-ranked, up to 48… |
| [`alibaba/b2b-specifications`](../models/alibaba/b2b-specifications.md) | ~0.01 | sync | Read supplier-advertised product specifications as name/value pairs. |
| [`alibaba/b2b-supplier`](../models/alibaba/b2b-supplier.md) | ~0.01 | sync | Read the supplier summary attached to an Alibaba product: identity, country, business type, platform tenure and… |
| [`alibaba/search`](../models/alibaba/search.md) | ~0.00231 | sync | Search Alibaba by keyword and get up to 25 wholesale listings (title, price range, minimum order, and supplier) in one… |
| [`aliexpress/reviews`](../models/aliexpress/reviews.md) | ~0.00085 | sync | Get one page of buyer reviews for an AliExpress product by id, with rating, text, buyer country, date, bought variant… |
| [`aliexpress/search/products`](../models/aliexpress/search/products.md) | 0.014286 / call | sync | Search AliExpress products by keyword with sort, category, brand, price, locale, region and currency filters. |
| [`amazon-br/offer`](../models/amazon-br/offer.md) | ~0.01 | sync | Get the featured buy-box offer for one Amazon.com.br ASIN or product URL: BRL price, list price and discount, stock… |
| [`amazon-br/product`](../models/amazon-br/product.md) | ~0.01 | sync | Get public Amazon.com.br product details by ASIN or URL: title, brand, BRL price and list price, stock text, buy-box… |
| [`amazon-br/review-summary`](../models/amazon-br/review-summary.md) | ~0.01 | sync | Get the review summary the public Amazon.com.br product page shows: average rating, rating count, the 5-to-1 star… |
| [`amazon-br/search`](../models/amazon-br/search.md) | ~0.01 | sync | Search Amazon.com.br by keyword and return one result page: ASIN, title, BRL price and list price, rating and rating… |
| [`amazon/asins`](../models/amazon/asins.md) | ~0.0033 | sync | Look up to 10 Amazon products in one call by ASIN (title, brand, price, ratings, images, and attributes) as normalized… |
| [`amazon/autocomplete`](../models/amazon/autocomplete.md) | 0.00015 / call | async | Get Amazon search box suggestions for a partial keyword, optionally for a specific Amazon domain and department. |
| [`amazon/best-sellers`](../models/amazon/best-sellers.md) | 0.014286 / call | sync | Get the Amazon Best Sellers list for a category path in a chosen marketplace country, with rank, title, price, rating… |
| [`amazon/category-products`](../models/amazon/category-products.md) | 0.014286 / call | sync | Get paginated Amazon products for a numeric category node in a selected country marketplace, with configurable result… |
| [`amazon/deals`](../models/amazon/deals.md) | ~0.00085 | sync | List today's Amazon deals for one marketplace and get ASIN, title, deal price, list price, discount, deal type, badge… |
| [`amazon/fresh`](../models/amazon/fresh.md) | 0.01 / call | sync | Search Amazon Fresh grocery products for a delivery ZIP code, with title, price, unit price, rating and availability. |
| [`amazon/offers`](../models/amazon/offers.md) | ~0.00085 | sync | List every offer for one Amazon product by ASIN or product URL, the Buy Box first and then the other sellers, and get… |
| [`amazon/product`](../models/amazon/product.md) | 0.015 / call | async | Get an Amazon product by ASIN: title, brand, price, rating, reviews, images, variants, availability, purchase options,… |
| [`amazon/product-detail`](../models/amazon/product-detail.md) | 0.014286 / call | sync | Get details for an Amazon product identified by ASIN in a selected country marketplace. Use it to look up a known… |
| [`amazon/reviews`](../models/amazon/reviews.md) | ~0.016 | sync | Pull customer reviews for any Amazon product by ASIN or URL: rating, title, text, date, and verified-buyer badge. |
| [`amazon/search`](../models/amazon/search.md) | 0.015 / call | async | Search Amazon by keyword: organic results with ASIN, title, price, old price, rating, reviews, Prime and delivery… |
| [`amazon/search-products`](../models/amazon/search-products.md) | 0.014286 / call | sync | Search Amazon marketplace products by keyword or ASIN with country, sort, condition, Prime-only, deals, and page… |
| [`amazon/seller`](../models/amazon/seller.md) | ~0.00085 | sync | Look up one Amazon seller by seller ID and get its name, star rating, positive feedback percentage, feedback counts… |
| [`amazon/seller-products`](../models/amazon/seller-products.md) | ~0.00085 | sync | List one Amazon seller's storefront by seller ID, a page at a time, and get ASIN, title, price, list price, rating,… |
| [`apartments-com/property`](../models/apartments-com/property.md) | 0.00015 / call | async | Get an Apartments.com rental property by URL with floor plans, rent, availability, amenities, fees, pet policy and… |
| [`apartments-com/search`](../models/apartments-com/search.md) | 0.00015 / call | async | Get rental listings from an Apartments.com search URL with property name, address, rent range, beds and listing link. |
| [`apollo/company-bulk-enrich`](../models/apollo/company-bulk-enrich.md) | 0.01975 | sync | Enrich up to 10 companies in one call. Body takes `domains`, an array of bare domains. |
| [`apollo/company-enrich`](../models/apollo/company-enrich.md) | 0.01975 / call | sync | Enrich one company by domain. `domain` is the only parameter and it must be the bare domain (apple.com), not a full URL. |
| [`apollo/company-job-postings`](../models/apollo/company-job-postings.md) | 0.01975 / call | sync | Live job postings for one company, by Apollo organization id. Each posting carries its title, location, posted date… |
| [`apollo/company-news-search`](../models/apollo/company-news-search.md) | 0.01975 / call | sync | News Articles Search from Apollo. Returns the official Apollo API response unchanged. |
| [`apollo/company-record`](../models/apollo/company-record.md) | 0.01975 / call | sync | The complete Apollo record for one company, by Apollo organization id (not by domain). |
| [`apollo/company-search`](../models/apollo/company-search.md) | 0.01975 / call | sync | Find companies matching criteria: name, domain, headcount, industry, location, funding stage and technologies in use. |
| [`apollo/people-match`](../models/apollo/people-match.md) | 0.01975 / call | sync | Enrich one person: give whatever identifiers you have and get back Apollo's full record for them. Send identifiers in… |
| [`apollo/people-search`](../models/apollo/people-search.md) | 0.012 / call | sync | Use the People API Search endpoint to find net new people in the Apollo database. Several filters are available to… |
| [`app-store/product`](../models/app-store/product.md) | 0.00015 / call | async | Read an iOS or Mac app's details, version history, ratings, privacy, and related apps. |
| [`app-store/reviews`](../models/app-store/reviews.md) | 0.00015 / call | async | Read Apple App Store reviews for an app in one storefront country, page by page. |
| [`app-store/search`](../models/app-store/search.md) | 0.00015 / call (free quota) | async | Search iPhone, iPad, and Mac apps or developers on the Apple App Store by storefront. |
| [`apple-maps/place`](../models/apple-maps/place.md) | 0.01 / call | sync | Get an Apple Maps place by MUID with name, category, rating, address, phone, website, hours and coordinates. |
| [`apple-maps/search`](../models/apple-maps/search.md) | 0.01 / call | sync | Search places on Apple Maps by keyword and location, with name, category, rating, address, phone, hours and coordinates. |
| [`artificial-analysis/cost-per-task`](../models/artificial-analysis/cost-per-task.md) | 0.05 / call | async | Get per-model cost-per-task data from the Artificial Analysis homepage. Returns Intelligence Index score, cost per… |
| [`artificial-analysis/llm-providers-leaderboard`](../models/artificial-analysis/llm-providers-leaderboard.md) | 0.01 / call | async | Get the main LLM API Providers Leaderboard data, including all model endpoints and their performance metrics (speed,… |
| [`artificial-analysis/models-list`](../models/artificial-analysis/models-list.md) | 0.02 / call | async | Get a list of all LLM models (one row per model variant, e.g. each effort level) with slug, display name, the release… |
| [`artificial-analysis/search-models`](../models/artificial-analysis/search-models.md) | 0.01 / call | async | Search for models by name or slug. Performs client-side filtering against the full models list, matching the query… |
| [`arxiv/category-taxonomy`](../models/arxiv/category-taxonomy.md) | 0.03 / call | sync | Browse the full arXiv category taxonomy organized by discipline groups. Each group contains categories with their ID,… |
| [`arxiv/count-papers-by-comment`](../models/arxiv/count-papers-by-comment.md) | 0.09 / call | sync | Searches arXiv for papers matching a keyword query that were originally announced in a given calendar month and whose… |
| [`arxiv/paper`](../models/arxiv/paper.md) | 0.03 / call | sync | Fetch detailed metadata for a specific paper by its arXiv ID. Returns title, authors, abstract, categories,… |
| [`arxiv/search-papers`](../models/arxiv/search-papers.md) | 0.03 / call | sync | Full-text search over arXiv papers using keyword, author, title, and category filters combined with AND logic. |
| [`ashby/board`](../models/ashby/board.md) | ~0.01 | sync | To confirm a board slug exists on Ashby and read the employer's name, teams and posting count before listing openings… |
| [`ashby/job`](../models/ashby/job.md) | ~0.01 | sync | When you have a posting id from jobs (items[].id) or a pasted jobs.ashbyhq.com posting or /application URL and need… |
| [`ashby/jobs`](../models/ashby/jobs.md) | ~0.01 | sync | Start here with a board slug to enumerate openings. |
| [`asos/product`](../models/asos/product.md) | ~0.0009 | sync | Fetch an ASOS product by URL from any of its 11 country stores and get title, price, brand, colour, description,… |
| [`asos/search`](../models/asos/search.md) | ~0.00085 | sync | Search ASOS by keyword in any of its 11 country stores with optional sort, price-range, and page filters and get… |
| [`autozone/product`](../models/autozone/product.md) | 0.01 / call | sync | Get an AutoZone part by product ID with brand, part number, price, specifications, warranty, vehicle fitment and store… |
| [`autozone/scrape/category`](../models/autozone/scrape/category.md) | 0.012 / call | async | Extract product listings from an AutoZone category page URL with pagination and preferred-store pricing. |
| [`autozone/search`](../models/autozone/search.md) | 0.01 / call | sync | Search AutoZone auto parts by keyword, optionally for a specific vehicle and store, with part number, brand, price,… |
| [`baidu/board-by-tab`](../models/baidu/board-by-tab.md) | 0.03 / call | sync | General-purpose endpoint to retrieve any board tab (realtime, novel, movie, teleplay) with optional tag filtering.… |
| [`baidu/homepage-summary`](../models/baidu/homepage-summary.md) | 0.03 / call | sync | Fetch the main home/board overview page summary with cloud trending topics and top items for all categories (realtime,… |

[All api ranges](../INDEX.md#api) · [Next page](api-2.md)
