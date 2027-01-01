# TypeSafe models API: 3 endpoints with pricing and code examples

Call 3 TypeSafe models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`typesafe/jev-1.13`](../models/typesafe/jev-1.13.md) | Jev 1.13 is a version of Jev, TypeSafe AI's flagship and first public System One model, which makes structured decisions for software… | [$0.042 input / $0 output per 1M tokens](https://sandbaseai.github.io/cli/?model=typesafe%2Fjev-1.13#inspect) |
| [`typesafe/jev-1.14`](../models/typesafe/jev-1.14.md) | Jev 1.14 is the latest version of Jev, TypeSafe AI's flagship and first public System One model, which makes structured decisions for… | [$0.042 input / $0 output per 1M tokens](https://sandbaseai.github.io/cli/?model=typesafe%2Fjev-1.14#inspect) |
| [`typesafe/jev-1.16`](../models/typesafe/jev-1.16.md) | Jev 1.16 is the latest version of Jev, TypeSafe AI's flagship System One model, which makes structured decisions for software instead of… | [$0.042 input / $0 output per 1M tokens](https://sandbaseai.github.io/cli/?model=typesafe%2Fjev-1.16#inspect) |

## Quick start

[Preview `typesafe/jev-1.13` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=typesafe%2Fjev-1.13) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "typesafe/jev-1.13", "messages": [{"role": "user", "content": "Hello"}]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
