# BFL models on SandBase · Pricing and examples

Choose a category, then open an ID for pricing, inputs and code examples.

- [Image models (12)](#image-models)
- [Video models (2)](#video-models)
- [Quick start](#quick-start)

## Image models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bfl/flux-1/schnell`](../models/bfl/flux-1/schnell.md) | Flux 1 Schnell by BFL - generate stunning images from text prompts with state-of-the-art AI. Supports multiple aspect ratios, styles, and… | [$0.003 per call](https://sandbaseai.github.io/cli/?model=bfl%2Fflux-1%2Fschnell#inspect) |
| [`bfl/flux-2/dev`](../models/bfl/flux-2/dev.md) | Flux 2 Dev by BFL - generate stunning images from text prompts with state-of-the-art AI. Supports multiple aspect ratios, styles, and… | [$0.012 per call](https://sandbaseai.github.io/cli/?model=bfl%2Fflux-2%2Fdev#inspect) |
| [`bfl/flux-2/dev/edit`](../models/bfl/flux-2/dev/edit.md) | Flux 2 Dev Edit is BFL's intelligent image editing model. Transform, retouch, and reimagine existing images using text prompts - from… | [$0.024 per call](https://sandbaseai.github.io/cli/?model=bfl%2Fflux-2%2Fdev%2Fedit#inspect) |
| [`bfl/flux-2/klein/4b`](../models/bfl/flux-2/klein/4b.md) | Flux 2 Klein 4b is BFL's advanced text-to-image AI model. Create photorealistic images, illustrations, and concept art from natural… | [$0.008 per call](https://sandbaseai.github.io/cli/?model=bfl%2Fflux-2%2Fklein%2F4b#inspect) |
| [`bfl/flux-2/klein/4b/edit`](../models/bfl/flux-2/klein/4b/edit.md) | Flux 2 Klein 4b by BFL - AI-powered image editing, style transfer, and transformation. Edit photos with natural language instructions,… | [$0.02 per call](https://sandbaseai.github.io/cli/?model=bfl%2Fflux-2%2Fklein%2F4b%2Fedit#inspect) |
| [`bfl/flux-2/pro`](../models/bfl/flux-2/pro.md) | Flux 2 Pro by BFL - generate stunning images from text prompts with state-of-the-art AI. Supports multiple aspect ratios, styles, and… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=bfl%2Fflux-2%2Fpro#inspect) |
| [`bfl/flux-3.1/edit`](../models/bfl/flux-3.1/edit.md) | FLUX 3.1 by Black Forest Labs edits up to 10 reference images from a text instruction, with optional bounding boxes for layout control, at… | [$0.03–$0.28 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=bfl%2Fflux-3.1%2Fedit#inspect) |
| [`bfl/flux-3.1/fast/edit`](../models/bfl/flux-3.1/fast/edit.md) | FLUX 3.1 Fast by Black Forest Labs edits up to 10 reference images from a text instruction, with optional bounding boxes for layout… | [$0.015–$0.11 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=bfl%2Fflux-3.1%2Ffast%2Fedit#inspect) |
| [`bfl/flux-3.1/fast/text-to-image`](../models/bfl/flux-3.1/fast/text-to-image.md) | FLUX 3.1 Fast by Black Forest Labs generates images from a text prompt, with optional bounding boxes for layout control, at 1K to 4K… | [$0.015–$0.11 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=bfl%2Fflux-3.1%2Ffast%2Ftext-to-image#inspect) |
| [`bfl/flux-3.1/text-to-image`](../models/bfl/flux-3.1/text-to-image.md) | FLUX 3.1 by Black Forest Labs generates images from a text prompt, with optional bounding boxes for layout control, at 1K to 4K resolution… | [$0.03–$0.28 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=bfl%2Fflux-3.1%2Ftext-to-image#inspect) |
| [`bfl/flux-3/edit`](../models/bfl/flux-3/edit.md) | FLUX 3 by Black Forest Labs edits up to 10 reference images from a text instruction, with strong prompt adherence and typography at 512px… | [$0.041–$0.607 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=bfl%2Fflux-3%2Fedit#inspect) |
| [`bfl/flux-3/text-to-image`](../models/bfl/flux-3/text-to-image.md) | FLUX 3 by Black Forest Labs generates images from a text prompt, with strong prompt adherence and typography at 512px to 4K resolution… | [$0.041–$0.607 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=bfl%2Fflux-3%2Ftext-to-image#inspect) |

## Video models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bfl/flux-3/image-to-video`](../models/bfl/flux-3/image-to-video.md) | Flux 3 Image to Video by BFL animates a first-frame image into a 5 to 20 second clip from a text prompt, at 720p or 1080p in 7 aspect… | [$0.85–$2.9 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=bfl%2Fflux-3%2Fimage-to-video#inspect) |
| [`bfl/flux-3/text-to-video`](../models/bfl/flux-3/text-to-video.md) | Flux 3 by BFL - generate cinematic videos from text descriptions with AI. Create high-quality video content with natural motion, camera… | [$0.85–$2.9 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=bfl%2Fflux-3%2Ftext-to-video#inspect) |

## Quick start

[Preview `bfl/flux-1/schnell` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bfl%2Fflux-1%2Fschnell) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bfl/flux-1/schnell", "prompt": "Extreme close-up of a single tiger eye, direct frontal view. Detailed iris and pupil. Sharp focus on eye texture and color. Natural lighting to capture authentic eye shine and depth. The word \"FLUX\" is painted over it in big, white brush strokes with visible texture."}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
