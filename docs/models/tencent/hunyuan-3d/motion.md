# Hunyuan 3D Motion API: pricing, parameters and code examples

`tencent/hunyuan-3d/motion` · image generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.2 per call · **Modes:** async

Hunyuan 3D Motion by Tencent generates a 3D human animation from a text prompt and returns it as an FBX on a built-in humanoid rig, 1 to 12 seconds long.

## Pricing

- **$0.2 per call** (USD)

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hunyuan-3d/motion", "duration": 4, "prompt": "A person walks forward, then waves with the right hand"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/hunyuan-3d/motion', {'duration': 4, 'prompt': 'A person walks forward, then waves with the right hand'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tencent/hunyuan-3d/motion", {
  "duration": 4,
  "prompt": "A person walks forward, then waves with the right hand"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tencent/hunyuan-3d/motion", sandbase.Params{
	"duration": 4,
	"prompt": "A person walks forward, then waves with the right hand",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prompt` | string | yes | Motion description, up to 128 characters.  |
| `duration` | integer |  | Length of the motion in seconds, 1 to 12. default `5`; range 1–12 |
| `enable_mesh` | boolean |  | Include the skinned character mesh in the FBX; false returns the skeleton animation only. default `true` |
| `enable_rewrite` | boolean |  | Expand the prompt before generating. default `false` |
| `enable_duration_est` | boolean |  | Let the model choose a duration that fits the prompt. default `false` |

## Details

Hunyuan 3D Motion by Tencent generates a 3D human animation from a text prompt and returns it as an FBX on a built-in humanoid rig, 1 to 12 seconds long.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Motion description, up to 128 characters. |
| `duration` | integer 1-12 | `5` | Length of the motion in seconds, 1 to 12. |
| `enable_duration_est` | boolean | `false` | Let the model choose a duration that fits the prompt. |
| `enable_rewrite` | boolean | `false` | Expand the prompt before generating. |
| `enable_mesh` | boolean | `true` | Include the skinned character mesh in the FBX; false returns the skeleton animation only. |
### Output
- `url`: Animated FBX.
### Billing
$0.20 per run (10 Tencent Hy3D credits). Failed runs are not charged.

---
Machine-readable: [`catalog/models/tencent/hunyuan-3d/motion.json`](../../../../catalog/models/tencent/hunyuan-3d/motion.json) · Store page: https://www.sandbase.ai/model/tencent/hunyuan-3d/motion
