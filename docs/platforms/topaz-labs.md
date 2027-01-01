# Topaz Labs models on SandBase · Pricing and examples

Choose a category, then open an ID for pricing, inputs and code examples.

- [Video models (2)](#video-models)
- [Image models (1)](#image-models)
- [Quick start](#quick-start)

## Video models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`topaz/bit-depth/video`](../models/topaz/bit-depth/video.md) | Topaz Bit Depth converts 8-bit SDR video to 10-bit with Topaz Labs Hyperion 3, removing banding in gradients while keeping the source… | [variable (reference: $1.2)](https://sandbaseai.github.io/cli/?model=topaz%2Fbit-depth%2Fvideo#inspect) |
| [`topaz/upscale/video`](../models/topaz/upscale/video.md) | Topaz Video Upscale enlarges a video 1× to 4× and cleans it up with adjustable noise, halo and compression-artifact reduction, detail… | [variable (reference: $0.1)](https://sandbaseai.github.io/cli/?model=topaz%2Fupscale%2Fvideo#inspect) |

## Image models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`topaz/upscale/image`](../models/topaz/upscale/image.md) | Upscale Image is Topaz Labs's intelligent image editing model. Transform, retouch, and reimagine existing images using text prompts - from… | [variable (reference: $0.08)](https://sandbaseai.github.io/cli/?model=topaz%2Fupscale%2Fimage#inspect) |

## Quick start

[Preview `topaz/bit-depth/video` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=topaz%2Fbit-depth%2Fvideo) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "topaz/bit-depth/video", "video": "https://static.sandbase.ai/examples/2a5634e3-35a1-4d60-93f3-10a975202d51/input/34aed2d8-6513-4604-8bb7-e5d3ce1bbebf.mp4"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
