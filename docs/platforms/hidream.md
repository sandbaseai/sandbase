# HiDream models API: 1 endpoints with pricing and code examples

Call 1 HiDream models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hidream-ai/hidream-o1/dev`](../models/hidream-ai/hidream-o1/dev.md) | Hidream O1 Dev by hidream-ai - generate stunning images from text prompts with state-of-the-art AI. Supports multiple aspect ratios,… | [$0.02 per call](https://sandbaseai.github.io/cli/?model=hidream-ai%2Fhidream-o1%2Fdev#inspect) |

## Quick start

[Preview `hidream-ai/hidream-o1/dev` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hidream-ai%2Fhidream-o1%2Fdev) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hidream-ai/hidream-o1/dev", "prompt": "A cinematic product photo of a ceramic mug on a marble counter, soft window light, shallow depth of field."}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
