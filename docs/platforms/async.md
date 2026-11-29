# Async models API: 1 endpoints with pricing and code examples

Call 1 Async models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`async/tts-pro/1.0`](../models/async/tts-pro/1.0.md) | Async TTS Pro 1.0 generates professional voiceovers from text with 100 preset voices and text-based control over pauses, emphasis, and… | from $0.00055 per run, depending on parameters |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "async/tts-pro/1.0", "text": "Hello, welcome to Async! This is a text to speech demo."}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
