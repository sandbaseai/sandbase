# JLCPCB API: 4 endpoints with pricing and code examples

Call 4 JLCPCB endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`jlcpcb/get-part`](../models/jlcpcb/get-part.md) | After search_parts, or when the caller already has a C-number, MPN or a JLCPCB part URL. | about $0.01 per call |
| [`jlcpcb/list-categories`](../models/jlcpcb/list-categories.md) | Discover category names and ids before a category search. | about $0.01 per call |
| [`jlcpcb/search-parts`](../models/jlcpcb/search-parts.md) | Find candidate parts for a keyword, part number or category; page through a category; then call get_part with a returned component_code… | about $0.01 per call |
| [`jlcpcb/suggest-parts`](../models/jlcpcb/suggest-parts.md) | Expand a partial part number or keyword before a search. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jlcpcb/get-part"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
