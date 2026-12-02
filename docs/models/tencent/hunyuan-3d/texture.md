# Hunyuan 3D Texture API: pricing, parameters and code examples

`tencent/hunyuan-3d/texture` · image generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.6 per call · **Modes:** async

Hunyuan 3D Texture by Tencent paints new texture maps onto an existing OBJ or GLB model, guided by one reference image, with optional PBR materials.

## Pricing

- **$0.6 per call** (USD)

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hunyuan-3d/texture", "image": "https://static.sandbase.ai/examples/91184ebd-8914-420c-b2ed-7b071a2a573d/input/a515b949-1a2d-4a6b-8b31-28049a53b25e.png", "model_url": "https://static.sandbase.ai/examples/91184ebd-8914-420c-b2ed-7b071a2a573d/input/b16eeb0e-50d8-4643-9a32-67c5308d744a.glb"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/hunyuan-3d/texture', {'image': 'https://static.sandbase.ai/examples/91184ebd-8914-420c-b2ed-7b071a2a573d/input/a515b949-1a2d-4a6b-8b31-28049a53b25e.png', 'model_url': 'https://static.sandbase.ai/examples/91184ebd-8914-420c-b2ed-7b071a2a573d/input/b16eeb0e-50d8-4643-9a32-67c5308d744a.glb'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tencent/hunyuan-3d/texture", {
  "image": "https://static.sandbase.ai/examples/91184ebd-8914-420c-b2ed-7b071a2a573d/input/a515b949-1a2d-4a6b-8b31-28049a53b25e.png",
  "model_url": "https://static.sandbase.ai/examples/91184ebd-8914-420c-b2ed-7b071a2a573d/input/b16eeb0e-50d8-4643-9a32-67c5308d744a.glb"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tencent/hunyuan-3d/texture", sandbase.Params{
	"image": "https://static.sandbase.ai/examples/91184ebd-8914-420c-b2ed-7b071a2a573d/input/a515b949-1a2d-4a6b-8b31-28049a53b25e.png",
	"model_url": "https://static.sandbase.ai/examples/91184ebd-8914-420c-b2ed-7b071a2a573d/input/b16eeb0e-50d8-4643-9a32-67c5308d744a.glb",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string | yes | Reference image file or URL for the texture. JPG or PNG, each side 128-4096px.  |
| `keep_uv` | boolean |  | Keep the model's existing topology and UV layout. default `false` |
| `model_url` | string | yes | File or URL of the 3D model to texture (OBJ or GLB).  |
| `enable_pbr` | boolean |  | Also generate PBR material maps. default `false` |
| `texture_size` | integer |  | Square texture resolution in pixels, 720 to 4096. default `4096`; range 720–4096 |

## Details

Hunyuan 3D Texture by Tencent paints new texture maps onto an existing OBJ or GLB model, guided by one reference image, with optional PBR materials.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | File or URL of the 3D model to texture (OBJ or GLB). |
| `image` | string, required | — | Reference image file or URL for the texture. JPG or PNG, each side 128-4096px. |
| `enable_pbr` | boolean | `false` | Also generate PBR material maps. |
| `keep_uv` | boolean | `false` | Keep the model's existing topology and UV layout. |
| `texture_size` | integer 720-4096 | `4096` | Square texture resolution in pixels, 720 to 4096. |
### Output
- `url`: Textured model files (GLB, OBJ with MTL) and the texture image.
### Billing
$0.60 per run (30 Tencent Hy3D credits). Failed runs are not charged.

---
Machine-readable: [`catalog/models/tencent/hunyuan-3d/texture.json`](../../../../catalog/models/tencent/hunyuan-3d/texture.json) · Store page: https://www.sandbase.ai/model/tencent/hunyuan-3d/texture
