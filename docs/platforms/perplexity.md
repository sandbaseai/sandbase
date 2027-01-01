# Perplexity API: 1 endpoints with pricing and code examples

Call 1 Perplexity endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`perplexity/search`](../models/perplexity/search.md) | Ask Perplexity a web-grounded question and receive an answer with source citations. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=perplexity%2Fsearch#inspect) |

## Quick start

[Preview `perplexity/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=perplexity%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "perplexity/search", "prompt": "What are the best practices for home composting?"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
