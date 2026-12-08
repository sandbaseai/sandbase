# Meshy 7.5 Text to 3D API: pricing, parameters and code examples

`meshy/7.5/text-to-3d` · image generation model · Meshy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $1.2 to $1.6 per run, depending on parameters · **Modes:** async

Meshy 7.5 generates a textured, optionally rigged and animated 3D model from a text prompt. Optionally also returns a game-ready low-poly model with UVs and a baked normal map.

## Pricing

- Depends on parameters (`params.add_low_poly`, `params.enable_animation`, `params.enable_rigging`, `params.geometry_resolution`, `params.texture_resolution`).

| parameters | USD |
|---|---|
| defaults | 1.2 |
| add_low_poly=false | 1.2 |
| add_low_poly=true | 1.6 |
| enable_animation=false | 1.2 |
| enable_animation=true | 1.52 |
| enable_rigging=false | 1.2 |
| enable_rigging=true | 1.4 |
| geometry_resolution="standard" | 1.2 |
| geometry_resolution="2k" | 1.4 |
| geometry_resolution="4k" | 1.4 |
| texture_resolution="2k" | 1.2 |
| texture_resolution="4k" | 1.2 |
| texture_resolution="8k" | 1.4 |

Formula: `1.2 + ((params.geometry_resolution ?? "standard") != "standard" ? 0.2 : 0.0) + (((params.enable_rigging ?? false) || (params.enable_animation ?? false)) ? 0.2 : 0.0) + ((params.enable_animation ?? false) ? 0.12 : 0.0) + ((params.texture_resolution ?? "2k") == "8k" ? 0.2 : 0.0) + ((params.add_low_poly ?? false) ? 0.4 : 0.0)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meshy/7.5/text-to-3d", "prompt": "A rustic, antique wooden treasure chest with a curved, domed lid, constructed from weathered, dark brown planks exhibiting prominent wood grain and subtle distress. It'\''s heavily reinforced with broad, dark grey, oxidized metal bands secured by numerous circular rivets. Ornate, dark iron decorative elements featuring swirling foliate patterns and dragon motifs adorn the corners and lid. A prominent, circular, intricately carved metal lock plate with a central keyhole dominates the front, flanked by two large, dark metallic pull rings."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meshy/7.5/text-to-3d', {'prompt': "A rustic, antique wooden treasure chest with a curved, domed lid, constructed from weathered, dark brown planks exhibiting prominent wood grain and subtle distress. It's heavily reinforced with broad, dark grey, oxidized metal bands secured by numerous circular rivets. Ornate, dark iron decorative elements featuring swirling foliate patterns and dragon motifs adorn the corners and lid. A prominent, circular, intricately carved metal lock plate with a central keyhole dominates the front, flanked by two large, dark metallic pull rings."})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("meshy/7.5/text-to-3d", {
  "prompt": "A rustic, antique wooden treasure chest with a curved, domed lid, constructed from weathered, dark brown planks exhibiting prominent wood grain and subtle distress. It's heavily reinforced with broad, dark grey, oxidized metal bands secured by numerous circular rivets. Ornate, dark iron decorative elements featuring swirling foliate patterns and dragon motifs adorn the corners and lid. A prominent, circular, intricately carved metal lock plate with a central keyhole dominates the front, flanked by two large, dark metallic pull rings."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "meshy/7.5/text-to-3d", sandbase.Params{
	"prompt": "A rustic, antique wooden treasure chest with a curved, domed lid, constructed from weathered, dark brown planks exhibiting prominent wood grain and subtle distress. It's heavily reinforced with broad, dark grey, oxidized metal bands secured by numerous circular rivets. Ornate, dark iron decorative elements featuring swirling foliate patterns and dragon motifs adorn the corners and lid. A prominent, circular, intricately carved metal lock plate with a central keyhole dominates the front, flanked by two large, dark metallic pull rings.",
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
| `topology` | string |  | quad for smooth surfaces, triangle for detail. one of: `quad`, `triangle`; default `"triangle"` |
| `auto_size` | boolean |  | Estimate the object's real-world height and scale the model to it. The origin goes to the bottom unless origin_at is set. default `false` |
| `origin_at` | string |  | Where to place the model origin. one of: `bottom`, `center` |
| `pose_mode` | string |  | a-pose, t-pose or empty for none. one of: `a-pose`, `t-pose`, ``; default `""` |
| `enable_pbr` | boolean |  | Generate PBR maps (metallic, roughness, normal). default `false` |
| `model_type` | string |  | Model type. Only standard is supported by Meshy 7.5; use Meshy T2 / T2.5 for Smart Topology meshes. one of: `standard`; default `"standard"` |
| `add_low_poly` | boolean |  | Also generate a game-ready low-poly model with UVs and a baked normal map (+$0.40). Returned as an extra output. default `false` |
| `symmetry_mode` | string |  | Deprecated by Meshy (2026-05-11): accepted for compatibility and ignored. one of: `off`, `auto`, `on`; default `"auto"` |
| `texture_image` | string |  | Image URL to guide texturing.  |
| `enable_rigging` | boolean |  | Rig the model as a humanoid character (+$0.20). default `false` |
| `texture_prompt` | string |  | Text prompt to guide texturing.  |
| `low_poly_detail` | string |  | How many faces the low-poly model keeps. Requires add_low_poly. one of: `high`, `low`; default `"low"` |
| `remove_lighting` | boolean |  | Remove baked highlights and shadows from the base color texture. Takes effect with the Meshy 6 texture model.  |
| `enable_animation` | boolean |  | Apply an animation preset; requires enable_rigging (+$0.12). default `false` |
| `target_polycount` | integer |  | Target polygon count (100–300,000). default `30000`; range 100–300000 |
| `texture_resolution` | string |  | Base color texture resolution. 8k costs $0.20 more. one of: `2k`, `4k`, `8k`; default `"2k"` |
| `geometry_resolution` | string |  | Geometry resolution. one of: `standard`, `2k`, `4k`; default `"standard"` |
| `low_poly_target_formats` | array |  | File formats of the low-poly model. Requires add_low_poly.  |

## Details

Meshy 7.5 turns a text prompt into a textured 3D model, optionally rigged and animated.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 800 characters. |
| `seed` | integer | random | Fix it to compare prompt changes. |
| `texture_prompt` | string | — | Optional texture description. |
| `pose_mode` | `a-pose` / `t-pose` / `` | — | Force an A- or T-pose. |
| `symmetry_mode` | `off` / `auto` / `on` | `auto` | Enforce symmetry. |
| `enable_animation` | boolean | false | Add a walk/run animation (requires rigging). |
| `enable_pbr` | boolean | false | PBR texture maps. |
| `target_polycount` | integer 100–300000 | 30000 | Target polygon count. |
| `topology` | `quad` / `triangle` | `triangle` | Quad or triangle mesh. |
| `model_type` | `standard` | `standard` | Only `standard` is supported; use Meshy T2 / T2.5 for Smart Topology meshes. |
| `enable_rigging` | boolean | false | Add a humanoid rig. |
| `geometry_resolution` | `standard` / `2k` / `4k` | `standard` | Mesh detail; higher tiers cost more. |
| `texture_image` | image URL | — | Optional texture reference image. |

| `texture_resolution` | `2k` / `4k` / `8k` | `"2k"` | Base color texture resolution. 8k costs $0.20 more. |
| `auto_size` | boolean | `false` | Estimate the object's real-world height and scale the model to it. The origin goes to the bottom unless origin_at is set. |
| `origin_at` | `bottom` / `center` | — | Where to place the model origin. |
| `remove_lighting` | boolean | — | Remove baked highlights and shadows from the base color texture. Takes effect with the Meshy 6 texture model. |
| `add_low_poly` | boolean | false | Also return a low-poly model with UVs and a baked normal map. Adds $0.40. |
| `low_poly_detail` | `high` / `low` | `low` | Face budget of the low-poly model. |
| `low_poly_target_formats` | `glb` / `fbx` / `usdz` list | `glb` | Low-poly file formats. |

### Billing
$1.20 per textured model; 2K or 4K geometry adds $0.20; rigging adds $0.20 and animation (includes rigging) another $0.12.
| Request | Price |
|---|---|
| Textured | $1.20 |
| Textured, 2K or 4K geometry | $1.40 |
| Textured + rig + animation | $1.52 |
8k textures add $0.20 (textured requests only).
Low-poly model (`add_low_poly`) adds $0.40; if it cannot be made the task still succeeds and the surcharge is refunded. Failed runs are not charged.
### Prompting

- Describe or show one object; plain backgrounds work best.

### Also on SandBase

Other Meshy 7.5 endpoints: `meshy/7.5/image-to-3d`, `meshy/7.5/multi-image-to-3d`.

---
Machine-readable: [`catalog/models/meshy/7.5/text-to-3d.json`](../../../../catalog/models/meshy/7.5/text-to-3d.json) · Store page: https://www.sandbase.ai/model/meshy/7.5/text-to-3d
