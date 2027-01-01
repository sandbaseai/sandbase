# Midjourney models API: 25 endpoints with pricing and code examples

Call 25 Midjourney models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Midjourney in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Midjourney%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`midjourney/midjourney-v7`](../models/midjourney/midjourney-v7.md) | Midjourney V7 text-to-image and image-prompt generation with native Midjourney prompt parameters. | [$0.044–$0.177 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v7#inspect) |
| [`midjourney/midjourney-v7/edit`](../models/midjourney/midjourney-v7/edit.md) | Midjourney V7 Canvas Edit places an earlier Midjourney V7 image on a canvas and repaints masked or empty areas from a prompt. | [$0.133 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v7%2Fedit#inspect) |
| [`midjourney/midjourney-v7/enhance`](../models/midjourney/midjourney-v7/enhance.md) | Midjourney V7 Enhance re-renders a Midjourney V7 Draft result at full quality. | [$0.089 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v7%2Fenhance#inspect) |
| [`midjourney/midjourney-v7/outpaint`](../models/midjourney/midjourney-v7/outpaint.md) | Midjourney V7 Outpaint zooms out from one image of an earlier Midjourney V7 prediction and fills in the surroundings. | [$0.089 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v7%2Foutpaint#inspect) |
| [`midjourney/midjourney-v7/pan`](../models/midjourney/midjourney-v7/pan.md) | Midjourney V7 Pan extends one image from an earlier Midjourney V7 prediction in a chosen direction. | [$0.089 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v7%2Fpan#inspect) |
| [`midjourney/midjourney-v7/remix`](../models/midjourney/midjourney-v7/remix.md) | Midjourney V7 Remix reinterprets one image from an earlier Midjourney V7 prediction with a new prompt. | [$0.133 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v7%2Fremix#inspect) |
| [`midjourney/midjourney-v7/remove-bg`](../models/midjourney/midjourney-v7/remove-bg.md) | Midjourney V7 Remove Background cuts out the subject of an image and returns a transparent PNG. | [$0.089 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v7%2Fremove-bg#inspect) |
| [`midjourney/midjourney-v7/retexture`](../models/midjourney/midjourney-v7/retexture.md) | Midjourney V7 Retexture changes the materials, lighting and style of any image while keeping its structure. | [$0.133 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v7%2Fretexture#inspect) |
| [`midjourney/midjourney-v7/upload-paint`](../models/midjourney/midjourney-v7/upload-paint.md) | Midjourney V7 Upload Paint repaints a masked region of an uploaded image from a prompt, and can extend it on a larger canvas. | [$0.133 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v7%2Fupload-paint#inspect) |
| [`midjourney/midjourney-v7/upscale`](../models/midjourney/midjourney-v7/upscale.md) | Midjourney V7 Upscale renders one image from an earlier Midjourney V7 prediction at higher resolution. | [$0.133 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v7%2Fupscale#inspect) |
| [`midjourney/midjourney-v7/variation`](../models/midjourney/midjourney-v7/variation.md) | Midjourney V7 Variation creates subtle or strong variations of one image from an earlier Midjourney V7 prediction. | [$0.133 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v7%2Fvariation#inspect) |
| [`midjourney/midjourney-v8.1`](../models/midjourney/midjourney-v8.1.md) | Midjourney V8.1 text-to-image generation. | [$0.089–$0.133 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v8.1#inspect) |
| [`midjourney/midjourney-v8.1/edit`](../models/midjourney/midjourney-v8.1/edit.md) | Midjourney V8.1 Canvas Edit places an earlier Midjourney V8.1 image on a canvas and repaints masked or empty areas from a prompt. | [$0.133 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v8.1%2Fedit#inspect) |
| [`midjourney/midjourney-v8.1/remix`](../models/midjourney/midjourney-v8.1/remix.md) | Midjourney V8.1 Remix reinterprets one image from an earlier Midjourney V8.1 prediction with a new prompt. | [$0.133 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v8.1%2Fremix#inspect) |
| [`midjourney/midjourney-v8.1/remove-bg`](../models/midjourney/midjourney-v8.1/remove-bg.md) | Midjourney V8.1 Remove Background cuts out the subject of an image and returns a transparent PNG. | [$0.089 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v8.1%2Fremove-bg#inspect) |
| [`midjourney/midjourney-v8.1/retexture`](../models/midjourney/midjourney-v8.1/retexture.md) | Midjourney V8.1 Retexture changes the materials, lighting and style of any image while keeping its structure. | [$0.133 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v8.1%2Fretexture#inspect) |
| [`midjourney/midjourney-v8.1/upload-paint`](../models/midjourney/midjourney-v8.1/upload-paint.md) | Midjourney V8.1 Upload Paint repaints a masked region of an uploaded image from a prompt, and can extend it on a larger canvas. | [$0.133 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v8.1%2Fupload-paint#inspect) |
| [`midjourney/midjourney-v8.1/variation`](../models/midjourney/midjourney-v8.1/variation.md) | Midjourney V8.1 Variation creates subtle or strong variations of one image from an earlier Midjourney V8.1 prediction. | [$0.133 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v8.1%2Fvariation#inspect) |
| [`midjourney/midjourney-v8.2`](../models/midjourney/midjourney-v8.2.md) | Midjourney V8.2 text-to-image and image-prompt generation with native Midjourney prompt parameters. | [$0.089–$0.133 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v8.2#inspect) |
| [`midjourney/midjourney-v8.2/edit`](../models/midjourney/midjourney-v8.2/edit.md) | Midjourney V8.2 Canvas Edit places an earlier Midjourney V8.2 image on a canvas and repaints masked or empty areas from a prompt. | [$0.133 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v8.2%2Fedit#inspect) |
| [`midjourney/midjourney-v8.2/remix`](../models/midjourney/midjourney-v8.2/remix.md) | Midjourney V8.2 Remix reinterprets one image from an earlier Midjourney V8.2 prediction with a new prompt. | [$0.133 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v8.2%2Fremix#inspect) |
| [`midjourney/midjourney-v8.2/remove-bg`](../models/midjourney/midjourney-v8.2/remove-bg.md) | Midjourney V8.2 Remove Background cuts out the subject of an image and returns a transparent PNG. | [$0.089 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v8.2%2Fremove-bg#inspect) |
| [`midjourney/midjourney-v8.2/retexture`](../models/midjourney/midjourney-v8.2/retexture.md) | Midjourney V8.2 Retexture changes the materials, lighting and style of any image while keeping its structure. | [$0.133 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v8.2%2Fretexture#inspect) |
| [`midjourney/midjourney-v8.2/upload-paint`](../models/midjourney/midjourney-v8.2/upload-paint.md) | Midjourney V8.2 Upload Paint repaints a masked region of an uploaded image from a prompt, and can extend it on a larger canvas. | [$0.133 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v8.2%2Fupload-paint#inspect) |
| [`midjourney/midjourney-v8.2/variation`](../models/midjourney/midjourney-v8.2/variation.md) | Midjourney V8.2 Variation creates subtle or strong variations of one image from an earlier Midjourney V8.2 prediction. | [$0.133 per run](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v8.2%2Fvariation#inspect) |

## Quick start

[Preview `midjourney/midjourney-v7` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=midjourney%2Fmidjourney-v7) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "midjourney/midjourney-v7", "prompt": "Isometric miniature diorama of a tiny French bakery with croissants in the window, tilt-shift, soft pastel colours --ar 16:9", "speed": "turbo"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
