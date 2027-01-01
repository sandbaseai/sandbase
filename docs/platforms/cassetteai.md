# CassetteAI models API: 2 endpoints with pricing and code examples

Call 2 CassetteAI models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cassetteai/music-generator`](../models/cassetteai/music-generator.md) | CassetteAI Music Generator creates instrumental music from a text prompt as 44.1 kHz stereo audio, from 10 seconds to 3 minutes long. A… | [$0.003333–$0.06 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=cassetteai%2Fmusic-generator#inspect) |
| [`cassetteai/sound-effects-generator`](../models/cassetteai/sound-effects-generator.md) | CassetteAI Sound Effects Generator creates realistic sound effects from a text prompt, up to 30 seconds long, in about a second. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=cassetteai%2Fsound-effects-generator#inspect) |

## Quick start

[Preview `cassetteai/music-generator` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cassetteai%2Fmusic-generator) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cassetteai/music-generator", "duration": 30, "prompt": "Smooth chill hip-hop beat with mellow piano melodies, deep bass, and soft drums, perfect for a night drive. Key: D Minor, Tempo: 90 BPM."}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
