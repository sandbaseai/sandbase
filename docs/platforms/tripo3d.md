# Tripo3D models API: 29 endpoints with pricing and code examples

Call 29 Tripo3D models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Tripo3D in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Tripo3D%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price |
|---|---|---|
| [`tripo3d/tripo-h3.0/image-to-3d`](../models/tripo3d/tripo-h3.0/image-to-3d.md) | Tripo H3.0 Image to 3D by Tripo3D: turn one image into a textured 3D model. | $0.3–$0.6 per run in these examples (actual price may fall outside this range) |
| [`tripo3d/tripo-h3.0/multiview-to-3d`](../models/tripo3d/tripo-h3.0/multiview-to-3d.md) | Tripo H3.0 Multiview to 3D by Tripo3D: build a textured 3D model from 2 to 4 views of the same object. | $0.3–$0.55 per run in these examples (actual price may fall outside this range) |
| [`tripo3d/tripo-h3.0/text-to-3d`](../models/tripo3d/tripo-h3.0/text-to-3d.md) | Tripo H3.0 Text to 3D by Tripo3D: turn a text prompt into a textured 3D model. | $0.2–$0.4 per run in these examples (actual price may fall outside this range) |
| [`tripo3d/tripo-h3.1/image-to-3d`](../models/tripo3d/tripo-h3.1/image-to-3d.md) | Tripo H3.1 by Tripo3D - convert 2D images into 3D models with AI. Generate textured 3D assets from single photos for games, AR/VR,… | $0.3–$0.5 per run in these examples (actual price may fall outside this range) |
| [`tripo3d/tripo-h3.1/multiview-to-3d`](../models/tripo3d/tripo-h3.1/multiview-to-3d.md) | Tripo H3.1 Multiview To 3d by Tripo3D - convert 2D images into 3D models with AI. Generate textured 3D assets from single photos for… | $0.3–$0.5 per run in these examples (actual price may fall outside this range) |
| [`tripo3d/tripo-h3.1/text-to-3d`](../models/tripo3d/tripo-h3.1/text-to-3d.md) | Tripo H3.1 is Tripo3D's text-to-3D AI model. Turn written descriptions into textured 3D objects with realistic geometry and materials. | $0.2–$0.4 per run in these examples (actual price may fall outside this range) |
| [`tripo3d/tripo-h3.5-preview/image-to-3d`](../models/tripo3d/tripo-h3.5-preview/image-to-3d.md) | Tripo H3.5 Preview is Tripo3D's newest high-fidelity image-to-3D model. Turn a single image into a detailed, textured 3D model that keeps… | $0.3–$0.75 per run in these examples (actual price may fall outside this range) |
| [`tripo3d/tripo-h3.5-preview/multiview-to-3d`](../models/tripo3d/tripo-h3.5-preview/multiview-to-3d.md) | Tripo H3.5 Preview is Tripo3D's newest high-fidelity multiview-to-3D model. Turn 2 to 4 views of the same object into a detailed, textured… | $0.3–$0.75 per run in these examples (actual price may fall outside this range) |
| [`tripo3d/tripo-h3.5-preview/text-to-3d`](../models/tripo3d/tripo-h3.5-preview/text-to-3d.md) | Tripo H3.5 Preview is Tripo3D's newest high-fidelity text-to-3D model. Turn written descriptions into detailed, textured 3D models for 3D… | $0.3–$0.75 per run in these examples (actual price may fall outside this range) |
| [`tripo3d/tripo-p1/image-to-3d`](../models/tripo3d/tripo-p1/image-to-3d.md) | Tripo P1 is Tripo3D's image-to-3D model. It reconstructs a 3D mesh with optional textures from a single image. | $0.4–$0.7 per run in these examples (actual price may fall outside this range) |
| [`tripo3d/tripo-p1/multiview-to-3d`](../models/tripo3d/tripo-p1/multiview-to-3d.md) | Tripo P1 Multiview to 3D by Tripo3D: build a textured 3D model from 2 to 4 views of the same object. | $0.4–$0.7 per run in these examples (actual price may fall outside this range) |
| [`tripo3d/tripo-p1/text-to-3d`](../models/tripo3d/tripo-p1/text-to-3d.md) | Tripo P1 is Tripo3D's text-to-3D model. It generates a 3D mesh with optional textures from a text description. | $0.3–$0.6 per run in these examples (actual price may fall outside this range) |
| [`tripo3d/tripo-p2/image-to-3d`](../models/tripo3d/tripo-p2/image-to-3d.md) | Tripo P2 is Tripo3D's latest flagship 3D generation model. It reconstructs a production-ready mesh with optional PBR textures from a… | $1–$1.3 per run in these examples (actual price may fall outside this range) |
| [`tripo3d/tripo-p2/multiview-to-3d`](../models/tripo3d/tripo-p2/multiview-to-3d.md) | Tripo P2 Multiview to 3D by Tripo3D: build a textured 3D model from 2 to 4 views of the same object. | $1–$1.3 per run in these examples (actual price may fall outside this range) |
| [`tripo3d/tripo-p2/text-to-3d`](../models/tripo3d/tripo-p2/text-to-3d.md) | Tripo P2 is Tripo3D's latest flagship 3D generation model. It turns a text description into a production-ready mesh with optional PBR… | $1–$1.3 per run in these examples (actual price may fall outside this range) |
| [`tripo3d/tripo/animate`](../models/tripo3d/tripo/animate.md) | Tripo Animate rigs a 3D character or creature and applies preset animations to it in one call (Tripo Rig + Animation Retarget). | $0.35 per run in this example (actual price may vary) |
| [`tripo3d/tripo/convert`](../models/tripo3d/tripo/convert.md) | Tripo Convert exports a 3D model to GLTF, FBX, USDZ, OBJ, STL or 3MF, with optional quad remesh, scaling and texture settings. | $0.1 per run in this example (actual price may vary) |
| [`tripo3d/tripo/edit-multiview`](../models/tripo3d/tripo/edit-multiview.md) | Tripo Edit Multiview generates front, left, back and right views from one image and applies text edits to chosen views, keeping the views… | $0.2 per run in this example (actual price may vary) |
| [`tripo3d/tripo/image-to-multiview`](../models/tripo3d/tripo/image-to-multiview.md) | Tripo Image to Multiview generates front, left, back and right views of an object from one image, ready for multiview-to-3D. | $0.1 per call |
| [`tripo3d/tripo/image-to-splat`](../models/tripo3d/tripo/image-to-splat.md) | Tripo Image to Splat turns one image into a 3D Gaussian splat scene (.splat). | $0.3 per call |
| [`tripo3d/tripo/part-completion`](../models/tripo3d/tripo/part-completion.md) | Tripo Part Completion splits a 3D model into parts and rebuilds the hidden or missing surfaces of each part in one call (Tripo Segment +… | $0.7–$0.9 per run in these examples (actual price may fall outside this range) |
| [`tripo3d/tripo/remesh`](../models/tripo3d/tripo/remesh.md) | Tripo Remesh rebuilds an existing 3D model with clean triangle or quad topology at a target face count. Accepts GLB, OBJ, FBX or STL input. | $0.1–$0.4 per run in these examples (actual price may fall outside this range) |
| [`tripo3d/tripo/retarget`](../models/tripo3d/tripo/retarget.md) | Tripo Retarget applies preset animations to an already-rigged 3D model, such as a Tripo Rig output, without rigging it again. | $0.1 per run in this example (actual price may vary) |
| [`tripo3d/tripo/rig`](../models/tripo3d/tripo/rig.md) | Tripo Rig adds a skeleton to a 3D character or creature, for humanoids, quadrupeds, birds, snakes, sea creatures and more. | $0.25 per call |
| [`tripo3d/tripo/rig-check`](../models/tripo3d/tripo/rig-check.md) | Tripo Rig Check tells whether a 3D model can be auto-rigged and which skeleton type fits it. Free. | free |
| [`tripo3d/tripo/segment`](../models/tripo3d/tripo/segment.md) | Tripo Segment splits an existing 3D model into named parts. Accepts GLB, OBJ, FBX or STL input. | $0.4 per call |
| [`tripo3d/tripo/smart-segment`](../models/tripo3d/tripo/smart-segment.md) | Tripo Smart Segment splits an image or a 3D model into named semantic parts, returning a segmented 3D model and a part mask. | $0.55–$0.85 per run in these examples (actual price may fall outside this range) |
| [`tripo3d/tripo/smart-uv`](../models/tripo3d/tripo/smart-uv.md) | Tripo Smart UV unwraps an existing 3D model into a clean UV layout, optionally baking the textures onto it. | $0.2 per call |
| [`tripo3d/tripo/texture`](../models/tripo3d/tripo/texture.md) | Tripo Texture paints new textures on an existing 3D model from a text prompt, one image or multiple views. | $0.1–$0.3 per run in these examples (actual price may fall outside this range) |

## Quick start

[Preview `tripo3d/tripo-h3.0/image-to-3d` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tripo3d%2Ftripo-h3.0%2Fimage-to-3d) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tripo3d/tripo-h3.0/image-to-3d", "image": "https://static.sandbase.ai/examples/c48b1191-14d7-4e5d-9a80-699347d2fba5/input/0141278b-13fd-4d49-aa4e-99ab47231c49.jpg", "smart_low_poly": true}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
