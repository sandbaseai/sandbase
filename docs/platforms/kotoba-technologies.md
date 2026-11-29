# Kotoba Technologies models API: 1 endpoints with pricing and code examples

Call 1 Kotoba Technologies models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`kotoba/stt/1.0`](../models/kotoba/stt/1.0.md) | Kotoba STT 1.0 transcribes short recordings of up to 2 minutes, tuned for Japanese and other East Asian languages. It can return word… | about $0.004167 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kotoba/stt/1.0", "audio": "https://static.sandbase.ai/examples/elevenlabs/scribe-v2/input_audio_0.mp3", "language": "ja"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
