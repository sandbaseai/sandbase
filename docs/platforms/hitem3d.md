# Hitem3D models API: 7 endpoints with pricing and code examples

Call 7 Hitem3D models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hitem3d/hi3d/image-to-3d`](../models/hitem3d/hi3d/image-to-3d.md) | Hi3D by Hitem3D generates a 3D model from a single image, with a selectable model version (v1.5, v2.0, v2.1, or portrait-tuned variants)… | [$0.4–$0.9 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=hitem3d%2Fhi3d%2Fimage-to-3d#inspect) |
| [`hitem3d/hi3d/multi-view-to-3d`](../models/hitem3d/hi3d/multi-view-to-3d.md) | Hi3D by Hitem3D generates a 3D model from a front view plus optional back, left and right views, with a selectable model version and… | [$0.4–$0.9 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=hitem3d%2Fhi3d%2Fmulti-view-to-3d#inspect) |
| [`hitem3d/hi3d/multicolor`](../models/hitem3d/hi3d/multicolor.md) | Hi3D Multicolor by Hitem3D converts a textured GLB model into a model with a limited set of flat colors, for multi-color 3D printing. | [$0.4 per call](https://sandbaseai.github.io/cli/?model=hitem3d%2Fhi3d%2Fmulticolor#inspect) |
| [`hitem3d/hi3d/split`](../models/hitem3d/hi3d/split.md) | Hi3D Split by Hitem3D splits a 3D model into parts, either by a humanoid character template with optional joints or by granularity for… | [$0.4 per call](https://sandbaseai.github.io/cli/?model=hitem3d%2Fhi3d%2Fsplit#inspect) |
| [`hitem3d/hi3d/texture`](../models/hitem3d/hi3d/texture.md) | Hi3D Texture by Hitem3D adds textures to an untextured GLB model using a reference image. It uses the v1.5 texture models. | [$0.2 per call](https://sandbaseai.github.io/cli/?model=hitem3d%2Fhi3d%2Ftexture#inspect) |
| [`hitem3d/hi3d/v3.0/image-to-3d`](../models/hitem3d/hi3d/v3.0/image-to-3d.md) | Hi3D 3.0 by Hitem3D reconstructs a detailed, watertight 3D model at 2048³ resolution from a single image, with optional texture and PBR… | [$2.16–$10.92 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=hitem3d%2Fhi3d%2Fv3.0%2Fimage-to-3d#inspect) |
| [`hitem3d/hi3d/v3.0/multi-view-to-3d`](../models/hitem3d/hi3d/v3.0/multi-view-to-3d.md) | Hi3D 3.0 by Hitem3D reconstructs a detailed 3D model at 2048³ resolution from a front view plus optional back, left and right views. | [$2.16–$10.92 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=hitem3d%2Fhi3d%2Fv3.0%2Fmulti-view-to-3d#inspect) |

## Quick start

[Preview `hitem3d/hi3d/image-to-3d` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hitem3d%2Fhi3d%2Fimage-to-3d) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hitem3d/hi3d/image-to-3d", "image": "https://static.sandbase.ai/examples/6fda1575-fd88-4b4d-b090-7587939292a0/input/a4f2ccb4-33d6-4056-917c-05cb450f5a9a.png"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
