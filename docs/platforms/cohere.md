# Cohere models API: 1 endpoints with pricing and code examples

Call 1 Cohere models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cohere/transcribe`](../models/cohere/transcribe.md) | Cohere Transcribe converts recorded speech in 14 languages into accurate text with optional punctuation and capitalization. It is built… | [variable (reference: $0.004167)](https://sandbaseai.github.io/cli/?model=cohere%2Ftranscribe#inspect) |

## Quick start

[Preview `cohere/transcribe` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cohere%2Ftranscribe) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cohere/transcribe", "audio": "https://static.sandbase.ai/examples/8f2fae53-004d-40a6-bda5-b3b63cef537d/input/78a3ce1d-29f7-4c60-a516-e8bd9dba5d02.mp3"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
