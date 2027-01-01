# Mirelo models API: 2 endpoints with pricing and code examples

Call 2 Mirelo models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mirelo/sfx2.0/text-to-audio`](../models/mirelo/sfx2.0/text-to-audio.md) | Mirelo SFX 2.0 generates sound effects and ambience from a text description, up to 600 seconds long. A negative prompt keeps unwanted… | [$0.0015–$9 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=mirelo%2Fsfx2.0%2Ftext-to-audio#inspect) |
| [`mirelo/sfx2.0/video-to-audio`](../models/mirelo/sfx2.0/video-to-audio.md) | Mirelo SFX 2.0 generates a soundtrack of synchronized sound effects for a video and returns it as an audio file. It can keep or remove the… | [variable (reference: $0.15)](https://sandbaseai.github.io/cli/?model=mirelo%2Fsfx2.0%2Fvideo-to-audio#inspect) |

## Quick start

[Preview `mirelo/sfx2.0/text-to-audio` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mirelo%2Fsfx2.0%2Ftext-to-audio) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mirelo/sfx2.0/text-to-audio", "duration": 10, "negative_prompt": "music, voices", "prompt": "Heavy rain on a metal roof with distant thunder"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
