# CNBC API: 8 endpoints with pricing and code examples

Call 8 CNBC endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cnbc/article`](../models/cnbc/article.md) | You have an asset id from search_news, section_articles, tag_articles or most_popular, or a pasted cnbc.com article URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cnbc%2Farticle#inspect) |
| [`cnbc/most-popular`](../models/cnbc/most-popular.md) | What is trending on CNBC right now. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cnbc%2Fmost-popular#inspect) |
| [`cnbc/quotes`](../models/cnbc/quotes.md) | Current price, change, day range and volume for known CNBC symbols; use symbol_suggest to find a symbol first. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cnbc%2Fquotes#inspect) |
| [`cnbc/search-news`](../models/cnbc/search-news.md) | Search CNBC articles and videos by keyword query and format. Retrieve titles, summaries, post dates, authors, section metadata, and asset… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cnbc%2Fsearch-news#inspect) |
| [`cnbc/section-articles`](../models/cnbc/section-articles.md) | Browse a section feed; take the section id from an article's section or pass the path such as /politics/. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cnbc%2Fsection-articles#inspect) |
| [`cnbc/symbol-suggest`](../models/cnbc/symbol-suggest.md) | Find the CNBC symbol for a company or instrument before calling quotes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cnbc%2Fsymbol-suggest#inspect) |
| [`cnbc/tag-articles`](../models/cnbc/tag-articles.md) | Follow a person or topic page; take the tag URL from article related_tags or a cnbc.com topic URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cnbc%2Ftag-articles#inspect) |
| [`cnbc/video`](../models/cnbc/video.md) | A search or feed result has type cnbcvideo and you need the playback URLs or duration. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cnbc%2Fvideo#inspect) |

## Quick start

[Preview `cnbc/article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cnbc%2Farticle) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cnbc/article", "id": 108577541}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
