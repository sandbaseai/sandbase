# Cohere models API: 1 endpoints with pricing and code examples

Call 1 Cohere models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`cohere/transcribe`](../models/cohere/transcribe.md) | Cohere Transcribe converts recorded speech in 14 languages into accurate text with optional punctuation and capitalization. It is built… | about $0.004167 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cohere/transcribe", "audio": "https://static.sandbase.ai/examples/elevenlabs/scribe-v2/input_audio_0.mp3"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
