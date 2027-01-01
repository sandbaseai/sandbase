# Landefeld API: 6 endpoints with pricing and code examples

Call 6 Landefeld endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`landefeld-de/browse-catalog`](../models/landefeld-de/browse-catalog.md) | Browsing the catalogue top-down when no search term is known; traversing to the article groups of a branch. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=landefeld-de%2Fbrowse-catalog#inspect) |
| [`landefeld-de/get-article`](../models/landefeld-de/get-article.md) | Full details for an article number returned by search_articles or list_group_articles, or for a pasted landefeld.de article URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=landefeld-de%2Fget-article#inspect) |
| [`landefeld-de/list-group-articles`](../models/landefeld-de/list-group-articles.md) | List article variants, technical specs, stock, and filter facets for a component line using a Landefeld group ID or group page URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=landefeld-de%2Flist-group-articles#inspect) |
| [`landefeld-de/search-articles`](../models/landefeld-de/search-articles.md) | Search Landefeld articles by part number query or cross-reference. Retrieve matching parts with stock availability, pack sizes, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=landefeld-de%2Fsearch-articles#inspect) |
| [`landefeld-de/search-groups`](../models/landefeld-de/search-groups.md) | Search Landefeld product groups and taxonomy categories by query string with an optional result limit to locate industrial catalogue… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=landefeld-de%2Fsearch-groups#inspect) |
| [`landefeld-de/suggest`](../models/landefeld-de/suggest.md) | Autocomplete, or discovering the shop's vocabulary before a search_groups call. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=landefeld-de%2Fsuggest#inspect) |

## Quick start

[Preview `landefeld-de/browse-catalog` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=landefeld-de%2Fbrowse-catalog) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "landefeld-de/browse-catalog"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
