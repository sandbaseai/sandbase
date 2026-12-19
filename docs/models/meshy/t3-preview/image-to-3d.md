# Meshy T3 Preview Image to 3D API: pricing, parameters and code examples

`meshy/t3-preview/image-to-3d` · image generation model · Meshy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.4 to $1.32 per run, depending on parameters · **Modes:** async

Meshy T3 Preview is Meshy's newest Smart Topology model. It builds a low-poly 3D model from a single image with native quad topology whose edge loops follow the shape, at a polycount you choose, for games and real-time pipelines. Triangle meshes are also available.

## Pricing

- Depends on parameters (`params.enable_animation`, `params.enable_rigging`, `params.should_texture`, `params.texture_resolution`).

| parameters | USD |
|---|---|
| enable_animation=false, enable_rigging=false, should_texture=false, texture_resolution="2k" | 0.4 |
| enable_animation=false, enable_rigging=false, should_texture=false, texture_resolution="4k" | 0.4 |
| enable_animation=false, enable_rigging=false, should_texture=false, texture_resolution="8k" | 0.4 |
| enable_animation=false, enable_rigging=false, should_texture=true, texture_resolution="2k" | 0.8 |
| enable_animation=false, enable_rigging=false, should_texture=true, texture_resolution="4k" | 0.8 |
| enable_animation=false, enable_rigging=false, should_texture=true, texture_resolution="8k" | 1 |
| enable_animation=false, enable_rigging=true, should_texture=false, texture_resolution="2k" | 0.6 |
| enable_animation=false, enable_rigging=true, should_texture=false, texture_resolution="4k" | 0.6 |
| enable_animation=false, enable_rigging=true, should_texture=false, texture_resolution="8k" | 0.6 |
| enable_animation=false, enable_rigging=true, should_texture=true, texture_resolution="2k" | 1 |
| enable_animation=false, enable_rigging=true, should_texture=true, texture_resolution="4k" | 1 |
| enable_animation=false, enable_rigging=true, should_texture=true, texture_resolution="8k" | 1.2 |
| enable_animation=true, enable_rigging=false, should_texture=false, texture_resolution="2k" | 0.72 |
| enable_animation=true, enable_rigging=false, should_texture=false, texture_resolution="4k" | 0.72 |
| enable_animation=true, enable_rigging=false, should_texture=false, texture_resolution="8k" | 0.72 |
| enable_animation=true, enable_rigging=false, should_texture=true, texture_resolution="2k" | 1.12 |
| enable_animation=true, enable_rigging=false, should_texture=true, texture_resolution="4k" | 1.12 |
| enable_animation=true, enable_rigging=false, should_texture=true, texture_resolution="8k" | 1.32 |
| enable_animation=true, enable_rigging=true, should_texture=false, texture_resolution="2k" | 0.72 |
| enable_animation=true, enable_rigging=true, should_texture=false, texture_resolution="4k" | 0.72 |
| enable_animation=true, enable_rigging=true, should_texture=false, texture_resolution="8k" | 0.72 |
| enable_animation=true, enable_rigging=true, should_texture=true, texture_resolution="2k" | 1.12 |
| enable_animation=true, enable_rigging=true, should_texture=true, texture_resolution="4k" | 1.12 |
| enable_animation=true, enable_rigging=true, should_texture=true, texture_resolution="8k" | 1.32 |

