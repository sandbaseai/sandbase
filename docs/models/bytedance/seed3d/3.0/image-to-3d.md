# Seed3D 3.0 Image to 3D API: pricing, parameters and code examples

`bytedance/seed3d/3.0/image-to-3d` · image generation model · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.168 to $2.616 per run, depending on parameters · **Modes:** async

Seed3D 3.0 by ByteDance turns one front image, plus up to five optional extra views, into a 3D model with PBR textures. Five geometry tiers from about 300K to 2.5M faces, 4K or 8K textures, and GLB, OBJ, FBX, USD, USDZ, 3MF or STL output.

## Pricing

- Depends on parameters (`params.geometry_quality`, `params.texture`, `params.texture_resolution`).

| parameters | USD |
|---|---|
| geometry_quality="low", texture=false, texture_resolution="4k" | 0.168 |
| geometry_quality="low", texture=false, texture_resolution="8k" | 0.168 |
| geometry_quality="low", texture=true, texture_resolution="4k" | 0.456 |
| geometry_quality="low", texture=true, texture_resolution="8k" | 0.6 |
| geometry_quality="medium", texture=false, texture_resolution="4k" | 0.216 |
| geometry_quality="medium", texture=false, texture_resolution="8k" | 0.216 |
| geometry_quality="medium", texture=true, texture_resolution="4k" | 0.504 |
| geometry_quality="medium", texture=true, texture_resolution="8k" | 0.648 |
| geometry_quality="high", texture=false, texture_resolution="4k" | 0.408 |
| geometry_quality="high", texture=false, texture_resolution="8k" | 0.408 |
| geometry_quality="high", texture=true, texture_resolution="4k" | 0.696 |
| geometry_quality="high", texture=true, texture_resolution="8k" | 0.84 |
| geometry_quality="xhigh", texture=false, texture_resolution="4k" | 0.504 |
| geometry_quality="xhigh", texture=false, texture_resolution="8k" | 0.504 |
| geometry_quality="xhigh", texture=true, texture_resolution="4k" | 0.792 |
| geometry_quality="xhigh", texture=true, texture_resolution="8k" | 0.936 |
| geometry_quality="ultra", texture=false, texture_resolution="4k" | 2.184 |
| geometry_quality="ultra", texture=false, texture_resolution="8k" | 2.184 |
| geometry_quality="ultra", texture=true, texture_resolution="4k" | 2.472 |
| geometry_quality="ultra", texture=true, texture_resolution="8k" | 2.616 |

