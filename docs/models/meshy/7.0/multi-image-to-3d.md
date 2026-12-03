# Meshy 7 Multi-Image to 3D API: pricing, parameters and code examples

`meshy/7.0/multi-image-to-3d` · image generation model · Meshy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.8 to $1.92 per run, depending on parameters · **Modes:** async

Meshy 7 reconstructs a 3D model from 1–4 views of the same object, with optional textures, PBR maps, 2K geometry, auto-rigging and animation.

## Pricing

- Depends on parameters (`params.enable_animation`, `params.enable_rigging`, `params.geometry_resolution`, `params.should_texture`, `params.texture_resolution`).

| parameters | USD |
|---|---|
| enable_animation=false, enable_rigging=false, geometry_resolution="standard", should_texture=false, texture_resolution="2k" | 0.8 |
| enable_animation=false, enable_rigging=false, geometry_resolution="standard", should_texture=false, texture_resolution="4k" | 0.8 |
| enable_animation=false, enable_rigging=false, geometry_resolution="standard", should_texture=false, texture_resolution="8k" | 0.8 |
| enable_animation=false, enable_rigging=false, geometry_resolution="standard", should_texture=true, texture_resolution="2k" | 1.2 |
| enable_animation=false, enable_rigging=false, geometry_resolution="standard", should_texture=true, texture_resolution="4k" | 1.2 |
| enable_animation=false, enable_rigging=false, geometry_resolution="standard", should_texture=true, texture_resolution="8k" | 1.4 |
| enable_animation=false, enable_rigging=false, geometry_resolution="2k", should_texture=false, texture_resolution="2k" | 1 |
| enable_animation=false, enable_rigging=false, geometry_resolution="2k", should_texture=false, texture_resolution="4k" | 1 |
| enable_animation=false, enable_rigging=false, geometry_resolution="2k", should_texture=false, texture_resolution="8k" | 1 |
| enable_animation=false, enable_rigging=false, geometry_resolution="2k", should_texture=true, texture_resolution="2k" | 1.4 |
| enable_animation=false, enable_rigging=false, geometry_resolution="2k", should_texture=true, texture_resolution="4k" | 1.4 |
| enable_animation=false, enable_rigging=false, geometry_resolution="2k", should_texture=true, texture_resolution="8k" | 1.6 |
| enable_animation=false, enable_rigging=true, geometry_resolution="standard", should_texture=false, texture_resolution="2k" | 1 |
| enable_animation=false, enable_rigging=true, geometry_resolution="standard", should_texture=false, texture_resolution="4k" | 1 |
| enable_animation=false, enable_rigging=true, geometry_resolution="standard", should_texture=false, texture_resolution="8k" | 1 |
| enable_animation=false, enable_rigging=true, geometry_resolution="standard", should_texture=true, texture_resolution="2k" | 1.4 |
| enable_animation=false, enable_rigging=true, geometry_resolution="standard", should_texture=true, texture_resolution="4k" | 1.4 |
| enable_animation=false, enable_rigging=true, geometry_resolution="standard", should_texture=true, texture_resolution="8k" | 1.6 |
| enable_animation=false, enable_rigging=true, geometry_resolution="2k", should_texture=false, texture_resolution="2k" | 1.2 |
| enable_animation=false, enable_rigging=true, geometry_resolution="2k", should_texture=false, texture_resolution="4k" | 1.2 |
| enable_animation=false, enable_rigging=true, geometry_resolution="2k", should_texture=false, texture_resolution="8k" | 1.2 |
| enable_animation=false, enable_rigging=true, geometry_resolution="2k", should_texture=true, texture_resolution="2k" | 1.6 |
| enable_animation=false, enable_rigging=true, geometry_resolution="2k", should_texture=true, texture_resolution="4k" | 1.6 |
| enable_animation=false, enable_rigging=true, geometry_resolution="2k", should_texture=true, texture_resolution="8k" | 1.8 |

