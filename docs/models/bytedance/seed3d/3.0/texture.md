# Seed3D 3.0 Texture API: pricing, parameters and code examples

`bytedance/seed3d/3.0/texture` · image generation model · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.288 to $0.432 per run, depending on parameters · **Modes:** async

Seed3D 3.0 Texture by ByteDance paints PBR textures onto an existing untextured mesh from a front image and up to five optional extra views, at 4K or 8K, with the option to keep the mesh's UV layout.

## Pricing

- Depends on parameters (`params.texture_resolution`).

| parameters | USD |
|---|---|
| texture_resolution="4k" | 0.288 |
| texture_resolution="8k" | 0.432 |

Formula: `(params.texture_resolution ?? "4k") == "8k" ? 0.432 : 0.288`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/seed3d/3.0/texture", "image": "https://static.sandbase.ai/examples/77534e90-a7d6-4102-a882-0a522f0c5590/input/8a8d5da7-3437-4a92-ae0f-455dd36b7d29.png", "mesh": "https://static.sandbase.ai/examples/77534e90-a7d6-4102-a882-0a522f0c5590/input/b1cdb2d7-fc8b-4db9-ac30-0c5c97e7e86b.glb"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bytedance/seed3d/3.0/texture', {'image': 'https://static.sandbase.ai/examples/77534e90-a7d6-4102-a882-0a522f0c5590/input/8a8d5da7-3437-4a92-ae0f-455dd36b7d29.png', 'mesh': 'https://static.sandbase.ai/examples/77534e90-a7d6-4102-a882-0a522f0c5590/input/b1cdb2d7-fc8b-4db9-ac30-0c5c97e7e86b.glb'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bytedance/seed3d/3.0/texture", {
  "image": "https://static.sandbase.ai/examples/77534e90-a7d6-4102-a882-0a522f0c5590/input/8a8d5da7-3437-4a92-ae0f-455dd36b7d29.png",
  "mesh": "https://static.sandbase.ai/examples/77534e90-a7d6-4102-a882-0a522f0c5590/input/b1cdb2d7-fc8b-4db9-ac30-0c5c97e7e86b.glb"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bytedance/seed3d/3.0/texture", sandbase.Params{
	"image": "https://static.sandbase.ai/examples/77534e90-a7d6-4102-a882-0a522f0c5590/input/8a8d5da7-3437-4a92-ae0f-455dd36b7d29.png",
	"mesh": "https://static.sandbase.ai/examples/77534e90-a7d6-4102-a882-0a522f0c5590/input/b1cdb2d7-fc8b-4db9-ac30-0c5c97e7e86b.glb",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `mesh` | string | yes | Untextured GLB model of the object to texture, for example a texture=false result from bytedance/seed3d/3.0/image-to-3d. Under 100 MB.  |
| `image` | string | yes | Front view of the object used as the texture reference. JPEG, PNG, WEBP, BMP, TIFF or GIF, 300-6000 px per side, aspect ratio 0.4-2.5, under 30 MB.  |
| `top_image` | string |  | Optional top view of the same object.  |
| `back_image` | string |  | Optional back view of the same object.  |
| `left_image` | string |  | Optional left view of the same object.  |
| `preserve_uv` | boolean |  | Reuse the model's existing UV layout. A new layout is generated when this is false or the model has no valid UVs. default `false` |
| `right_image` | string |  | Optional right view of the same object.  |
| `bottom_image` | string |  | Optional bottom view of the same object.  |
| `output_format` | string |  | Output format. glb, usdz and 3mf are single files; obj, fbx and usd are returned as a zip with their textures. one of: `glb`, `obj`, `fbx`, `usd`, `usdz`, `3mf`; default `"glb"` |
| `texture_resolution` | string |  | Resolution of the PBR texture maps. one of: `4k`, `8k`; default `"4k"` |

## Details

Seed3D 3.0 Texture by ByteDance paints PBR textures onto an existing untextured mesh, using a front image of the object and up to five optional extra views.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `mesh` | GLB URL, required | — | Untextured GLB model, under 100 MB. A `texture: false` result from Seed3D 3.0 Image to 3D works. |
| `image` | image URL, required | — | Front view of the object. 300–6000 px per side, aspect ratio 0.4–2.5, under 30 MB. |
| `back_image` | image URL | — | Optional back view. |
| `left_image` | image URL | — | Optional left view. |
| `right_image` | image URL | — | Optional right view. |
| `top_image` | image URL | — | Optional top view. |
| `bottom_image` | image URL | — | Optional bottom view. |
| `texture_resolution` | `4k` / `8k` | `4k` | PBR texture map size. |
| `preserve_uv` | boolean | `false` | Keep the mesh's existing UV layout. A new layout is generated when false or when the mesh has no valid UVs. |
| `output_format` | `glb` / `obj` / `fbx` / `usd` / `usdz` / `3mf` | `glb` | obj, fbx and usd come back as a zip with their textures. |
### Billing
| Texture resolution | Price |
|---|---|
| 4K (default) | $0.288 |
| 8K | $0.432 |
Failed runs are not charged.
### Prompting
- Use reference images of the same object the mesh represents, evenly lit, on a plain background.
- Put each extra view in the field for the side it shows.
### Limits
- Mesh input must be GLB and under 100 MB.
### Also on SandBase
- `bytedance/seed3d/3.0/image-to-3d`: generate the mesh from images first.

---
Machine-readable: [`catalog/models/bytedance/seed3d/3.0/texture.json`](../../../../../catalog/models/bytedance/seed3d/3.0/texture.json) · Store page: https://www.sandbase.ai/model/bytedance/seed3d/3.0/texture
