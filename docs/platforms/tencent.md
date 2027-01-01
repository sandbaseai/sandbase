# Tencent models on SandBase · Pricing and examples

Choose a category, then open an ID for pricing, inputs and code examples.

- [Image models (22)](#image-models)
- [Video models (7)](#video-models)
- [Language models (4)](#language-models)
- [Quick start](#quick-start)

[Search Tencent in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Tencent%22) · Add keywords or filter by type and price. No API key required.

## Image models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tencent/hunyuan-3d/3.0/image-to-3d`](../models/tencent/hunyuan-3d/3.0/image-to-3d.md) | Hunyuan 3d V3 is Tencent's image-to-3D AI model. Transform photographs into production-ready 3D meshes with accurate geometry and texture… | [$0.45–$0.9 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2F3.0%2Fimage-to-3d#inspect) |
| [`tencent/hunyuan-3d/3.1/part`](../models/tencent/hunyuan-3d/3.1/part.md) | Hunyuan 3D 3.1 Part by Tencent splits an FBX 3D model into its separate parts and returns one GLB with each part as its own mesh. | [$1 per call](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2F3.1%2Fpart#inspect) |
| [`tencent/hunyuan-3d/3.1/pro/image-to-3d`](../models/tencent/hunyuan-3d/3.1/pro/image-to-3d.md) | Hunyuan 3d 3.1 Pro by Tencent - convert 2D images into 3D models with AI. Generate textured 3D assets from single photos for games, AR/VR,… | [$0.5–$0.8 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2F3.1%2Fpro%2Fimage-to-3d#inspect) |
| [`tencent/hunyuan-3d/3.1/pro/text-to-3d`](../models/tencent/hunyuan-3d/3.1/pro/text-to-3d.md) | Hunyuan 3d 3.1 Pro is Tencent's text-to-3D AI model. Turn written descriptions into textured 3D objects with realistic geometry and… | [$0.5–$0.8 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2F3.1%2Fpro%2Ftext-to-3d#inspect) |
| [`tencent/hunyuan-3d/3.1/rapid/image-to-3d`](../models/tencent/hunyuan-3d/3.1/rapid/image-to-3d.md) | Hunyuan 3D 3.1 Rapid by Tencent quickly turns a single image into a textured or geometry-only 3D model. | [$0.3–$0.5 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2F3.1%2Frapid%2Fimage-to-3d#inspect) |
| [`tencent/hunyuan-3d/3.1/rapid/text-to-3d`](../models/tencent/hunyuan-3d/3.1/rapid/text-to-3d.md) | Hunyuan 3D 3.1 Rapid by Tencent quickly generates a textured or geometry-only 3D model from a text prompt. | [$0.3–$0.5 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2F3.1%2Frapid%2Ftext-to-3d#inspect) |
| [`tencent/hunyuan-3d/3.1/smart-topology`](../models/tencent/hunyuan-3d/3.1/smart-topology.md) | Hunyuan 3D 3.1 Smart Topology by Tencent retopologizes a GLB or OBJ model into a clean triangle or quad mesh at a chosen polygon density. | [$1 per call](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2F3.1%2Fsmart-topology#inspect) |
| [`tencent/hunyuan-3d/3.6/image-to-3d`](../models/tencent/hunyuan-3d/3.6/image-to-3d.md) | Hunyuan 3D 3.6 (Hy3D 3.6) is Tencent's newest native 3D generation model. Turn a reference image, with optional extra views, into a… | [$0.6–$1.4 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2F3.6%2Fimage-to-3d#inspect) |
| [`tencent/hunyuan-3d/3.6/text-to-3d`](../models/tencent/hunyuan-3d/3.6/text-to-3d.md) | Hunyuan 3D 3.6 (Hy3D 3.6) is Tencent's newest native 3D generation model. Turn a text prompt into a detailed high-poly 3D model with PBR… | [$0.8–$2 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2F3.6%2Ftext-to-3d#inspect) |
| [`tencent/hunyuan-3d/format`](../models/tencent/hunyuan-3d/format.md) | Hunyuan 3D Format by Tencent converts an FBX or GLB model, or a zipped OBJ, to STL, USDZ, FBX, OBJ or GLB, or renders it as an MP4 or GIF… | [$0.1 per call](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2Fformat#inspect) |
| [`tencent/hunyuan-3d/motion`](../models/tencent/hunyuan-3d/motion.md) | Hunyuan 3D Motion by Tencent generates a 3D human animation from a text prompt and returns it as an FBX on a built-in humanoid rig, 1 to… | [$0.2 per call](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2Fmotion#inspect) |
| [`tencent/hunyuan-3d/rigging`](../models/tencent/hunyuan-3d/rigging.md) | Hunyuan 3D Rigging by Tencent adds a skeleton and skin weights to a human or animal model and returns a rigged FBX, optionally with a… | [$0.2 per call](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2Frigging#inspect) |
| [`tencent/hunyuan-3d/texture`](../models/tencent/hunyuan-3d/texture.md) | Hunyuan 3D Texture by Tencent paints new texture maps onto an existing OBJ or GLB model, guided by one reference image, with optional PBR… | [$0.6 per call](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2Ftexture#inspect) |
| [`tencent/hunyuan-3d/uv`](../models/tencent/hunyuan-3d/uv.md) | Hunyuan 3D UV by Tencent unwraps an existing FBX, OBJ or GLB model into a clean UV layout with well-placed seams. | [$0.2 per call](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2Fuv#inspect) |
| [`tencent/hunyuan-3d/v3/text-to-3d`](../models/tencent/hunyuan-3d/v3/text-to-3d.md) | Hunyuan 3D 3.0 by Tencent generates a textured, low-poly, or geometry-only 3D model from a text prompt. | [$0.45–$0.9 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2Fv3%2Ftext-to-3d#inspect) |
| [`tencent/hunyuan-image/3.0`](../models/tencent/hunyuan-image/3.0.md) | Hunyuan Image 3.0 is Tencent's advanced text-to-image AI model. Create photorealistic images, illustrations, and concept art from natural… | [$0.1 per call](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-image%2F3.0#inspect) |
| [`tencent/hunyuan-image/3.0/edit`](../models/tencent/hunyuan-image/3.0/edit.md) | Hunyuan Image 3.0 Edit by Tencent - AI-powered image editing, style transfer, and transformation. Edit photos with natural language… | [$0.09 per call](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-image%2F3.0%2Fedit#inspect) |
| [`tencent/miora-3d/1.2/image-to-3d`](../models/tencent/miora-3d/1.2/image-to-3d.md) | Miora 3D 1.2 by Tencent Design turns a single image into a high-quality textured or untextured 3D asset, with improved detail over the… | [$0.428571–$0.685714 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tencent%2Fmiora-3d%2F1.2%2Fimage-to-3d#inspect) |
| [`tencent/miora-3d/1.2/text-to-3d`](../models/tencent/miora-3d/1.2/text-to-3d.md) | Miora 3D 1.2 by Tencent Design turns a text prompt into a high-quality textured or untextured 3D asset. | [$0.514286–$0.771429 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tencent%2Fmiora-3d%2F1.2%2Ftext-to-3d#inspect) |
| [`tencent/miora-3d/multi-view-to-3d`](../models/tencent/miora-3d/multi-view-to-3d.md) | Miora 3D by Tencent Design reconstructs a textured or untextured 3D asset from a front image plus optional back, side, top, bottom and… | [$0.6–$0.857143 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tencent%2Fmiora-3d%2Fmulti-view-to-3d#inspect) |
| [`tencent/miora-3d/t1/image-to-3d`](../models/tencent/miora-3d/t1/image-to-3d.md) | Miora 3D T1 by Tencent Design is the fast Miora 3D model: it turns a single image into a textured or untextured 3D asset in about two… | [$0.428571–$0.6 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tencent%2Fmiora-3d%2Ft1%2Fimage-to-3d#inspect) |
| [`tencent/miora-3d/t1/text-to-3d`](../models/tencent/miora-3d/t1/text-to-3d.md) | Miora 3D T1 by Tencent Design is the fast Miora 3D model: it turns a text prompt into a textured or untextured 3D asset in about two… | [$0.514286–$0.685714 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tencent%2Fmiora-3d%2Ft1%2Ftext-to-3d#inspect) |

## Video models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tencent/hunyuan-video/1.5/text-to-video`](../models/tencent/hunyuan-video/1.5/text-to-video.md) | Hunyuan Video 1.5 Text to Video by Tencent, an open video model, generates a 5 second 720p clip from a text prompt in 16:9 or 9:16, with… | [variable (reference: $0.375)](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-video%2F1.5%2Ftext-to-video#inspect) |
| [`tencent/vega-video/1.0-lite/image-to-video`](../models/tencent/vega-video/1.0-lite/image-to-video.md) | Vega Video 1.0 Lite by Tencent Cloud WAND animates a first frame, or a first and last frame, into a 480p to 4K video of 4 to 15 seconds. | [$0.1828–$1.731 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tencent%2Fvega-video%2F1.0-lite%2Fimage-to-video#inspect) |
| [`tencent/vega-video/1.0-lite/reference-to-video`](../models/tencent/vega-video/1.0-lite/reference-to-video.md) | Vega Video 1.0 Lite by Tencent Cloud WAND creates a 480p to 4K video of 4 to 15 seconds guided by up to 9 reference images, 3 video clips… | [variable (reference: $0.2885)](https://sandbaseai.github.io/cli/?model=tencent%2Fvega-video%2F1.0-lite%2Freference-to-video#inspect) |
| [`tencent/vega-video/1.0-lite/text-to-video`](../models/tencent/vega-video/1.0-lite/text-to-video.md) | Vega Video 1.0 Lite by Tencent Cloud WAND turns a text prompt into a 480p to 4K video of 4 to 15 seconds. | [$0.1828–$1.731 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tencent%2Fvega-video%2F1.0-lite%2Ftext-to-video#inspect) |
| [`tencent/vega-video/1.0-rtc/image-to-video`](../models/tencent/vega-video/1.0-rtc/image-to-video.md) | Vega Video 1.0 RTC by Tencent Cloud WAND animates a first frame, or a first and last frame, into a 480p to 1080p video of 4 to 15 seconds. | [$0.12–$1.2 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tencent%2Fvega-video%2F1.0-rtc%2Fimage-to-video#inspect) |
| [`tencent/vega-video/1.0-rtc/reference-to-video`](../models/tencent/vega-video/1.0-rtc/reference-to-video.md) | Vega Video 1.0 RTC by Tencent Cloud WAND creates a 480p to 1080p video of 4 to 15 seconds guided by up to 9 reference images, 3 video… | [$0.12–$1.2 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tencent%2Fvega-video%2F1.0-rtc%2Freference-to-video#inspect) |
| [`tencent/vega-video/1.0-rtc/text-to-video`](../models/tencent/vega-video/1.0-rtc/text-to-video.md) | Vega Video 1.0 RTC by Tencent Cloud WAND turns a text prompt into a 480p to 1080p video of 4 to 15 seconds. | [$0.12–$1.2 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=tencent%2Fvega-video%2F1.0-rtc%2Ftext-to-video#inspect) |

## Language models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tencent/hy4`](../models/tencent/hy4.md) | Hy4 is the official release of Tencent Hunyuan's Hy4 generation, following Hy4 Preview with broad improvements, especially in agentic… | [$0.834 input / $2.501 output per 1M tokens](https://sandbaseai.github.io/cli/?model=tencent%2Fhy4#inspect) |
| [`tencent/hy4-flash`](../models/tencent/hy4-flash.md) | Hy4 flash is the cost-efficient tier of Tencent Hunyuan's Hy4 family, with roughly a quarter of the flagship's parameters for lower… | [$0.07 input / $0.281 output per 1M tokens](https://sandbaseai.github.io/cli/?model=tencent%2Fhy4-flash#inspect) |
| [`tencent/hy4-preview`](../models/tencent/hy4-preview.md) | Hy4 preview is Tencent Hunyuan's open-source preview of its Hy4 generation, a mixture-of-experts language model with 770B total and 49B… | [$0.834 input / $2.501 output per 1M tokens](https://sandbaseai.github.io/cli/?model=tencent%2Fhy4-preview#inspect) |
| [`tencent/hy4.1-flash`](../models/tencent/hy4.1-flash.md) | Hy4.1 flash is the updated cost-efficient tier of Tencent Hunyuan's Hy4 family, succeeding Hy4 flash at the same price, with open weights… | [$0.07 input / $0.281 output per 1M tokens](https://sandbaseai.github.io/cli/?model=tencent%2Fhy4.1-flash#inspect) |

## Quick start

[Preview `tencent/hunyuan-3d/3.0/image-to-3d` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tencent%2Fhunyuan-3d%2F3.0%2Fimage-to-3d) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hunyuan-3d/3.0/image-to-3d", "image": "https://static.sandbase.ai/examples/abf2367a-454d-4481-8a41-be5aeee0de10/input/dd7094c9-b163-4c93-bdc3-818d495d55aa.png"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
