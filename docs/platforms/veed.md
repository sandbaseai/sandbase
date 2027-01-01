# VEED models on SandBase · Pricing and examples

Choose a category, then open an ID for pricing, inputs and code examples.

- [Audio models (1)](#audio-models)
- [Video models (4)](#video-models)
- [Quick start](#quick-start)

## Audio models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`veed/clean-audio`](../models/veed/clean-audio.md) | VEED Clean Audio turns noisy speech recordings of up to 30 minutes into studio-quality 48 kHz voice with loudness normalization. It… | [variable (reference: $0.0125)](https://sandbaseai.github.io/cli/?model=veed%2Fclean-audio#inspect) |

## Video models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`veed/fabric/2.0`](../models/veed/fabric/2.0.md) | VEED Fabric 2.0 turns one portrait, presenter or character image and an audio recording into a lip-synced talking video up to five minutes… | [variable (reference: $36)](https://sandbaseai.github.io/cli/?model=veed%2Ffabric%2F2.0#inspect) |
| [`veed/lipsync/2.0`](../models/veed/lipsync/2.0.md) | VEED Lipsync 2.0 makes the person in a video articulate a new audio track. | [variable (reference: $0.35)](https://sandbaseai.github.io/cli/?model=veed%2Flipsync%2F2.0#inspect) |
| [`veed/reframe`](../models/veed/reframe.md) | VEED Reframe turns a landscape, square or 4:5 talking video into a 9:16 vertical video that follows the active speaker by voice, with… | [variable (reference: $5)](https://sandbaseai.github.io/cli/?model=veed%2Freframe#inspect) |
| [`veed/subtitles`](../models/veed/subtitles.md) | Subtitles is VEED's video-to-video AI model. Transform, enhance, and edit video content using text prompts - from style changes to object… | [variable (reference: $0.1)](https://sandbaseai.github.io/cli/?model=veed%2Fsubtitles#inspect) |

## Quick start

[Preview `veed/clean-audio` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=veed%2Fclean-audio) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "veed/clean-audio", "audio": "https://static.sandbase.ai/examples/da4e8ed5-e2e4-4fd7-974a-6a9f7a4b77ba/input/ddc7ed57-efbf-4f93-8da9-2a51e2973294.m4a"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
