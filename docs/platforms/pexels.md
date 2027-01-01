# Pexels API: 1 endpoints with pricing and code examples

Call 1 Pexels endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`pexels/search-photos`](../models/pexels/search-photos.md) | Search Pexels for free stock photos by keyword. Returns image URLs in several sizes, dimensions, alt text, the photographer's name and… | [variable (reference: $0.0066)](https://sandbaseai.github.io/cli/?model=pexels%2Fsearch-photos#inspect) |

## Quick start

[Preview `pexels/search-photos` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=pexels%2Fsearch-photos) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pexels/search-photos", "query": "coffee"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
