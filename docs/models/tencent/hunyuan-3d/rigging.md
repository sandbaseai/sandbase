# Hunyuan 3D Rigging API: pricing, parameters and code examples

`tencent/hunyuan-3d/rigging` · image generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.2 per call · **Modes:** async

Hunyuan 3D Rigging by Tencent adds a skeleton and skin weights to a human or animal model and returns a rigged FBX, optionally with a preset humanoid animation.

## Pricing

- **$0.2 per call** (USD)

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hunyuan-3d/rigging", "model_url": "https://static.sandbase.ai/examples/9262c380-6d64-404c-8c69-0b34e48fcf72/input/1f8ee955-be1e-45b9-ae79-00a9a2ca19d4.glb"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/hunyuan-3d/rigging', {'model_url': 'https://static.sandbase.ai/examples/9262c380-6d64-404c-8c69-0b34e48fcf72/input/1f8ee955-be1e-45b9-ae79-00a9a2ca19d4.glb'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tencent/hunyuan-3d/rigging", {
  "model_url": "https://static.sandbase.ai/examples/9262c380-6d64-404c-8c69-0b34e48fcf72/input/1f8ee955-be1e-45b9-ae79-00a9a2ca19d4.glb"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tencent/hunyuan-3d/rigging", sandbase.Params{
	"model_url": "https://static.sandbase.ai/examples/9262c380-6d64-404c-8c69-0b34e48fcf72/input/1f8ee955-be1e-45b9-ae79-00a9a2ca19d4.glb",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `model_url` | string | yes | File or URL of the model to rig (FBX or GLB, up to 60 MB). Humanoids should stand in an A-pose or T-pose without mounts, wings or loose clothing; animals should be a single biped, quadruped or bird in a simple pose.  |
| `motion_type` | integer |  | Optional preset animation for humanoids, 1 to 48 (for example 23-25 walk, 26-27 idle, 32-33 jog, 34 run, 21 backflip, 28 hip-hop dance). Not supported for animals. range 1–48 |

## Details

Hunyuan 3D Rigging by Tencent adds a skeleton and skin weights to a human or animal model and returns a rigged FBX, optionally with a preset humanoid animation.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | File or URL of the model to rig (FBX or GLB, up to 60 MB). Humanoids should stand in an A-pose or T-pose without mounts, wings or loose clothing; animals should be a single biped, quadruped or bird in a simple pose. |
| `motion_type` | integer 1-48 | — | Optional preset animation for humanoids, 1 to 48 (for example 23-25 walk, 26-27 idle, 32-33 jog, 34 run, 21 backflip, 28 hip-hop dance). Not supported for animals. |
### Output
- `url`: Rigged model (FBX).
### Billing
$0.20 per run (10 Tencent Hy3D credits). Failed runs are not charged.

---
Machine-readable: [`catalog/models/tencent/hunyuan-3d/rigging.json`](../../../../catalog/models/tencent/hunyuan-3d/rigging.json) · Store page: https://www.sandbase.ai/model/tencent/hunyuan-3d/rigging
