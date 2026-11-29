# CassetteAI models API: 2 endpoints with pricing and code examples

Call 2 CassetteAI models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`cassetteai/music-generator`](../models/cassetteai/music-generator.md) | CassetteAI Music Generator creates instrumental music from a text prompt as 44.1 kHz stereo audio, from 10 seconds to 3 minutes long. A… | from $0.003333 to $0.06 per run, depending on parameters |
| [`cassetteai/sound-effects-generator`](../models/cassetteai/sound-effects-generator.md) | CassetteAI Sound Effects Generator creates realistic sound effects from a text prompt, up to 30 seconds long, in about a second. | $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cassetteai/music-generator", "duration": 30, "prompt": "Smooth chill hip-hop beat with mellow piano melodies, deep bass, and soft drums, perfect for a night drive. Key: D Minor, Tempo: 90 BPM."}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
