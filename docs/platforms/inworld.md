# Inworld models API: 1 endpoints with pricing and code examples

Call 1 Inworld models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`inworld/tts-1.5-max`](../models/inworld/tts-1.5-max.md) | Inworld TTS 1.5 Max converts text into natural, expressive speech with 113 preset voices across 15 languages, including English, Chinese,… | from $0.00273 per run, depending on parameters |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "inworld/tts-1.5-max", "text": "Hello! This is a demo of Inworld's TTS."}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