Formula: `((params.should_texture ?? true) ? 1.2 : 0.8) + ((params.geometry_resolution ?? "standard") == "2k" ? 0.2 : 0.0) + (((params.enable_rigging ?? false) || (params.enable_animation ?? false)) ? 0.2 : 0.0) + ((params.enable_animation ?? false) ? 0.12 : 0.0) + ((params.should_texture ?? true) ? ((params.texture_resolution ?? "2k") == "8k" ? 0.2 : 0.0) : 0.0)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meshy/7.0/multi-image-to-3d", "images": ["https://static.sandbase.ai/examples/89d7708d-033e-4474-b6bf-ce5c4e970e0b/input/93d82441-9139-4029-a33d-242f699c680e.png", "https://static.sandbase.ai/examples/89d7708d-033e-4474-b6bf-ce5c4e970e0b/input/1e91cddf-3836-4a19-84cb-af5bf8c38a61.png", "https://static.sandbase.ai/examples/89d7708d-033e-4474-b6bf-ce5c4e970e0b/input/1216aa68-f3f9-4a2d-a97f-bbb320f4c73b.png"]}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meshy/7.0/multi-image-to-3d', {'images': ['https://static.sandbase.ai/examples/89d7708d-033e-4474-b6bf-ce5c4e970e0b/input/93d82441-9139-4029-a33d-242f699c680e.png', 'https://static.sandbase.ai/examples/89d7708d-033e-4474-b6bf-ce5c4e970e0b/input/1e91cddf-3836-4a19-84cb-af5bf8c38a61.png', 'https://static.sandbase.ai/examples/89d7708d-033e-4474-b6bf-ce5c4e970e0b/input/1216aa68-f3f9-4a2d-a97f-bbb320f4c73b.png']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("meshy/7.0/multi-image-to-3d", {
  "images": [
    "https://static.sandbase.ai/examples/89d7708d-033e-4474-b6bf-ce5c4e970e0b/input/93d82441-9139-4029-a33d-242f699c680e.png",
    "https://static.sandbase.ai/examples/89d7708d-033e-4474-b6bf-ce5c4e970e0b/input/1e91cddf-3836-4a19-84cb-af5bf8c38a61.png",
    "https://static.sandbase.ai/examples/89d7708d-033e-4474-b6bf-ce5c4e970e0b/input/1216aa68-f3f9-4a2d-a97f-bbb320f4c73b.png"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "meshy/7.0/multi-image-to-3d", sandbase.Params{
	"images": []any{"https://static.sandbase.ai/examples/89d7708d-033e-4474-b6bf-ce5c4e970e0b/input/93d82441-9139-4029-a33d-242f699c680e.png", "https://static.sandbase.ai/examples/89d7708d-033e-4474-b6bf-ce5c4e970e0b/input/1e91cddf-3836-4a19-84cb-af5bf8c38a61.png", "https://static.sandbase.ai/examples/89d7708d-033e-4474-b6bf-ce5c4e970e0b/input/1216aa68-f3f9-4a2d-a97f-bbb320f4c73b.png"},
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `images` | array | yes | 1 to 4 images of the same object from different angles. Supports .jpg, .jpeg and .png; AVIF and HEIF are converted automatically.  |
| `topology` | string |  | quad for smooth surfaces, triangle for detail. one of: `quad`, `triangle`; default `"triangle"` |
| `auto_size` | boolean |  | Estimate the object's real-world height and scale the model to it. The origin goes to the bottom unless origin_at is set. default `false` |
| `origin_at` | string |  | Where to place the model origin. one of: `bottom`, `center` |
| `pose_mode` | string |  | Generate the character in an A-pose or T-pose; empty for no specific pose. one of: `a-pose`, `t-pose`, ``; default `""` |
| `enable_pbr` | boolean |  | Generate PBR maps (metallic, roughness, normal) in addition to base color. default `false` |
| `symmetry_mode` | string |  | Deprecated by Meshy (2026-05-11): accepted for compatibility and ignored. one of: `off`, `auto`, `on`; default `"auto"` |
| `texture_image` | string |  | Image URL to guide texturing.  |
| `texture_model` | string |  | Texture model that paints the mesh; leave empty for the geometry model's default. meshy-n1 textures from the image only (no text prompt, no PBR, 2k only). one of: `meshy-n1` |
| `enable_rigging` | boolean |  | Rig the model as a humanoid character. The rigged GLB is returned as rigged_glb. default `false` |
| `should_texture` | boolean |  | Generate textures. Untextured meshes cost less. default `true` |
| `texture_prompt` | string |  | Text prompt to guide texturing. Maximum 800 characters.  |
| `remove_lighting` | boolean |  | Remove baked highlights and shadows from the base color texture. Takes effect with the Meshy 6 texture model.  |
| `enable_animation` | boolean |  | Apply an animation preset to the rigged character (billed together with rigging). The animated GLB is returned as animation_glb. default `false` |
| `target_polycount` | integer |  | Target polygon count (100–300,000). default `30000`; range 100–300000 |
| `image_enhancement` | boolean |  | Optimize the input image before generating; false keeps its exact look. Not supported by Meshy 6 Lite or Smart Topology.  |
| `texture_image_urls` | array |  | Several texture reference images (alternative to texture_image).  |
| `texture_resolution` | string |  | Base color texture resolution. 8k costs $0.20 more. one of: `2k`, `4k`, `8k`; default `"2k"` |
| `animation_action_id` | integer |  | Animation preset ID from Meshy's animation library (0 is Idle). Only used when animation is enabled. default `92`; range 0–696 |
| `geometry_resolution` | string |  | Geometry resolution. 2k gives finer geometry at a higher price. one of: `standard`, `2k`; default `"standard"` |

## Details

Meshy 7 reconstructs a 3D model from 1–4 views of the same object, with optional textures, PBR maps, 2K geometry, auto-rigging and animation.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `images` | image URLs (1–4), required | — | 1 to 4 images of the same object from different angles. Supports .jpg, .jpeg and .png; AVIF and HEIF are converted automatically. |
| `should_texture` | boolean | `true` | Generate textures. Untextured meshes cost less. |
| `symmetry_mode` | `off` / `auto` / `on` | `auto` | Symmetry enforcement: off, auto or on. |
| `topology` | `quad` / `triangle` | `triangle` | quad for smooth surfaces, triangle for detail. |
| `geometry_resolution` | `standard` / `2k` | `standard` | Geometry resolution. 2k gives finer geometry at a higher price. |
| `target_polycount` | integer 100–300000 | `30000` | Target polygon count (100–300,000). |
| `pose_mode` | `a-pose` / `t-pose` / `` | `""` | Generate the character in an A-pose or T-pose; empty for no specific pose. |
| `enable_pbr` | boolean | `false` | Generate PBR maps (metallic, roughness, normal) in addition to base color. |
| `texture_prompt` | string | — | Text prompt to guide texturing. Maximum 800 characters. |
| `texture_image` | image URL | — | Image URL to guide texturing. |
| `enable_rigging` | boolean | `false` | Rig the model as a humanoid character. The rigged GLB is returned as rigged_glb. |
| `enable_animation` | boolean | `false` | Apply an animation preset to the rigged character (billed together with rigging). The animated GLB is returned as animation_glb. |
| `animation_action_id` | integer 0–696 | `92` | Animation preset ID from Meshy's animation library (0 is Idle). Only used when animation is enabled. |
| `texture_resolution` | `2k` / `4k` / `8k` | `"2k"` | Base color texture resolution. 8k costs $0.20 more. |
| `texture_model` | `meshy-n1` | — | Texture model that paints the mesh; leave empty for the geometry model's default. meshy-n1 textures from the image only (no text prompt, no PBR, 2k only). |
| `auto_size` | boolean | `false` | Estimate the object's real-world height and scale the model to it. The origin goes to the bottom unless origin_at is set. |
| `origin_at` | `bottom` / `center` | — | Where to place the model origin. |
| `image_enhancement` | boolean | — | Optimize the input image before generating; false keeps its exact look. Not supported by Meshy 6 Lite or Smart Topology. |
| `remove_lighting` | boolean | — | Remove baked highlights and shadows from the base color texture. Takes effect with the Meshy 6 texture model. |
| `texture_image_urls` | array of image URLs | — | Several texture reference images (alternative to texture_image). |
### Output
- `url`: Main 3D file (GLB unless another export format is selected).
- `thumbnail`: Preview image rendered by the provider.
- `rigged_glb`: Additional file returned by the provider.
- `animation_glb`: Additional file returned by the provider.
### Billing
$1.20 per request with default settings. Price by option (other settings at default):
| Option | Price |
|---|---|
| enable_animation on | $1.52 |
| enable_animation off | $1.20 |
| enable_rigging on | $1.40 |
| enable_rigging off | $1.20 |
| geometry_resolution = standard | $1.20 |
| geometry_resolution = 2k | $1.40 |
| should_texture on | $1.20 |
| should_texture off | $0.80 |
8k textures add $0.20 (textured requests only).
Failed runs are not charged.
### Also on SandBase
Other Meshy 3D endpoints: `meshy/6.0-lite/retexture`, `meshy/6.0/retexture`, `meshy/7.0/image-to-3d`, `meshy/7.0/retexture`.

Meshy retired Meshy 7 as a geometry model on 2026-12-31; this endpoint now runs on Meshy 7.1 at the same price.

---
Machine-readable: [`catalog/models/meshy/7.0/multi-image-to-3d.json`](../../../../catalog/models/meshy/7.0/multi-image-to-3d.json) · Store page: https://www.sandbase.ai/model/meshy/7.0/multi-image-to-3d
