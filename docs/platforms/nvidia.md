# NVIDIA models API: 1 endpoints with pricing and code examples

Call 1 NVIDIA models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`nvidia/nemotron-3-nano-omni/audio`](../models/nvidia/nemotron-3-nano-omni/audio.md) | Nemotron 3 Nano Omni Audio by NVIDIA listens to up to 50 minutes of audio and answers an English prompt about it in text, for… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nvidia/nemotron-3-nano-omni/audio", "audio": "https://storage.googleapis.com/falserverless/example_inputs/nemotron-3-nano-omni/audio_in.mp3", "prompt": "Transcribe this audio, then summarize it in three bullet points."}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
