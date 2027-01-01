# IP Australia API: 3 endpoints with pricing and code examples

Call 3 IP Australia endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`search-ipaustralia-gov-au/get-trademark`](../models/search-ipaustralia-gov-au/get-trademark.md) | After a search returned a trade mark number, or with a pasted /trademarks/search/view/{number} URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=search-ipaustralia-gov-au%2Fget-trademark#inspect) |
| [`search-ipaustralia-gov-au/search-trademarks`](../models/search-ipaustralia-gov-au/search-trademarks.md) | Start here with a word, brand, owner name or trade mark number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=search-ipaustralia-gov-au%2Fsearch-trademarks#inspect) |
| [`search-ipaustralia-gov-au/search-trademarks-advanced`](../models/search-ipaustralia-gov-au/search-trademarks-advanced.md) | When the search needs filters beyond a free-text term. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=search-ipaustralia-gov-au%2Fsearch-trademarks-advanced#inspect) |

## Quick start

[Preview `search-ipaustralia-gov-au/get-trademark` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=search-ipaustralia-gov-au%2Fget-trademark) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "search-ipaustralia-gov-au/get-trademark", "number": "938278"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
