# stability-ai models API: 2 endpoints with pricing and code examples

Call 2 stability-ai models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`stability-ai/stable-audio/3/medium/text-to-audio`](../models/stability-ai/stable-audio/3/medium/text-to-audio.md) | Stable Audio 3 Medium by Stability AI generates music, ambience and sound design up to about 6 minutes from a text prompt. | [$0.0376 per call](https://sandbaseai.github.io/cli/?model=stability-ai%2Fstable-audio%2F3%2Fmedium%2Ftext-to-audio#inspect) |
| [`stability-ai/stable-audio/3/small/music/text-to-audio`](../models/stability-ai/stable-audio/3/small/music/text-to-audio.md) | Stable Audio 3 Small Music by Stability AI is a fast, low-cost music generator producing tracks up to 2 minutes from a text prompt. | [$0.0217 per call](https://sandbaseai.github.io/cli/?model=stability-ai%2Fstable-audio%2F3%2Fsmall%2Fmusic%2Ftext-to-audio#inspect) |

## Quick start

[Preview `stability-ai/stable-audio/3/medium/text-to-audio` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=stability-ai%2Fstable-audio%2F3%2Fmedium%2Ftext-to-audio) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stability-ai/stable-audio/3/medium/text-to-audio", "duration": 10, "prompt": "calm lo-fi piano loop"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
