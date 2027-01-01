# Opoint API: 5 endpoints with pricing and code examples

Call 5 Opoint endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`opoint/search`](../models/opoint/search.md) | Search global news by keyword, phrase, or boolean query with filters. | [$0.06 per call](https://sandbaseai.github.io/cli/?model=opoint%2Fsearch#inspect) |
| [`opoint/search-advanced`](../models/opoint/search-advanced.md) | Search news with structured expression lines and typed filter ids. | [$0.06 per call](https://sandbaseai.github.io/cli/?model=opoint%2Fsearch-advanced#inspect) |
| [`opoint/search-by-ids`](../models/opoint/search-by-ids.md) | Fetch specific articles by their site and article id pairs. | [$0.06 per call](https://sandbaseai.github.io/cli/?model=opoint%2Fsearch-by-ids#inspect) |
| [`opoint/search-headlines`](../models/opoint/search-headlines.md) | Search global news and return headlines only, without article text. | [$0.06 per call](https://sandbaseai.github.io/cli/?model=opoint%2Fsearch-headlines#inspect) |
| [`opoint/suggest`](../models/opoint/suggest.md) | Translate a country, site, language, or media name into a search filter id. | [$0 per run](https://sandbaseai.github.io/cli/?model=opoint%2Fsuggest#inspect) |

## Quick start

[Preview `opoint/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=opoint%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "opoint/search", "searchterm": "electric vehicles"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
