# BFI Collections Search API: 4 endpoints with pricing and code examples

Call 4 BFI Collections Search endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`collections-search-bfi-org-uk/get-record`](../models/collections-search-bfi-org-uk/get-record.md) | Read the full record behind a `search_records` row or a pasted /web/Details/{database}/{priref} URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=collections-search-bfi-org-uk%2Fget-record#inspect) |
| [`collections-search-bfi-org-uk/list-search-fields`](../models/collections-search-bfi-org-uk/list-search-fields.md) | Before `search_records` on a database whose field names you do not know. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=collections-search-bfi-org-uk%2Flist-search-fields#inspect) |
| [`collections-search-bfi-org-uk/lookup-terms`](../models/collections-search-bfi-org-uk/lookup-terms.md) | Find the exact genre, subject, work type or other authority term spelling before searching on it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=collections-search-bfi-org-uk%2Flookup-terms#inspect) |
| [`collections-search-bfi-org-uk/search-records`](../models/collections-search-bfi-org-uk/search-records.md) | Find BFI catalogue records (films, TV programmes, archive items, books, articles, posters, stills, people) matching field conditions, then… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=collections-search-bfi-org-uk%2Fsearch-records#inspect) |

## Quick start

[Preview `collections-search-bfi-org-uk/get-record` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=collections-search-bfi-org-uk%2Fget-record) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "collections-search-bfi-org-uk/get-record", "priref": "https://collections-search.bfi.org.uk/web/Details/ChoiceFilmWorks/150019971"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
