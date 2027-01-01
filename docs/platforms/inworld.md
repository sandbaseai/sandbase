# Inworld models API: 1 endpoints with pricing and code examples

Call 1 Inworld models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`inworld/tts-1.5-max`](../models/inworld/tts-1.5-max.md) | Inworld TTS 1.5 Max converts text into natural, expressive speech with 113 preset voices across 15 languages, including English, Chinese,… | [$0.00039 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=inworld%2Ftts-1.5-max#inspect) |

## Quick start

[Preview `inworld/tts-1.5-max` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=inworld%2Ftts-1.5-max) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "inworld/tts-1.5-max", "text": "Hello! This is a demo of Inworld'"'"'s TTS."}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