Formula: `((params.should_texture ?? true) ? 0.8 : 0.4) + (((params.enable_rigging ?? false) || (params.enable_animation ?? false)) ? 0.2 : 0.0) + ((params.enable_animation ?? false) ? 0.12 : 0.0) + ((params.should_texture ?? true) ? ((params.texture_resolution ?? "2k") == "8k" ? 0.2 : 0.0) : 0.0)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meshy/t3-preview/image-to-3d", "image": "https://static.sandbase.ai/examples/a136396c-78f6-441e-b4bb-1535755ba0f7/input/904350f7-8142-450d-9f7e-a3f141ec0041.png", "topology": "quad"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meshy/t3-preview/image-to-3d', {'image': 'https://static.sandbase.ai/examples/a136396c-78f6-441e-b4bb-1535755ba0f7/input/904350f7-8142-450d-9f7e-a3f141ec0041.png', 'topology': 'quad'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("meshy/t3-preview/image-to-3d", {
  "image": "https://static.sandbase.ai/examples/a136396c-78f6-441e-b4bb-1535755ba0f7/input/904350f7-8142-450d-9f7e-a3f141ec0041.png",
  "topology": "quad"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "meshy/t3-preview/image-to-3d", sandbase.Params{
	"image": "https://static.sandbase.ai/examples/a136396c-78f6-441e-b4bb-1535755ba0f7/input/904350f7-8142-450d-9f7e-a3f141ec0041.png",
	"topology": "quad",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string | yes | Image URL or base64 data URI for 3D model creation. Supports .jpg, .jpeg, and .png formats. Also supports AVIF and HEIF formats which will be automatically converted.  |
| `topology` | string |  | Face type of the mesh. quad (default) makes a quad-dominant mesh; OBJ and FBX keep the quads, GLB/STL/USDZ split them into triangles. triangle makes a triangle mesh. one of: `quad`, `triangle`; default `"quad"` |
| `auto_size` | boolean |  | Estimate the object's real-world height and scale the model to it. The origin goes to the bottom unless origin_at is set. default `false` |
| `origin_at` | string |  | Where to place the model origin. one of: `bottom`, `center` |
| `pose_mode` | string |  | a-pose, t-pose or empty for none. one of: `a-pose`, `t-pose`, ``; default `""` |
| `enable_pbr` | boolean |  | Generate PBR maps (metallic, roughness, normal). default `false` |
| `texture_image` | string |  | Image URL to guide texturing.  |
| `texture_model` | string |  | Texture model that paints the mesh; leave empty for the geometry model's default. meshy-n1 textures from the image only (no text prompt, no PBR, 2k only). one of: `meshy-7`, `meshy-n1`, `meshy-6-lite` |
| `enable_rigging` | boolean |  | Rig the model as a humanoid character (+$0.20). default `false` |
| `should_texture` | boolean |  | Generate textures (untextured models are cheaper). default `true` |
| `texture_prompt` | string |  | Text prompt to guide texturing.  |
| `enable_animation` | boolean |  | Apply an animation preset; requires enable_rigging (+$0.12). default `false` |
| `target_polycount` | integer |  | Number of faces to aim for: 100–15,000 quads (default 7,500) with quad topology, or 100–30,000 triangles (default 15,000) with triangle topology. range 100–30000 |
| `texture_resolution` | string |  | Base color texture resolution. 8k costs $0.20 more. one of: `2k`, `4k`, `8k`; default `"2k"` |

## Details

Meshy T3 Preview is Meshy's newest Smart Topology model. It turns a single image into a low-poly 3D model with native quad topology: edge loops follow the shape, so the mesh is ready to edit, subdivide and rig in game and real-time pipelines. Triangle meshes are also available.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image URL, required | — | JPG, PNG or WebP up to 20 MB. One object on a plain background works best. |
| `should_texture` | boolean | true | `false` returns the untextured mesh. |
| `texture_model` | `meshy-7`, `meshy-n1`, `meshy-6-lite` | `meshy-7` | Texture model. |
| `topology` | `quad`, `triangle` | `quad` | `quad` makes a quad-dominant mesh with edge loops that follow the shape. OBJ and FBX keep the quads; GLB, STL and USDZ split each quad into two triangles. |
| `target_polycount` | integer | by topology | 100–15,000 quads (default 7,500) with `quad`, or 100–30,000 triangles (default 15,000) with `triangle`. |
| `texture_prompt` | string | — | Guides the texture. |
| `texture_image` | image URL | — | Reference image for the texture. Don't send it together with `texture_prompt`. |
| `texture_resolution` | `2k`, `4k`, `8k` | `2k` | 8K costs more. |
| `enable_pbr` | boolean | false | Adds metallic, roughness and normal maps. |
| `pose_mode` | `a-pose`, `t-pose`, `""` | `""` | Pose for character models. |
| `enable_rigging` | boolean | false | Auto-rigs humanoid characters. |
| `enable_animation` | boolean | false | Adds an animation clip (implies rigging). |
| `auto_size` | boolean | false | Scales the model to an estimated real-world height. |
| `origin_at` | `bottom`, `center` | — | Origin of the model when `auto_size` is on. |

### Output

`url` is a GLB file; `thumbnail` is a 512×512 preview. With rigging or animation, `rigged_glb` and `animation_glb` are also returned.

### Billing

| Option | Price |
|---|---|
| Mesh only (`should_texture: false`) | $0.40 |
| Textured model (2K or 4K) | $0.80 |
| Textured model, 8K | $1.00 |
| Rigging | +$0.20 |
| Animation | +$0.12 (plus rigging) |

Failed runs are not charged.

### Also on SandBase

Related: `meshy/t3-preview/text-to-3d`, `meshy/7.1/image-to-3d`.

---
Machine-readable: [`catalog/models/meshy/t3-preview/image-to-3d.json`](../../../../catalog/models/meshy/t3-preview/image-to-3d.json) · Store page: https://www.sandbase.ai/model/meshy/t3-preview/image-to-3d
