# Naver API: 22 endpoints with pricing and code examples

Call 22 Naver endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Naver in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Naver%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`naver/ai-mode`](../models/naver/ai-mode.md) | Get Naver's AI-generated answer for a query with the answer text, cited sources and follow-up token for continuing the conversation. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=naver%2Fai-mode#inspect) |
| [`naver/ai-overview`](../models/naver/ai-overview.md) | Naver's AI-generated overview answer for a search query, with the cited sources. | [$0.015 per call](https://sandbaseai.github.io/cli/?model=naver%2Fai-overview#inspect) |
| [`naver/blog-get-blog`](../models/naver/blog-get-blog.md) | You have a blog_id and need the blog's identity, size or category numbers for list_blog_posts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=naver%2Fblog-get-blog#inspect) |
| [`naver/blog-get-post`](../models/naver/blog-get-post.md) | You have a post URL or its blog_id and log_no (from search_posts or list_blog_posts) and need the exact title and text. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=naver%2Fblog-get-post#inspect) |
| [`naver/blog-get-post-comments`](../models/naver/blog-get-post-comments.md) | You have blog_id and log_no and need reader comments; comment_count on get_post says whether there are any. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=naver%2Fblog-get-post-comments#inspect) |
| [`naver/blog-list-blog-posts`](../models/naver/blog-list-blog-posts.md) | You have a blog_id and want its recent posts or a category's posts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=naver%2Fblog-list-blog-posts#inspect) |
| [`naver/blog-search`](../models/naver/blog-search.md) | Search up to five enriched Naver blog results by keyword with stable cursor pagination: result rank, title, excerpt, post and blogger… | [variable (reference: $0.032)](https://sandbaseai.github.io/cli/?model=naver%2Fblog-search#inspect) |
| [`naver/blog-search-blogs`](../models/naver/blog-search-blogs.md) | You know a blogger or blog name but not its blog_id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=naver%2Fblog-search-blogs#inspect) |
| [`naver/flights`](../models/naver/flights.md) | Search domestic and international flight itineraries from Naver Flights using departure codes, arrival codes, dates, and passenger counts. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=naver%2Fflights#inspect) |
| [`naver/knowledge-in`](../models/naver/knowledge-in.md) | Search questions, community answers, and related sponsor ads from Naver Knowledge iN by keyword. It returns question snippets, answer… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=naver%2Fknowledge-in#inspect) |
| [`naver/maps`](../models/naver/maps.md) | Search places on Naver Maps by keyword around a location, with name, category, rating, reviews, address, phone and booking options. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=naver%2Fmaps#inspect) |
| [`naver/news`](../models/naver/news.md) | Search Naver News by keyword to retrieve matching articles with headlines, snippets, media outlets, and release timestamps. | [variable (reference: $0.0008)](https://sandbaseai.github.io/cli/?model=naver%2Fnews#inspect) |
| [`naver/news-by-section`](../models/naver/news-by-section.md) | List headline and recent news stories from a chosen Naver News section. Takes a topic section identifier and an optional limit. | [$0.016188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=naver%2Fnews-by-section#inspect) |
| [`naver/news-comments`](../models/naver/news-comments.md) | Get reader comments and reaction metrics for a specific Naver News article URL. Returns up to 50 comments sorted by popularity, date, or… | [$0.001791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=naver%2Fnews-comments#inspect) |
| [`naver/news-rankings`](../models/naver/news-rankings.md) | List top-ranked articles across Korean news outlets for the current day, with optional filtering by media organization. | [$0.027 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=naver%2Fnews-rankings#inspect) |
| [`naver/place-detail`](../models/naver/place-detail.md) | After place_search, or with an id from a pcmap.place.naver.com / m.place.naver.com / map.naver.com/p/entry/place URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=naver%2Fplace-detail#inspect) |
| [`naver/place-photos`](../models/naver/place-photos.md) | Images of one place. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=naver%2Fplace-photos#inspect) |
| [`naver/place-review-stats`](../models/naver/place-review-stats.md) | Aggregate review signals for one place without paging the feed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=naver%2Fplace-review-stats#inspect) |
| [`naver/place-visitor-reviews`](../models/naver/place-visitor-reviews.md) | The review feed of one place. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=naver%2Fplace-visitor-reviews#inspect) |
| [`naver/qa-search`](../models/naver/qa-search.md) | Search questions on Naver Knowledge iN by keyword and retrieve question titles, category classifications, and answer counts. | [$0.006 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=naver%2Fqa-search#inspect) |
| [`naver/search`](../models/naver/search.md) | Get Naver web results for a query with organic results, news, blogs, knowledge panels and other Naver sections. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=naver%2Fsearch#inspect) |
| [`naver/search-suggest`](../models/naver/search-suggest.md) | Get autocomplete query suggestions from Naver's search box for a specified keyword. | [$0.002396 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=naver%2Fsearch-suggest#inspect) |

## Quick start

[Preview `naver/ai-mode` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=naver%2Fai-mode) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "naver/ai-mode", "query": "서울 맛집 추천"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
