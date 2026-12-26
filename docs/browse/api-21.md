# SandBase api · `zhihu/user-info` to `zoopla/search-sold-house-prices`

[All api ranges](../INDEX.md#api) · [Previous page](api-20.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`zhihu/user-info`](../models/zhihu/user-info.md) | 0.014286 / call | sync | Get the public profile for a Zhihu user identified by URL token. Use it to inspect an account found through Zhihu… |
| [`zhihu/web/ai-search-stream`](../models/zhihu/web/ai-search-stream.md) | 0.005 / call | sync | Returns streaming AI search results from Zhihu based on a query prompt. Supports conversational multi-turn sessions… |
| [`zhihu/web/answer-detail`](../models/zhihu/web/answer-detail.md) | 0.001 / call (free quota) | sync | Retrieves detailed information for a specific Zhihu answer using its numeric ID, including answer text, timestamps,… |
| [`zhihu/web/article-search-v3`](../models/zhihu/web/article-search-v3.md) | 0.001 / call (free quota) | sync | Search Zhihu articles and answers by keyword and get titles, excerpts, authors, vote and comment counts, with sorting,… |
| [`zhihu/web/column-article-detail`](../models/zhihu/web/column-article-detail.md) | 0.001 / call (free quota) | sync | Returns detailed information and metadata for a specific Zhihu column article, including author profile details, using… |
| [`zhihu/web/column-articles`](../models/zhihu/web/column-articles.md) | 0.001 / call (free quota) | sync | Returns articles from a specific Zhihu column, including titles, content snippets, vote counts, and author profile… |
| [`zhihu/web/column-comment-config`](../models/zhihu/web/column-comment-config.md) | 0.001 / call | sync | Returns comment settings and options for a Zhihu column article based on the provided article identifier. |
| [`zhihu/web/column-recommend`](../models/zhihu/web/column-recommend.md) | 0.001 / call | sync | Returns recommended similar columns and articles for a specified Zhihu article ID, with support for pagination limits… |
| [`zhihu/web/column-relationship`](../models/zhihu/web/column-relationship.md) | 0.001 / call | sync | Returns interaction details and relationship metadata for a Zhihu column article, including endorsement reaction text… |
| [`zhihu/web/column-search-v3`](../models/zhihu/web/column-search-v3.md) | 0.001 / call | sync | Searches Zhihu columns matching a specified query term. Returns matching column profiles, follower counts, article… |
| [`zhihu/web/comment-v5`](../models/zhihu/web/comment-v5.md) | 0.001 / call | sync | Get the comments on a Zhihu answer: comment text, author, time, like and reply counts, with sorting and pagination. |
| [`zhihu/web/ebook-search-v3`](../models/zhihu/web/ebook-search-v3.md) | 0.001 / call | sync | Searches Zhihu for ebooks matching a query term. Returns publication details including commodity IDs, SKU IDs, and… |
| [`zhihu/web/hot-list`](../models/zhihu/web/hot-list.md) | 0.001 / call (free quota) | sync | Get the Zhihu hot list: trending questions with title, excerpt, heat, answer and follower counts, and links. |
| [`zhihu/web/hot-recommend`](../models/zhihu/web/hot-recommend.md) | 0.001 / call | sync | Returns hot recommendation items and content snippets from Zhihu Web. Supports pagination through offset and… |
| [`zhihu/web/pin-comments`](../models/zhihu/web/pin-comments.md) | 0.001 / call | sync | Returns comments for a Zhihu pin, including author details, like counts, and reply counts. Supports sorting by score… |
| [`zhihu/web/pin-detail`](../models/zhihu/web/pin-detail.md) | 0.001 / call | sync | Retrieves the full content and details of a single Zhihu pin using its unique pin identifier. Returns parsed text… |
| [`zhihu/web/preset-search`](../models/zhihu/web/preset-search.md) | 0.001 / call | sync | Retrieves preset search recommendations and default placeholder queries from Zhihu Web. Returns trending search terms… |
| [`zhihu/web/question-answers`](../models/zhihu/web/question-answers.md) | 0.001 / call (free quota) | sync | Returns a list of answers for a specified Zhihu question. Supports pagination through cursor or offset parameters and… |
| [`zhihu/web/question-detail`](../models/zhihu/web/question-detail.md) | 0.001 / call (free quota) | sync | Retrieves question information on Zhihu using a question ID. Returns the question title, answer counts, comment… |
| [`zhihu/web/recommend-followees`](../models/zhihu/web/recommend-followees.md) | 0.001 / call | sync | Returns a list of recommended users to follow on Zhihu. Access personalized author and contributor suggestions… |
| [`zhihu/web/salt-search-v3`](../models/zhihu/web/salt-search-v3.md) | 0.001 / call (free quota) | sync | Returns Zhihu Salt column and chapter search results matching a specified keyword. Supports pagination with offset and… |
| [`zhihu/web/scholar-search-v3`](../models/zhihu/web/scholar-search-v3.md) | 0.001 / call | sync | Search Zhihu Scholar papers matching specified keywords and filters. Returns paper details including IDs, titles,… |
| [`zhihu/web/search-recommend`](../models/zhihu/web/search-recommend.md) | 0.001 / call | sync | Returns recommended search queries and trending suggestions from Zhihu Web. Helps discover popular topics and keywords… |
| [`zhihu/web/search-suggest`](../models/zhihu/web/search-suggest.md) | 0.001 / call (free quota) | sync | Returns search query suggestions and related topics from Zhihu based on a specified search keyword. |
| [`zhihu/web/sub-comment-v5`](../models/zhihu/web/sub-comment-v5.md) | 0.001 / call | sync | Returns replies to a specific Zhihu comment. Supports pagination through limit and offset parameters alongside custom… |
| [`zhihu/web/topic-search-v3`](../models/zhihu/web/topic-search-v3.md) | 0.001 / call (free quota) | sync | Searches Zhihu topics by keyword and returns matching topic profiles, follower metrics, and highlighted text matches… |
| [`zhihu/web/user-answers`](../models/zhihu/web/user-answers.md) | 0.001 / call (free quota) | sync | Returns answers posted by a specific Zhihu user based on their user token. Supports pagination and sorting results by… |
| [`zhihu/web/user-articles`](../models/zhihu/web/user-articles.md) | 0.001 / call | sync | Retrieves articles posted by a specific Zhihu author using their user identifier. Supports sorting by post date or… |
| [`zhihu/web/user-collections`](../models/zhihu/web/user-collections.md) | 0.001 / call | sync | Returns collections curated by a specific Zhihu user using their user URL token. Supports pagination controls via… |
| [`zhihu/web/user-follow-collections`](../models/zhihu/web/user-follow-collections.md) | 0.001 / call | sync | Returns collections followed by a specific Zhihu user using their account identifier. Supports pagination to browse… |
| [`zhihu/web/user-follow-columns`](../models/zhihu/web/user-follow-columns.md) | 0.001 / call | sync | Returns the list of columns followed by a specific Zhihu user. Supports pagination controls via limit and offset… |
| [`zhihu/web/user-follow-questions`](../models/zhihu/web/user-follow-questions.md) | 0.001 / call | sync | Returns a list of questions followed by a specified Zhihu user. Supports pagination controls through page size and… |
| [`zhihu/web/user-follow-topics`](../models/zhihu/web/user-follow-topics.md) | 0.001 / call (free quota) | sync | Returns the list of topics followed by a specific Zhihu user. Filter and paginate results using user token, limit, and… |
| [`zhihu/web/user-followees`](../models/zhihu/web/user-followees.md) | 0.001 / call | sync | Returns the list of accounts that a specific Zhihu user follows. Supports pagination through limit and offset… |
| [`zhihu/web/user-followers`](../models/zhihu/web/user-followers.md) | 0.001 / call | sync | Retrieves a paginated list of followers for a specified Zhihu user profile. Supports offset and limit parameters for… |
| [`zhihu/web/user-included-articles`](../models/zhihu/web/user-included-articles.md) | 0.001 / call | sync | Returns articles included or featured by a specific Zhihu user. Filter results using pagination parameters alongside… |
| [`zhihu/web/user-info`](../models/zhihu/web/user-info.md) | 0.001 / call | sync | Retrieves public profile metrics and details for a Zhihu user. Returns article counts, answer counts, follower totals,… |
| [`zhihu/web/user-pins`](../models/zhihu/web/user-pins.md) | 0.001 / call | sync | Returns a list of pins or moments posted by a specific Zhihu user. Supports pagination controls using offset and limit… |
| [`zhihu/web/user-search-v3`](../models/zhihu/web/user-search-v3.md) | 0.001 / call (free quota) | sync | Search for Zhihu user profiles by query terms. Returns matching accounts along with follower numbers, article counts,… |
| [`zhihu/web/user-segments`](../models/zhihu/web/user-segments.md) | 0.001 / call | sync | Returns highlighted text segments and line comments for a specified Zhihu member. Supports filtering by content type… |
| [`zhihu/web/video-list`](../models/zhihu/web/video-list.md) | 0.001 / call | sync | Retrieves a paginated list of videos from the Zhihu web platform. Supports pagination controls through page size and… |
| [`zhihu/web/video-search-v3`](../models/zhihu/web/video-search-v3.md) | 0.001 / call | sync | Returns Zhihu video search results matching a specified keyword. Supports pagination using offset and limit… |
| [`zillow/agent-profile`](../models/zillow/agent-profile.md) | 0.0008 / call (free quota) | sync | Fetch one Zillow real estate agent's profile by URL: name, phone, email, brokerage, rating, review count, sales, and… |
| [`zillow/mortgage-rates`](../models/zillow/mortgage-rates.md) | 0.05 / call | async | Retrieve current mortgage interest rates from Zillow Home Loans. Returns rates for various loan types including… |
| [`zillow/open-houses`](../models/zillow/open-houses.md) | 0.03 / call | async | Retrieve the scheduled open houses for a property listing by its Zillow property ID (zpid), together with the… |
| [`zillow/property-details`](../models/zillow/property-details.md) | 0.0008 / call (free quota) | sync | Fetch full details for a single Zillow property listing by URL (price, facts and features, photos, and price/tax… |
| [`zillow/search`](../models/zillow/search.md) | 0.01 / call | sync | Search Zillow listings by region or map bounds with status, price, beds, baths, home type and size filters, returning… |
| [`zillow/zestimate`](../models/zillow/zestimate.md) | ~0.0008 | sync | Get a home's Zestimate and rent Zestimate from Zillow by its listing URL, along with price, facts and features,… |
| [`ziprecruiter/company-jobs`](../models/ziprecruiter/company-jobs.md) | ~0.01 | sync | After search_jobs, with the company slug from a card's company_url (e.g. |
| [`ziprecruiter/job`](../models/ziprecruiter/job.md) | ~0.01 | sync | After search_jobs or company_jobs, with a card's url. |
| [`ziprecruiter/salary`](../models/ziprecruiter/salary.md) | ~0.01 | sync | salary benchmark for a title and city; not a posting's salary (that is on the job card). |
| [`ziprecruiter/search-jobs`](../models/ziprecruiter/search-jobs.md) | ~0.01 | sync | Start here to find job detail URLs and company slugs; pass page=next_page to continue. |
| [`ziprecruiter/suggest-locations`](../models/ziprecruiter/suggest-locations.md) | ~0.01 | sync | Resolve a place name to the "City, ST" form that search_jobs, company_jobs and salary take. |
| [`ziprecruiter/suggest-titles`](../models/ziprecruiter/suggest-titles.md) | ~0.01 | sync | Normalize free text into a title ZipRecruiter knows before search_jobs or salary. |
| [`zoopla/property-listing-details`](../models/zoopla/property-listing-details.md) | 0.09 / call | sync | Get full details of a specific property listing by its Zoopla listing ID. Tries for-sale first, then to-rent if not… |
| [`zoopla/search-estate-agents`](../models/zoopla/search-estate-agents.md) | 0.03 / call | sync | Search for estate agents in a specific location. Returns a paginated list of agents with contact details, logo,… |
| [`zoopla/search-properties-for-sale`](../models/zoopla/search-properties-for-sale.md) | 0.09 / call | sync | Search properties for sale in a specific UK location. |
| [`zoopla/search-properties-to-rent`](../models/zoopla/search-properties-to-rent.md) | 0.03 / call | sync | Search properties to rent in a specific UK location. Returns paginated results including featured and regular rental… |
| [`zoopla/search-sold-house-prices`](../models/zoopla/search-sold-house-prices.md) | 0.06 / call | sync | Search sold house prices in a specific area. Returns paginated results with property sale history including last sale… |

[All api ranges](../INDEX.md#api) · [Previous page](api-20.md)
