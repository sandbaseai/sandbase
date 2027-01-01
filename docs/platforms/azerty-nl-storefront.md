# Azerty.nl storefront API: 1 endpoints with pricing and code examples

Call 1 Azerty.nl storefront endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`azerty-nl/search`](../models/azerty-nl/search.md) | Find IT hardware and electronics on Azerty using a search query and page number. Get product listings with matching titles, brands, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=azerty-nl%2Fsearch#inspect) |

## Quick start

[Preview `azerty-nl/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=azerty-nl%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "azerty-nl/search", "query": "samsung 990 pro"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
