# Fandom Wikis API: 4 endpoints with pricing and code examples

Call 4 Fandom Wikis endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fandom/get-page`](../models/fandom/get-page.md) | Read a specific Fandom wiki article by (wiki, page) or by pasting a https://<wiki>.fandom.com/wiki/<title> URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fandom%2Fget-page#inspect) |
| [`fandom/list-category-members`](../models/fandom/list-category-members.md) | Enumerate all characters, planets, items, or episodes inside a Fandom wiki category. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fandom%2Flist-category-members#inspect) |
| [`fandom/search-pages`](../models/fandom/search-pages.md) | Search Fandom community wiki articles by keyword. Retrieve matching page titles, IDs, URLs, and text metrics using a target wiki and query… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fandom%2Fsearch-pages#inspect) |
| [`fandom/site-info`](../models/fandom/site-info.md) | Confirm a Fandom wiki subdomain exists and inspect its size and metadata. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fandom%2Fsite-info#inspect) |

## Quick start

[Preview `fandom/get-page` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fandom%2Fget-page) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fandom/get-page", "page": "Tatooine"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
