# Barnes & Noble API: 1 endpoints with pricing and code examples

Call 1 Barnes & Noble endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`barnes-and-noble/search`](../models/barnes-and-noble/search.md) | Search Barnes & Noble for books, eBooks, media, and toys using keywords, titles, authors, or ISBNs. Returns item details including… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=barnes-and-noble%2Fsearch#inspect) |

## Quick start

[Preview `barnes-and-noble/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=barnes-and-noble%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "barnes-and-noble/search", "q": "agatha christie"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
