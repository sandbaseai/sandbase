# Meshy T3 Preview Text to 3D API: pricing, parameters and code examples

`meshy/t3-preview/text-to-3d` · image generation model · Meshy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.8 to $1.32 per run, depending on parameters · **Modes:** async

Meshy T3 Preview is Meshy's newest Smart Topology model. It builds a low-poly 3D model from a text prompt with native quad topology whose edge loops follow the shape, at a polycount you choose, for games and real-time pipelines. Triangle meshes are also available.

## Pricing

- Depends on parameters (`params.enable_animation`, `params.enable_rigging`, `params.texture_resolution`).

| parameters | USD |
|---|---|
| enable_animation=false, enable_rigging=false, texture_resolution="2k" | 0.8 |
| enable_animation=false, enable_rigging=false, texture_resolution="4k" | 0.8 |
| enable_animation=false, enable_rigging=false, texture_resolution="8k" | 1 |
| enable_animation=false, enable_rigging=true, texture_resolution="2k" | 1 |
| enable_animation=false, enable_rigging=true, texture_resolution="4k" | 1 |
| enable_animation=false, enable_rigging=true, texture_resolution="8k" | 1.2 |
| enable_animation=true, enable_rigging=false, texture_resolution="2k" | 1.12 |
| enable_animation=true, enable_rigging=false, texture_resolution="4k" | 1.12 |
| enable_animation=true, enable_rigging=false, texture_resolution="8k" | 1.32 |
| enable_animation=true, enable_rigging=true, texture_resolution="2k" | 1.12 |
| enable_animation=true, enable_rigging=true, texture_resolution="4k" | 1.12 |
| enable_animation=true, enable_rigging=true, texture_resolution="8k" | 1.32 |

Formula: `0.8 + (((params.enable_rigging ?? false) || (params.enable_animation ?? false)) ? 0.2 : 0.0) + ((params.enable_animation ?? false) ? 0.12 : 0.0) + ((params.texture_resolution ?? "2k") == "8k" ? 0.2 : 0.0)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meshy/t3-preview/text-to-3d", "prompt": "a stylized low-poly treasure chest with iron bands"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meshy/t3-preview/text-to-3d', {'prompt': 'a stylized low-poly treasure chest with iron bands'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("meshy/t3-preview/text-to-3d", {
  "prompt": "a stylized low-poly treasure chest with iron bands"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "meshy/t3-preview/text-to-3d", sandbase.Params{
	"prompt": "a stylized low-poly treasure chest with iron bands",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Seed for reproducible results.  |
| `prompt` | string | yes | Describe what kind of object the 3D model is. Maximum 800 characters.  |
| `topology` | string |  | Face type of the mesh. quad (default) makes a quad-dominant mesh; OBJ and FBX keep the quads, GLB/STL/USDZ split them into triangles. triangle makes a triangle mesh. one of: `quad`, `triangle`; default `"quad"` |
| `auto_size` | boolean |  | Estimate the object's real-world height and scale the model to it. The origin goes to the bottom unless origin_at is set. default `false` |
| `origin_at` | string |  | Where to place the model origin. one of: `bottom`, `center` |
| `pose_mode` | string |  | a-pose, t-pose or empty for none. one of: `a-pose`, `t-pose`, ``; default `""` |
| `enable_pbr` | boolean |  | Generate PBR maps (metallic, roughness, normal). default `false` |
| `texture_image` | string |  | Image URL to guide texturing.  |
| `enable_rigging` | boolean |  | Rig the model as a humanoid character (+$0.20). default `false` |
| `texture_prompt` | string |  | Text prompt to guide texturing.  |
| `enable_animation` | boolean |  | Apply an animation preset; requires enable_rigging (+$0.12). default `false` |
| `target_polycount` | integer |  | Number of faces to aim for: 100–15,000 quads (default 7,500) with quad topology, or 100–30,000 triangles (default 15,000) with triangle topology. range 100–30000 |
| `texture_resolution` | string |  | Base color texture resolution. 8k costs $0.20 more. one of: `2k`, `4k`, `8k`; default `"2k"` |

## Details

Meshy T3 Preview is Meshy's newest Smart Topology model. It turns a text prompt into a low-poly, textured 3D model with native quad topology: edge loops follow the shape, so the mesh is ready to edit, subdivide and rig in game and real-time pipelines. Triangle meshes are also available.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Describe the object, up to 800 characters. |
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
| `seed` | integer | — | Fixed seed for repeatable results. |

### Output

`url` is a GLB file; `thumbnail` is a 512×512 preview. With rigging or animation, `rigged_glb` and `animation_glb` are also returned.

### Billing

| Option | Price |
|---|---|
| Textured model (2K or 4K) | $0.80 |
| Textured model, 8K | $1.00 |
| Rigging | +$0.20 |
| Animation | +$0.12 (plus rigging) |

Failed runs are not charged.

### Also on SandBase

Related: `meshy/t3-preview/image-to-3d`, `meshy/7.1/text-to-3d`.

---
Machine-readable: [`catalog/models/meshy/t3-preview/text-to-3d.json`](../../../../catalog/models/meshy/t3-preview/text-to-3d.json) · Store page: https://www.sandbase.ai/model/meshy/t3-preview/text-to-3d
