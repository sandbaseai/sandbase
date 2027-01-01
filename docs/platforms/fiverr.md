# Fiverr API: 1 endpoints with pricing and code examples

Call 1 Fiverr endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fiverr/search`](../models/fiverr/search.md) | Retrieve Fiverr gig listings from search or category URLs. Returns gig details including titles, pricing, delivery durations, and seller… | [variable (reference: $0.036)](https://sandbaseai.github.io/cli/?model=fiverr%2Fsearch#inspect) |

## Quick start

[Preview `fiverr/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fiverr%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiverr/search", "url": "https://www.fiverr.com/search/gigs?query=logo%20design"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
