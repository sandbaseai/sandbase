# ClarityAI models on SandBase · Pricing and examples

Choose a category, then open an ID for pricing, inputs and code examples.

- [Image models (1)](#image-models)
- [Video models (1)](#video-models)
- [Quick start](#quick-start)

## Image models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`clarity-ai/clarity-upscaler`](../models/clarity-ai/clarity-upscaler.md) | Clarity Upscaler by ClarityAI - AI-powered image editing, style transfer, and transformation. Edit photos with natural language… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=clarity-ai%2Fclarity-upscaler#inspect) |

## Video models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`clarityai/crystal-video-upscaler`](../models/clarityai/crystal-video-upscaler.md) | Crystal Video Upscaler by ClarityAI enlarges an input video by a chosen scale factor (default 2×), as long as the upscaled result stays… | [variable (reference: $1.037)](https://sandbaseai.github.io/cli/?model=clarityai%2Fcrystal-video-upscaler#inspect) |

## Quick start

[Preview `clarity-ai/clarity-upscaler` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=clarity-ai%2Fclarity-upscaler) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clarity-ai/clarity-upscaler", "creativity": 0.2, "image": "https://static.sandbase.ai/examples/df9f57c7-f355-4956-8234-66814b391d82/input/32c81b8d-c107-4f98-a1b8-8d8af8bee862.jpg", "prompt": "detailed lunar surface, crisp crater rims, clean shadows, astrophotography", "resemblance": 0.85, "upscale_factor": 2}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
