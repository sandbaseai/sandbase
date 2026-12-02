# Tencent models API: 31 endpoints with pricing and code examples

Call 31 Tencent models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`tencent/hunyuan-3d/3.0/image-to-3d`](../models/tencent/hunyuan-3d/3.0/image-to-3d.md) | Hunyuan 3d V3 is Tencent's image-to-3D AI model. Transform photographs into production-ready 3D meshes with accurate geometry and texture… | from $0.45 to $0.9 per run, depending on parameters |
| [`tencent/hunyuan-3d/3.1/part`](../models/tencent/hunyuan-3d/3.1/part.md) | Hunyuan 3D 3.1 Part by Tencent splits an FBX 3D model into its separate parts and returns one FBX file per part. | $0.45 per call |
| [`tencent/hunyuan-3d/3.1/pro/image-to-3d`](../models/tencent/hunyuan-3d/3.1/pro/image-to-3d.md) | Hunyuan 3d 3.1 Pro by Tencent - convert 2D images into 3D models with AI. Generate textured 3D assets from single photos for games, AR/VR,… | from $0.525 to $0.675 per run, depending on parameters |
| [`tencent/hunyuan-3d/3.1/pro/text-to-3d`](../models/tencent/hunyuan-3d/3.1/pro/text-to-3d.md) | Hunyuan 3d 3.1 Pro is Tencent's text-to-3D AI model. Turn written descriptions into textured 3D objects with realistic geometry and… | from $0.525 to $0.675 per run, depending on parameters |
| [`tencent/hunyuan-3d/3.1/rapid/image-to-3d`](../models/tencent/hunyuan-3d/3.1/rapid/image-to-3d.md) | Hunyuan 3D 3.1 Rapid by Tencent quickly turns a single image into a textured or geometry-only 3D model. | from $0.27 to $0.375 per run, depending on parameters |
| [`tencent/hunyuan-3d/3.1/rapid/text-to-3d`](../models/tencent/hunyuan-3d/3.1/rapid/text-to-3d.md) | Hunyuan 3D 3.1 Rapid by Tencent quickly generates a textured or geometry-only 3D model from a text prompt. | from $0.27 to $0.375 per run, depending on parameters |
| [`tencent/hunyuan-3d/3.1/smart-topology`](../models/tencent/hunyuan-3d/3.1/smart-topology.md) | Hunyuan 3D 3.1 Smart Topology by Tencent retopologizes a GLB or OBJ model into a clean triangle or quad mesh at a chosen polygon density. | $0.75 per call |
| [`tencent/hunyuan-3d/3.6/image-to-3d`](../models/tencent/hunyuan-3d/3.6/image-to-3d.md) | Hunyuan 3D 3.6 (Hy3D 3.6) is Tencent's newest native 3D generation model. Turn a reference image, with optional extra views, into a… | from $0.6 to $1.4 per run, depending on parameters |
| [`tencent/hunyuan-3d/3.6/text-to-3d`](../models/tencent/hunyuan-3d/3.6/text-to-3d.md) | Hunyuan 3D 3.6 (Hy3D 3.6) is Tencent's newest native 3D generation model. Turn a text prompt into a detailed high-poly 3D model with PBR… | from $0.8 to $2 per run, depending on parameters |
| [`tencent/hunyuan-3d/format`](../models/tencent/hunyuan-3d/format.md) | Hunyuan 3D Format by Tencent converts an FBX or GLB model, or a zipped OBJ, to STL, USDZ, FBX, OBJ or GLB, or renders it as an MP4 or GIF… | $0.1 per call |
| [`tencent/hunyuan-3d/rigging`](../models/tencent/hunyuan-3d/rigging.md) | Hunyuan 3D Rigging by Tencent adds a skeleton and skin weights to a human or animal model and returns a rigged FBX, optionally with a… | $0.2 per call |
| [`tencent/hunyuan-3d/texture`](../models/tencent/hunyuan-3d/texture.md) | Hunyuan 3D Texture by Tencent paints new texture maps onto an existing OBJ or GLB model, guided by one reference image, with optional PBR… | $0.6 per call |
| [`tencent/hunyuan-3d/v2`](../models/tencent/hunyuan-3d/v2.md) | Hunyuan3D 2.0 by Tencent generates a 3D mesh from a single image, as a white mesh or with textures. | from $0.16 to $0.48 per run, depending on parameters |
| [`tencent/hunyuan-3d/v2/mini`](../models/tencent/hunyuan-3d/v2/mini.md) | Hunyuan3D 2.0 Mini by Tencent, a smaller and cheaper version of Hunyuan3D 2.0, generates a 3D mesh from a single image, as a white mesh or… | from $0.1 to $0.3 per run, depending on parameters |
| [`tencent/hunyuan-3d/v2/mini-turbo`](../models/tencent/hunyuan-3d/v2/mini-turbo.md) | Hunyuan3D 2.0 Mini Turbo by Tencent, the fast variant of Hunyuan3D 2.0 Mini, generates a 3D mesh from a single image, as a white mesh or… | from $0.08 to $0.24 per run, depending on parameters |
| [`tencent/hunyuan-3d/v2/multi-view`](../models/tencent/hunyuan-3d/v2/multi-view.md) | Hunyuan3D 2.0 Multi-View by Tencent generates a 3D mesh from front, back, and left view images, as a white mesh or with textures. | from $0.16 to $0.48 per run, depending on parameters |
| [`tencent/hunyuan-3d/v2/multi-view-turbo`](../models/tencent/hunyuan-3d/v2/multi-view-turbo.md) | Hunyuan3D 2.0 Multi-View Turbo by Tencent, the fast multi-view variant, generates a 3D mesh from front, back, and left view images, as a… | from $0.14 to $0.42 per run, depending on parameters |
| [`tencent/hunyuan-3d/v3/text-to-3d`](../models/tencent/hunyuan-3d/v3/text-to-3d.md) | Hunyuan 3D 3.0 by Tencent generates a textured, low-poly, or geometry-only 3D model from a text prompt. | from $0.45 to $0.9 per run, depending on parameters |
| [`tencent/hunyuan-image/3.0`](../models/tencent/hunyuan-image/3.0.md) | Hunyuan Image 3.0 is Tencent's advanced text-to-image AI model. Create photorealistic images, illustrations, and concept art from natural… | $0.1 per call |
| [`tencent/hunyuan-image/3.0/edit`](../models/tencent/hunyuan-image/3.0/edit.md) | Hunyuan Image 3.0 Edit by Tencent - AI-powered image editing, style transfer, and transformation. Edit photos with natural language… | $0.45 per call |
| [`tencent/hunyuan-video/1.5/text-to-video`](../models/tencent/hunyuan-video/1.5/text-to-video.md) | Hunyuan Video 1.5 is Tencent's text-to-video AI model. Turn written scripts and prompts into professional-quality video clips with… | about $0.375 per call |
| [`tencent/hunyuan3d/v2/turbo`](../models/tencent/hunyuan3d/v2/turbo.md) | Hunyuan3D 2.0 Turbo by Tencent, the fast variant of Hunyuan3D 2.0, generates a 3D mesh from a single image, as a white mesh or with… | from $0.14 to $0.42 per run, depending on parameters |
| [`tencent/hy3`](../models/tencent/hy3.md) | Hy3 is a 295B-parameter Mixture-of-Experts model from Tencent (21B active, 192 experts with top-8 routing) built for reasoning, agentic… | $0.132 input / $0.528 output per 1M tokens |
| [`tencent/hy4`](../models/tencent/hy4.md) | Hy4 is the official release of Tencent Hunyuan's Hy4 generation, following Hy4 Preview with broad improvements, especially in agentic… | $0.834 input / $2.501 output per 1M tokens |
| [`tencent/hy4-flash`](../models/tencent/hy4-flash.md) | Hy4 flash is the cost-efficient tier of Tencent Hunyuan's Hy4 family, with roughly a quarter of the flagship's parameters for lower… | $0.07 input / $0.281 output per 1M tokens |
| [`tencent/hy4-preview`](../models/tencent/hy4-preview.md) | Hy4 preview is Tencent Hunyuan's open-source preview of its Hy4 generation, a mixture-of-experts language model with 770B total and 49B… | $0.834 input / $2.501 output per 1M tokens |
| [`tencent/miora-3d/1.2/image-to-3d`](../models/tencent/miora-3d/1.2/image-to-3d.md) | Miora 3D 1.2 by Tencent Design turns a single image into a high-quality textured or untextured 3D asset, with improved detail over the… | from $0.428571 to $0.685714 per run, depending on parameters |
| [`tencent/miora-3d/1.2/text-to-3d`](../models/tencent/miora-3d/1.2/text-to-3d.md) | Miora 3D 1.2 by Tencent Design turns a text prompt into a high-quality textured or untextured 3D asset. | from $0.514286 to $0.771429 per run, depending on parameters |
| [`tencent/miora-3d/multi-view-to-3d`](../models/tencent/miora-3d/multi-view-to-3d.md) | Miora 3D by Tencent Design reconstructs a textured or untextured 3D asset from a front image plus optional back, side, top, bottom and… | from $0.6 to $0.857143 per run, depending on parameters |
| [`tencent/miora-3d/t1/image-to-3d`](../models/tencent/miora-3d/t1/image-to-3d.md) | Miora 3D T1 by Tencent Design is the fast Miora 3D model: it turns a single image into a textured or untextured 3D asset in about two… | from $0.428571 to $0.6 per run, depending on parameters |
| [`tencent/miora-3d/t1/text-to-3d`](../models/tencent/miora-3d/t1/text-to-3d.md) | Miora 3D T1 by Tencent Design is the fast Miora 3D model: it turns a text prompt into a textured or untextured 3D asset in about two… | from $0.514286 to $0.685714 per run, depending on parameters |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hunyuan-3d/3.0/image-to-3d", "image": "https://static.sandbase.ai/examples/abf2367a-454d-4481-8a41-be5aeee0de10/input/dd7094c9-b163-4c93-bdc3-818d495d55aa.png"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
