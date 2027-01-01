# Advance Auto Parts API: 1 endpoints with pricing and code examples

Call 1 Advance Auto Parts endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`advance-auto-parts/search`](../models/advance-auto-parts/search.md) | Search Advance Auto Parts catalog listings by keyword, part number, or vehicle specification, returning pricing, stock availability, and… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=advance-auto-parts%2Fsearch#inspect) |

## Quick start

[Preview `advance-auto-parts/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=advance-auto-parts%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "advance-auto-parts/search", "q": "Mobil 1"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