Formula: `((params.geometry_quality ?? "medium") == "low" ? 0.168 : (params.geometry_quality ?? "medium") == "high" ? 0.408 : (params.geometry_quality ?? "medium") == "xhigh" ? 0.504 : (params.geometry_quality ?? "medium") == "ultra" ? 2.184 : 0.216) + ((params.texture ?? true) ? ((params.texture_resolution ?? "4k") == "8k" ? 0.432 : 0.288) : 0.0)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/seed3d/3.0/image-to-3d", "image": "https://static.sandbase.ai/examples/7a695f74-68d8-4441-874f-c33ef05b965d/input/bad1c319-8e40-4fee-bb85-e1b52429f365.png"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bytedance/seed3d/3.0/image-to-3d', {'image': 'https://static.sandbase.ai/examples/7a695f74-68d8-4441-874f-c33ef05b965d/input/bad1c319-8e40-4fee-bb85-e1b52429f365.png'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bytedance/seed3d/3.0/image-to-3d", {
  "image": "https://static.sandbase.ai/examples/7a695f74-68d8-4441-874f-c33ef05b965d/input/bad1c319-8e40-4fee-bb85-e1b52429f365.png"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bytedance/seed3d/3.0/image-to-3d", sandbase.Params{
	"image": "https://static.sandbase.ai/examples/7a695f74-68d8-4441-874f-c33ef05b965d/input/bad1c319-8e40-4fee-bb85-e1b52429f365.png",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string | yes | Front view of the object. JPEG, PNG, WEBP, BMP, TIFF or GIF, 300-6000 px per side, aspect ratio 0.4-2.5, under 30 MB. One main object on a plain background works best.  |
| `texture` | boolean |  | Generate PBR textures (base color, metallic, roughness). Set false for an untextured mesh, which you can texture later with bytedance/seed3d/3.0/texture. default `true` |
| `top_image` | string |  | Optional top view of the same object.  |
| `back_image` | string |  | Optional back view of the same object.  |
| `face_count` | integer |  | Target face count. Must be within the face range of the selected geometry quality tier. Leave empty for the tier default. range 1– |
| `left_image` | string |  | Optional left view of the same object.  |
| `right_image` | string |  | Optional right view of the same object.  |
| `bottom_image` | string |  | Optional bottom view of the same object.  |
| `output_format` | string |  | glb, usdz, 3mf and stl are single files; obj, fbx and usd are returned as a zip. stl requires texture false. one of: `glb`, `obj`, `fbx`, `usd`, `usdz`, `3mf`, `stl`; default `"glb"` |
| `geometry_detail` | string |  | Surface detail style. Only for high, xhigh and ultra geometry quality, where it defaults to micro. one of: `smooth`, `micro` |
| `geometry_quality` | string |  | Mesh detail: low (about 300K faces), medium (500K), high (1.5M), xhigh (2M) or ultra (2.5M). one of: `low`, `medium`, `high`, `xhigh`, `ultra`; default `"medium"` |
| `texture_resolution` | string |  | Resolution of the PBR texture maps. Ignored when texture is false. one of: `4k`, `8k`; default `"4k"` |

## Details

Seed3D 3.0 by ByteDance turns a front-view image of an object, plus up to five optional extra views, into a 3D model with PBR textures.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image URL, required | — | Front view. JPEG, PNG, WEBP, BMP, TIFF or GIF, 300–6000 px per side, aspect ratio 0.4–2.5, under 30 MB. |
| `back_image` | image URL | — | Optional back view of the same object. |
| `left_image` | image URL | — | Optional left view. |
| `right_image` | image URL | — | Optional right view. |
| `top_image` | image URL | — | Optional top view. |
| `bottom_image` | image URL | — | Optional bottom view. |
| `geometry_quality` | `low` / `medium` / `high` / `xhigh` / `ultra` | `medium` | About 300K, 500K, 1.5M, 2M and 2.5M faces. |
| `face_count` | integer | — | Target face count within the selected tier's range. Empty uses the tier default. |
| `geometry_detail` | `smooth` / `micro` | `micro` | Surface detail style. Only for `high`, `xhigh` and `ultra`. |
| `texture` | boolean | `true` | `false` returns an untextured mesh. |
| `texture_resolution` | `4k` / `8k` | `4k` | PBR texture map size. Ignored when `texture` is false. |
| `output_format` | `glb` / `obj` / `fbx` / `usd` / `usdz` / `3mf` / `stl` | `glb` | obj, fbx and usd come back as a zip. stl needs `texture: false`. |
### Billing
Geometry is priced by quality; textures add $0.288 at 4K or $0.432 at 8K. Extra views, face count, detail style and output format do not change the price.
| Geometry quality | 4K textures | 8K textures | No texture |
|---|---|---|---|
| low | $0.456 | $0.60 | $0.168 |
| medium (default) | $0.504 | $0.648 | $0.216 |
| high | $0.696 | $0.84 | $0.408 |
| xhigh | $0.792 | $0.936 | $0.504 |
| ultra | $2.472 | $2.616 | $2.184 |
Failed runs are not charged.
### Prompting
- Use a clean photo of one object, evenly lit, on a plain background.
- When adding extra views, keep the same object, scale and lighting, and put each image in the field for the side it shows.
- Start at `medium` to check the shape before paying for `high` or `ultra`.
### Limits
- Each input image must be 300–6000 px per side with an aspect ratio between 0.4 and 2.5.
- Generation can take several minutes, longer at `ultra`.
- Unseen surfaces are inferred and may need cleanup.
### Also on SandBase
- `bytedance/seed3d/3.0/texture`: texture an existing mesh, such as a `texture: false` result from this model.
- Other image-to-3D models: `tencent/hunyuan-3d/3.1/pro/image-to-3d`.

---
Machine-readable: [`catalog/models/bytedance/seed3d/3.0/image-to-3d.json`](../../../../../catalog/models/bytedance/seed3d/3.0/image-to-3d.json) · Store page: https://www.sandbase.ai/model/bytedance/seed3d/3.0/image-to-3d
