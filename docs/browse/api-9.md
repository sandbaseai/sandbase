# SandBase api · `fred/series-search-tags` to `house-clerk/member-vote`

[All api ranges](../INDEX.md#api) · [Previous page](api-8.md) · [Next page](api-10.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`fred/series-search-tags`](../models/fred/series-search-tags.md) | 1e-05 / call | sync | Search Series Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-tags`](../models/fred/series-tags.md) | 1e-05 / call | sync | Get Series Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-updates`](../models/fred/series-updates.md) | 1e-05 / call | sync | Get Series Updates from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-vintagedates`](../models/fred/series-vintagedates.md) | 1e-05 / call | sync | Get Series Vintage Dates from FRED. Returns the official FRED API response unchanged. |
| [`fred/source`](../models/fred/source.md) | 1e-05 / call | sync | Get Source from FRED. Returns the official FRED API response unchanged. |
| [`fred/source-releases`](../models/fred/source-releases.md) | 1e-05 / call | sync | Get Source Releases from FRED. Returns the official FRED API response unchanged. |
| [`fred/sources`](../models/fred/sources.md) | 1e-05 / call | sync | Get Sources from FRED. Returns the official FRED API response unchanged. |
| [`fred/tags`](../models/fred/tags.md) | 1e-05 / call | sync | Get Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/tags-series`](../models/fred/tags-series.md) | 1e-05 / call | sync | Get Tags Series from FRED. Returns the official FRED API response unchanged. |
| [`fundable/deals`](../models/fundable/deals.md) | ~0.06 | async | Search and filter funding rounds by company, investor, and round details |
| [`fundable/industry-search`](../models/fundable/industry-search.md) | 0 | async | Search industries and super categories by name |
| [`fundable/location-search`](../models/fundable/location-search.md) | 0 | async | Search locations by name and optionally filter by type |
| [`g2/categories`](../models/g2/categories.md) | 0.05 / call | async | Retrieve the full list of software categories and subcategories available on G2. Returns all categories with name,… |
| [`g2/category-products`](../models/g2/category-products.md) | 0.05 / call | async | List software products within a given G2 category. Returns products with name, slug, rating, and review count. |
| [`g2/product-overview`](../models/g2/product-overview.md) | 0.01 / call | async | Retrieve product overview information for a given product slug, including name, description, rating, review count, and… |
| [`g2/product-reviews`](../models/g2/product-reviews.md) | ~0.0025 | sync | Pull G2 software reviews for any product: star rating, what reviewers like and dislike, problems solved, market… |
| [`g2/search-software`](../models/g2/search-software.md) | 0.02 / call | async | Full-text search over G2's software product catalog. Returns matching products with name, slug, rating, review count,… |
| [`georgia-sos/get-business`](../models/georgia-sos/get-business.md) | ~0.01 | sync | After search_businesses, with the business_id of a row, for the full registry record of one entity. |
| [`georgia-sos/get-filing-history`](../models/georgia-sos/get-filing-history.md) | ~0.01 | sync | With a business_id from search_businesses, to list an entity's filings and annual registrations. |
| [`georgia-sos/get-name-history`](../models/georgia-sos/get-name-history.md) | ~0.01 | sync | With a business_id from search_businesses, to see the entity's former names. |
| [`georgia-sos/search-businesses`](../models/georgia-sos/search-businesses.md) | ~0.01 | sync | Start here to find an entity's business_id and control number; use `get_business` for the full record. |
| [`georgia-sos/search-service-of-process`](../models/georgia-sos/search-service-of-process.md) | ~0.01 | sync | To find lawsuits served on the Secretary of State as agent for a Georgia entity, by defendant or plaintiff name. |
| [`georgia-sos/search-trademarks`](../models/georgia-sos/search-trademarks.md) | ~0.01 | sync | To find Georgia state (not federal USPTO) trademark registrations by mark text or registrant. |
| [`getapp/blog-research`](../models/getapp/blog-research.md) | 0.01 / call | async | Retrieve blog posts and software research guides from GetApp's resources section. Returns all published posts with… |
| [`getapp/category-leaders`](../models/getapp/category-leaders.md) | 0.01 / call | async | Retrieve the category page data including top-ranked software products, buyers guide content, facets, and pagination… |
| [`getapp/compare-software`](../models/getapp/compare-software.md) | 0.01 / call | async | Compare two software products side-by-side, including features, pricing, reviews, pros/cons, and support options.… |
| [`getapp/list-categories`](../models/getapp/list-categories.md) | 0.01 / call | async | List all software categories available on GetApp, organized by group header. Returns category names, slugs, header… |
| [`getapp/list-software-by-category`](../models/getapp/list-software-by-category.md) | 0.01 / call | async | List software products in a specific category with pagination. Returns listings with ratings, reviews, pricing info,… |
| [`getapp/software-alternatives`](../models/getapp/software-alternatives.md) | 0.01 / call | async | Retrieve alternative software products for a given product, with detailed comparisons including ratings, pricing, and… |
| [`getapp/software-details`](../models/getapp/software-details.md) | 0.01 / call | async | Retrieve full details for a software product including description, ratings, reviews, features, integrations, pricing,… |
| [`getapp/software-integrations`](../models/getapp/software-integrations.md) | 0.01 / call | async | Retrieve integrations for a software product, including integration names, ratings, and review summaries. |
| [`getapp/software-pricing`](../models/getapp/software-pricing.md) | 0.01 / call | async | Retrieve detailed pricing plans for a software product, including plan names, starting prices, and feature lists per… |
| [`getapp/software-reviews`](../models/getapp/software-reviews.md) | 0.01 / call | async | Retrieve user reviews and rating breakdowns for a software product, including review snippets, individual reviews, and… |
| [`github/advisory`](../models/github/advisory.md) | ~0.01 | sync | One GitHub Advisory Database record by GHSA id, CVE id or github.com/advisories URL: type (reviewed, unreviewed or… |
| [`github/file`](../models/github/file.md) | ~0.002 | sync | The text of one file in a public GitHub repository at a branch, tag or commit, given as a raw.githubusercontent.com… |
| [`github/issue-comments`](../models/github/issue-comments.md) | ~0.0012 | sync | List the comments on a GitHub issue or pull request by its URL, oldest first, with each commenter's login, their… |
| [`github/issue-counts`](../models/github/issue-counts.md) | ~0.01 | sync | Exact issue counts for a repository (pull requests excluded, unlike the repository's open_issues_count): the total for… |
| [`github/labels`](../models/github/labels.md) | ~0.01 | sync | The labels defined in a repository (name, color, description, whether GitHub-default), one page of up to 100. |
| [`github/latest-release`](../models/github/latest-release.md) | ~0.01 | sync | The latest published, non-prerelease, non-draft release of a repository with its release notes (Markdown body), tag,… |
| [`github/malware-advisories`](../models/github/malware-advisories.md) | ~0.01 | sync | Malicious-package advisories from the GitHub Advisory Database (type malware), newest first by default: the package… |
| [`github/releases`](../models/github/releases.md) | ~0.01 | sync | One page of a repository's releases, newest first, including pre-releases and drafts visible to the public, each with… |
| [`github/repo-advisories`](../models/github/repo-advisories.md) | ~0.01 | sync | Published security advisories of one GitHub repository (its Security > Advisories tab) by owner/name or URL, or one of… |
| [`github/repository`](../models/github/repository.md) | ~0.0012 | sync | Fetch a GitHub repository's metadata by URL (stars, forks, language, topics, license, and timestamps). |
| [`github/repository-contributors`](../models/github/repository-contributors.md) | ~0.0012 | sync | List the people who have committed to a GitHub repository by repository URL, ordered by number of commits, with each… |
| [`github/repository-forks`](../models/github/repository-forks.md) | ~0.0012 | sync | List the forks of a GitHub repository by repository URL, with each fork's owner, description, stars, language and last… |
| [`github/repository-issues`](../models/github/repository-issues.md) | ~0.0012 | sync | List a GitHub repository's issues and pull requests by repository URL (GitHub lists pull requests as issues), with… |
| [`github/repository-readme`](../models/github/repository-readme.md) | ~0.0012 | sync | Get a GitHub repository's README by repository URL, as the Markdown text the maintainers wrote, with its file name,… |
| [`github/search-advisories`](../models/github/search-advisories.md) | ~0.01 | sync | Browse and filter the GitHub Advisory Database: reviewed, unreviewed (NVD-imported) or malware advisories by… |
| [`github/search-issues`](../models/github/search-issues.md) | ~0.0024 | sync | Search issues and pull requests across GitHub with GitHub's own search syntax (repo:, is:pr, is:issue, author:,… |
| [`github/search-repos`](../models/github/search-repos.md) | ~0.01 | sync | Search public GitHub repositories with GitHub's search syntax (free text plus qualifiers such as language:rust,… |
| [`github/search-users`](../models/github/search-users.md) | ~0.01 | sync | Search public GitHub users and organizations by free text (matched against login and name only) and qualifiers:… |
| [`github/trending-developers`](../models/github/trending-developers.md) | ~0.0012 | sync | List trending GitHub developers (rank, username, name, avatar, and their most popular repository), optionally filtered… |
| [`github/trending-repositories`](../models/github/trending-repositories.md) | ~0.0012 | sync | List GitHub Trending repositories (rank, stars, stars gained today, language, and description), filterable by language… |
| [`github/user`](../models/github/user.md) | ~0.0012 | sync | Fetch a GitHub user's public profile by handle (name, bio, company, location, followers, and repo counts). |
| [`github/user-activity`](../models/github/user-activity.md) | ~0.0012 | sync | List a GitHub user's public contribution activity by handle (grouped monthly summaries of commits, pull requests, and… |
| [`github/user-contributions`](../models/github/user-contributions.md) | ~0.0012 | sync | Fetch a GitHub user's contribution graph for a year (total contributions plus per-day counts and heatmap intensity). |
| [`github/user-followers`](../models/github/user-followers.md) | ~0.0012 | sync | List a GitHub user's followers by handle (each follower's login, type, avatar, and profile URL) with pagination. |
| [`github/user-following`](../models/github/user-following.md) | ~0.0012 | sync | List the GitHub users a given user follows by handle (each account's login, type, avatar, and profile URL) with… |
| [`github/user-pull-requests`](../models/github/user-pull-requests.md) | ~0.0012 | sync | List a GitHub user's public pull requests by handle (title, repository, state, creation date, and URL) with optional… |
| [`github/user-repositories`](../models/github/user-repositories.md) | ~0.0012 | sync | List a GitHub user's public repositories (name, description, language, stars, and forks) with sorting and cursor… |
| [`glassdoor/companies`](../models/glassdoor/companies.md) | 0.01 / call | sync | Search companies on Glassdoor by name and get company ID, rating, review and salary counts, size, industry and… |
| [`glassdoor/jobs`](../models/glassdoor/jobs.md) | 0.01 / call | sync | Search Glassdoor job listings by keyword and location, with title, company, rating, salary estimate, location and… |
| [`glassdoor/reviews`](../models/glassdoor/reviews.md) | 0.01 / call | sync | Get employee reviews for a company on Glassdoor by company ID, with rating, pros, cons, job title, date and sub-ratings. |
| [`glassdoor/search-jobs`](../models/glassdoor/search-jobs.md) | ~0.01 | sync | Start here for job discovery and employer comparison by hiring activity. |
| [`glassdoor/suggest-employers`](../models/glassdoor/suggest-employers.md) | ~0.01 | sync | Resolve an employer name to its Glassdoor employer id, e.g. |
| [`glassdoor/suggest-keywords`](../models/glassdoor/suggest-keywords.md) | ~0.01 | sync | Normalize a free-text role to the job titles Glassdoor knows before search_jobs. |
| [`glassdoor/suggest-locations`](../models/glassdoor/suggest-locations.md) | ~0.01 | sync | Resolve a place name to a Glassdoor location id before search_jobs. |
| [`google-flights/autocomplete`](../models/google-flights/autocomplete.md) | 0.01 / call | sync | Get Google Flights airport and city suggestions for a partial place name, with IATA codes and location IDs. |
| [`google-flights/calendar`](../models/google-flights/calendar.md) | 0.01 / call | sync | Get the lowest Google Flights fare for each departure date in a range between two airports, for one-way or round trips. |
| [`google-flights/deals`](../models/google-flights/deals.md) | 0.01 / call | sync | Find discounted Google Flights fares from a departure airport, with destination, price, discount, dates and airline. |
| [`google-flights/search`](../models/google-flights/search.md) | 0.015 / call | sync | Google Flights itineraries for a route and date: airlines, times, stops, durations, prices and price insights. |
| [`google-hotels/autocomplete`](../models/google-hotels/autocomplete.md) | 0.01 / call | sync | Get Google Hotels destination and property suggestions for a partial name, with property tokens for hotel lookups. |
| [`google-hotels/photos`](../models/google-hotels/photos.md) | 0.01 / call | sync | Get photos of a hotel on Google Hotels by property token, with image URLs, categories and paging. |
| [`google-hotels/price-calendar`](../models/google-hotels/price-calendar.md) | 0.01 / call | sync | Get the nightly price of a hotel on Google Hotels for each date in a range, by property token and guest count. |
| [`google-hotels/reviews`](../models/google-hotels/reviews.md) | 0.01 / call | sync | Get guest reviews for a hotel on Google Hotels by property token, with rating, text, date, source and category filters. |
| [`google-hotels/search`](../models/google-hotels/search.md) | 0.015 / call | sync | Google Hotels results for a destination and stay dates: hotels, nightly rates, ratings, amenities and offers. |
| [`google-maps/autocomplete`](../models/google-maps/autocomplete.md) | 0.01 / call | sync | Get Google Maps search box suggestions for a partial query near a location, with place names, addresses and place IDs. |
| [`google-maps/contributor-reviews`](../models/google-maps/contributor-reviews.md) | 0.00015 / call | async | Get up to 200 reviews written by one Google Maps contributor. |
| [`google-maps/directions`](../models/google-maps/directions.md) | 0.01 / call | sync | Get Google Maps directions between two places by car, transit, walking, cycling or flight, with routes, distance,… |
| [`google-maps/photo-metadata`](../models/google-maps/photo-metadata.md) | 0.00015 / call | sync | Contributor, place, coordinates, type and date of one Google Maps photo by its data ID. |
| [`google-maps/photos`](../models/google-maps/photos.md) | 0.01 / call | sync | Get photos of a Google Maps place by data ID, with image URLs, categories and paging. |
| [`google-maps/posts`](../models/google-maps/posts.md) | 0.01 / call | sync | Get the owner posts and updates published on a Google Maps place by data ID, with text, images, date and links. |
| [`google-maps/reviews`](../models/google-maps/reviews.md) | 0.00015 / call | async | Get Google Maps reviews for one place with sorting, filtering, and paging. |
| [`google-maps/search`](../models/google-maps/search.md) | 0.01 / call | sync | Search places on Google Maps by keyword around a location, with name, rating, reviews, address, hours, phone, website,… |
| [`google-play/apps`](../models/google-play/apps.md) | 0.00015 / call | sync | Search Google Play apps by keyword or browse categories and top charts, with rating, price and developer. |
| [`google-play/books`](../models/google-play/books.md) | 0.00015 / call | sync | Search Google Play ebooks and audiobooks by keyword or browse categories and charts. |
| [`google-play/games`](../models/google-play/games.md) | 0.00015 / call | sync | Search Google Play games by keyword or browse game categories and top charts. |
| [`google-play/movies`](../models/google-play/movies.md) | 0.00015 / call | async | Search or browse movies, TV shows, episodes, categories, and charts on Google Play. |
| [`google-play/product`](../models/google-play/product.md) | 0.00015 / call | sync | Details of a Google Play app, game, ebook, audiobook or movie by product ID: rating, downloads, price, developer and… |
| [`google-play/reviews`](../models/google-play/reviews.md) | 0.00015 / call (free quota) | async | Get Google Play reviews for a product with rating, sort, platform, and paging. |
| [`google-shopping/immersive-product`](../models/google-shopping/immersive-product.md) | 0.01 / call | sync | Get the full Google Shopping product view by page token: specifications, ratings, reviews and offers from each store… |
| [`google-shopping/product`](../models/google-shopping/product.md) | 0.00015 / call | sync | One Google Shopping product's merchant offers, prices, specifications, reviews and related products. |
| [`google-shopping/search`](../models/google-shopping/search.md) | 0.015 / call | async | Search Google Shopping by keyword: product title, price, old price, store, rating, reviews, delivery and product ID,… |
| [`google/ads`](../models/google/ads.md) | 0.01 / call | sync | Get the paid ads Google shows for a query in a location, with advertiser, headline, description, displayed link,… |
| [`google/ads-transparency`](../models/google/ads-transparency.md) | 0.015 / call | sync | Ads an advertiser is running on Google, from the Ads Transparency Center: creatives, formats, first and last shown… |
| [`google/ai-mode`](../models/google/ai-mode.md) | ~0.002 | sync | Ask Google AI Mode a prompt and receive the cited answer it generates. AI Mode composes the answer at search time, so… |
| [`google/ai-overview`](../models/google/ai-overview.md) | ~0.0015 | sync | Ask Google Search a prompt and receive the AI Overview it generated for that scrape, with every source Google listed.… |
| [`google/autocomplete`](../models/google/autocomplete.md) | 0.01 / call | sync | Get Google search box suggestions for a partial query, localized by country and language. |
| [`google/books`](../models/google/books.md) | 0.01 / call | sync | Search Google Books by keyword and get titles, authors, snippets, publication info and preview links. |
| [`google/events`](../models/google/events.md) | 0.01 / call | sync | Search events listed on Google by keyword and place, with title, date, venue, address, ticket links and thumbnails. |
| [`google/finance`](../models/google/finance.md) | 0.01 / call | sync | Get a Google Finance quote page for a ticker such as GOOGL:NASDAQ: price, movement, key stats, financials, news and… |
| [`google/finance-autocomplete`](../models/google/finance-autocomplete.md) | 0.01 / call | sync | Get Google Finance ticker suggestions for a partial company name or symbol, with exchange and instrument type. |
| [`google/finance-markets`](../models/google/finance-markets.md) | 0.01 / call | sync | List Google Finance market movers and overviews such as indexes, most active, gainers, losers, crypto and currencies,… |
| [`google/forums`](../models/google/forums.md) | 0.01 / call | sync | Get Google's Forums results for a query: discussion threads from Reddit, Quora and other forums with title, snippet,… |
| [`google/gemini-answer`](../models/google/gemini-answer.md) | 0.01 / call | sync | Get the answer Google Gemini gives for a question in the Gemini web app, with answer text, cited sources and a token… |
| [`google/images`](../models/google/images.md) | ~0.00085 | sync | Run a Google Images search and get structured results: image URLs, dimensions, titles, and source pages. |
| [`google/jobs`](../models/google/jobs.md) | 0.01 / call | sync | Search job listings aggregated by Google Jobs with title, company, location, posting date, salary and apply links,… |
| [`google/lens`](../models/google/lens.md) | ~0.00085 | sync | Reverse image search: find web pages and visual matches for an image URL. |
| [`google/local`](../models/google/local.md) | 0.01 / call | sync | Search local businesses on Google by keyword and location, with name, rating, reviews, address, hours, phone and place… |
| [`google/news`](../models/google/news.md) | 0.01 / call | sync | Search Google News by keyword, topic or publication and get headlines with source, date, thumbnail and story clusters,… |
| [`google/patent-details`](../models/google/patent-details.md) | 0.01 / call | sync | Get a Google Patents record by patent ID with title, abstract, claims, inventors, assignees, dates, classifications,… |
| [`google/patents`](../models/google/patents.md) | ~0.00085 | sync | Search Google Patents with title, patent number, inventor, assignee, key dates, and PDF link. |
| [`google/scholar`](../models/google/scholar.md) | ~0.00085 | sync | Search Google Scholar for academic papers with title, authors, citation count, and PDF link. |
| [`google/scholar-author`](../models/google/scholar-author.md) | 0.01 / call | sync | Get a Google Scholar author profile by author ID with affiliation, interests, citation counts, h-index, co-authors and… |
| [`google/search`](../models/google/search.md) | 0.01 / call | sync | Get Google web results for a query with organic results, knowledge graph, local pack, top stories, related questions… |
| [`google/short-videos`](../models/google/short-videos.md) | 0.01 / call | sync | Get Google's Short Videos results for a query: short-form clips from YouTube Shorts, TikTok, Instagram and others with… |
| [`google/translate`](../models/google/translate.md) | 0.01 / call | sync | Translate text with Google Translate between a source and target language code and get the translation with detected… |
| [`google/travel-explore`](../models/google/travel-explore.md) | 0.01 / call | sync | Explore destinations from a departure airport on Google Travel, with cheapest flight and hotel prices, dates and… |
| [`google/trends`](../models/google/trends.md) | 0.01 / call | sync | Get Google Trends data for up to five keywords: interest over time, interest by region, related topics and related… |
| [`google/trends-autocomplete`](../models/google/trends-autocomplete.md) | 0.01 / call | sync | Get Google Trends topic and query suggestions for a keyword, with the topic ID to use in Google Trends lookups. |
| [`google/trends-trending-now`](../models/google/trends-trending-now.md) | 0.01 / call | sync | List searches trending right now on Google in a country, with search volume, growth, start time and related queries,… |
| [`google/videos`](../models/google/videos.md) | ~0.00085 | sync | Search Google for video results (YouTube and others) with title, link, thumbnail, and source. |
| [`greenhouse/board`](../models/greenhouse/board.md) | ~0.01 | sync | To confirm a board token exists on Greenhouse and read the employer's name and blurb before listing its openings with… |
| [`greenhouse/departments`](../models/greenhouse/departments.md) | ~0.01 | sync | To discover department ids for search or to see how openings spread across departments. |
| [`greenhouse/job`](../models/greenhouse/job.md) | ~0.01 | sync | When you have a job post id from jobs or search, or a pasted job page URL, and need the description, departments or… |
| [`greenhouse/jobs`](../models/greenhouse/jobs.md) | ~0.01 | sync | Start here with a board token to enumerate every opening with id, title, location, requisition id, dates and the… |
| [`greenhouse/offices`](../models/greenhouse/offices.md) | ~0.01 | sync | To discover office ids for search or to see where an employer is hiring. |
| [`greenhouse/search`](../models/greenhouse/search.md) | ~0.01 | sync | When you need Greenhouse's own keyword search or a department/office filter, or the department of each post. |
| [`hacker-news/profile`](../models/hacker-news/profile.md) | ~0.0015 | sync | Get a Hacker News user's public profile by username - karma, bio, and account details as clean JSON. |
| [`hacker-news/search`](../models/hacker-news/search.md) | ~0.0015 | sync | Search Hacker News by keyword - matching stories with title, link, author, points, and comment count as clean JSON. |
| [`hacker-news/story`](../models/hacker-news/story.md) | ~0.0015 | sync | Get a Hacker News story by id - title, link, author, points, and comment count as clean JSON. |
| [`hacker-news/story-comments`](../models/hacker-news/story-comments.md) | ~0.0015 | sync | List the comments on a Hacker News story by id - text, author, and timestamp as clean JSON. |
| [`hm/new-arrivals`](../models/hm/new-arrivals.md) | 0.03 / call | sync | Fetch new arrivals for a category. Returns recently added products with pricing and availability. Uses the same… |
| [`hm/product-detail`](../models/hm/product-detail.md) | 0.03 / call | sync | Fetch product details including pricing, availability, color variants, and images for a given article code or product… |
| [`hm/product-details-kr`](../models/hm/product-details-kr.md) | 0.03 / call | sync | Get full product details for a Korean H&M product including all color variants, size-level online availability, images… |
| [`hm/product-listing`](../models/hm/product-listing.md) | 0.03 / call | sync | Fetch paginated product listings for a specific category path. Returns product hits with pricing, images, swatches,… |
| [`hm/products-kr`](../models/hm/products-kr.md) | 0.03 / call | sync | List Korean H&M products by category path. Returns paginated products with Korean names, KRW prices, member prices,… |
| [`hm/related-products-kr`](../models/hm/related-products-kr.md) | 0.03 / call | sync | Get styling and pairing recommendations for a Korean H&M product. |
| [`hm/sale-products`](../models/hm/sale-products.md) | 0.03 / call | sync | Fetch sale/discounted products for a category. Returns products with both regular and discounted prices, discount… |
| [`hm/search-products`](../models/hm/search-products.md) | 0.03 / call | sync | Search for products by keyword. Returns matching products with pricing, images, facets, and pagination. Uses H&M's… |
| [`hm/search-products-kr`](../models/hm/search-products-kr.md) | 0.03 / call | sync | Search Korean H&M products by keyword. |
| [`hm/similar-items`](../models/hm/similar-items.md) | 0.03 / call | sync | Fetch similar product recommendations for a given article code. Returns multiple recommendation lists (style_with,… |
| [`hm/size-guide`](../models/hm/size-guide.md) | 0.03 / call | sync | Return the H&M size guide shown on a product page: measurement tables (chest, waist, hip, inside leg, etc. |
| [`hm/store-finder`](../models/hm/store-finder.md) | 0.03 / call | sync | Fetch physical H&M store locations in the US. Optionally filter by city name using case-insensitive substring… |
| [`home-depot/product`](../models/home-depot/product.md) | 0.015 / call | async | Get a Home Depot product by product ID: title, brand, model number, UPC, price, specifications, images, fulfillment… |
| [`home-depot/product-reviews`](../models/home-depot/product-reviews.md) | 0.015 / call | async | Get Home Depot product reviews by product ID: overall rating, ratings histogram, recommendation counts, and reviews… |
| [`home-depot/search`](../models/home-depot/search.md) | 0.015 / call | async | Search Home Depot products by keyword with price, brand, model number, rating, delivery and pickup availability,… |
| [`homes-com/search`](../models/homes-com/search.md) | 0.00015 / call | async | Get Homes.com listings from a search results URL with address, price, beds, baths, size and listing link. |
| [`house-clerk/member`](../models/house-clerk/member.md) | ~0.01 | sync | You have a Bioguide ID (from `vote`, `member_vote` or a congress.gov URL) and want the member's current profile. |
| [`house-clerk/member-vote`](../models/house-clerk/member-vote.md) | ~0.01 | sync | Answering 'how did member X vote on roll call N of session S of the Cth Congress'. |

[All api ranges](../INDEX.md#api) · [Previous page](api-8.md) · [Next page](api-10.md)
