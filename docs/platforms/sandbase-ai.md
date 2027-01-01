# sandbase-ai models on SandBase · Pricing and examples

Choose a category, then open an ID for pricing, inputs and code examples.

- [Image models (1)](#image-models)
- [Audio models (2)](#audio-models)
- [Quick start](#quick-start)

## Image models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sandbase-ai/cat-vton`](../models/sandbase-ai/cat-vton.md) | CatVTON is a virtual try-on model. It dresses the person in a photo with a garment from a second image, with controls for the covered body… | [$0.00125 per call](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fcat-vton#inspect) |

## Audio models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sandbase-ai/index-tts-2`](../models/sandbase-ai/index-tts-2.md) | Index TTS 2.0 from bilibili's IndexTeam speaks text in the voice of a reference recording (zero-shot cloning) and controls emotion… | [variable (reference: $0.02)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Findex-tts-2#inspect) |
| [`sandbase-ai/orpheus-tts`](../models/sandbase-ai/orpheus-tts.md) | Orpheus TTS is a Llama-based English speech model that reads text with human-like intonation in eight voices and renders inline emotive… | [$0.0034 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Forpheus-tts#inspect) |

## Quick start

[Preview `sandbase-ai/cat-vton` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sandbase-ai%2Fcat-vton) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/cat-vton", "human_image_url": "https://static.sandbase.ai/examples/bfl/flux-2/virtual-tryon/input_images_0.png", "garment_image_url": "https://static.sandbase.ai/examples/bfl/flux-2/virtual-tryon/input_images_1.png"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
