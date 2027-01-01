# CBC News API: 4 endpoints with pricing and code examples

Call 4 CBC News endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cbc-ca/get-article`](../models/cbc-ca/get-article.md) | Full text, exact timestamps and correction history of a story found by search_articles or list_articles, or of a pasted cbc.ca article URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cbc-ca%2Fget-article#inspect) |
| [`cbc-ca/list-articles`](../models/cbc-ca/list-articles.md) | Browse a section or region, optionally within a date range (for example everything CBC Edmonton published last week). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cbc-ca%2Flist-articles#inspect) |
| [`cbc-ca/lookup-region`](../models/cbc-ca/lookup-region.md) | Turn a user's city or region name into CBC's taxonomy path and the candidate category slug for list_articles. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cbc-ca%2Flookup-region#inspect) |
| [`cbc-ca/search-articles`](../models/cbc-ca/search-articles.md) | Find CBC stories by keyword, optionally within a section, then call get_article with a hit's source_id for the full text. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cbc-ca%2Fsearch-articles#inspect) |

## Quick start

[Preview `cbc-ca/get-article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cbc-ca%2Fget-article) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cbc-ca/get-article", "source_id": "9.7378332"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
