# sandbase-ai models API: 3 endpoints with pricing and code examples

Call 3 sandbase-ai models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`sandbase-ai/cat-vton`](../models/sandbase-ai/cat-vton.md) | CatVTON is a virtual try-on model. It dresses the person in a photo with a garment from a second image, with controls for the covered body… | $0.00125 per call |
| [`sandbase-ai/index-tts-2`](../models/sandbase-ai/index-tts-2.md) | Index TTS 2.0 from bilibili's IndexTeam speaks text in the voice of a reference recording (zero-shot cloning) and controls emotion… | about $0.02 per call |
| [`sandbase-ai/orpheus-tts`](../models/sandbase-ai/orpheus-tts.md) | Orpheus TTS is a Llama-based English speech model that reads text with human-like intonation in eight voices and renders inline emotive… | from $0.0034 per run, depending on parameters |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/cat-vton"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
