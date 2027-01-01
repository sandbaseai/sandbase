# JLCPCB API: 4 endpoints with pricing and code examples

Call 4 JLCPCB endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`jlcpcb/get-part`](../models/jlcpcb/get-part.md) | After search_parts, or when the caller already has a C-number, MPN or a JLCPCB part URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jlcpcb%2Fget-part#inspect) |
| [`jlcpcb/list-categories`](../models/jlcpcb/list-categories.md) | Discover category names and ids before a category search. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jlcpcb%2Flist-categories#inspect) |
| [`jlcpcb/search-parts`](../models/jlcpcb/search-parts.md) | Find candidate parts for a keyword, part number or category; page through a category; then call get_part with a returned component_code… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jlcpcb%2Fsearch-parts#inspect) |
| [`jlcpcb/suggest-parts`](../models/jlcpcb/suggest-parts.md) | Expand a partial part number or keyword before a search. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jlcpcb%2Fsuggest-parts#inspect) |

## Quick start

[Preview `jlcpcb/get-part` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=jlcpcb%2Fget-part) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jlcpcb/get-part", "component_code": "C1525"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
