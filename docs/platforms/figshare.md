# Figshare API: 4 endpoints with pricing and code examples

Call 4 Figshare endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`figshare/get-article`](../models/figshare/get-article.md) | When you have a Figshare article ID and need its full description, authors, license, and downloadable file list. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=figshare%2Fget-article#inspect) |
| [`figshare/list-articles`](../models/figshare/list-articles.md) | When browsing the latest public datasets, figures, or software published on Figshare. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=figshare%2Flist-articles#inspect) |
| [`figshare/list-categories`](../models/figshare/list-categories.md) | When discovering Figshare subject taxonomy category IDs and hierarchy paths. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=figshare%2Flist-categories#inspect) |
| [`figshare/search-articles`](../models/figshare/search-articles.md) | When searching Figshare for scientific datasets, code repositories, figures, or supplementary research outputs by keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=figshare%2Fsearch-articles#inspect) |

## Quick start

[Preview `figshare/get-article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=figshare%2Fget-article) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "figshare/get-article", "article_id": 35501313}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
