# ChatGPT API: 1 endpoints with pricing and code examples

Call 1 ChatGPT endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`chatgpt/search`](../models/chatgpt/search.md) | Ask ChatGPT a web-grounded question and receive an answer with source citations. ChatGPT composes each answer per request, so the same… | [variable (reference: $0.0018)](https://sandbaseai.github.io/cli/?model=chatgpt%2Fsearch#inspect) |

## Quick start

[Preview `chatgpt/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=chatgpt%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "chatgpt/search", "prompt": "What are the best practices for home composting?"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
