# Async models API: 1 endpoints with pricing and code examples

Call 1 Async models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`async/tts-pro/1.0`](../models/async/tts-pro/1.0.md) | Async TTS Pro 1.0 generates professional voiceovers from text with 100 preset voices and text-based control over pauses, emphasis, and… | [$0.00055 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=async%2Ftts-pro%2F1.0#inspect) |

## Quick start

[Preview `async/tts-pro/1.0` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=async%2Ftts-pro%2F1.0) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "async/tts-pro/1.0", "text": "Hello, welcome to Async! This is a text to speech demo."}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
