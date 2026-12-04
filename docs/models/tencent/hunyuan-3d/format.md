# Hunyuan 3D Format API: pricing, parameters and code examples

`tencent/hunyuan-3d/format` · image generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.1 per call · **Modes:** async

Hunyuan 3D Format by Tencent converts an FBX or GLB model, or a zipped OBJ, to STL, USDZ, FBX, OBJ or GLB, or renders it as an MP4 or GIF turntable.

## Pricing

- **$0.1 per call** (USD)

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hunyuan-3d/format", "format": "STL", "model_url": "https://static.sandbase.ai/examples/092341e0-2ef8-44e1-b1b4-7cff7715fe7e/input/5a32fb85-e309-4c63-99ef-954bd36bc4b4.glb"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/hunyuan-3d/format', {'format': 'STL', 'model_url': 'https://static.sandbase.ai/examples/092341e0-2ef8-44e1-b1b4-7cff7715fe7e/input/5a32fb85-e309-4c63-99ef-954bd36bc4b4.glb'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tencent/hunyuan-3d/format", {
  "format": "STL",
  "model_url": "https://static.sandbase.ai/examples/092341e0-2ef8-44e1-b1b4-7cff7715fe7e/input/5a32fb85-e309-4c63-99ef-954bd36bc4b4.glb"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tencent/hunyuan-3d/format", sandbase.Params{
	"format": "STL",
	"model_url": "https://static.sandbase.ai/examples/092341e0-2ef8-44e1-b1b4-7cff7715fe7e/input/5a32fb85-e309-4c63-99ef-954bd36bc4b4.glb",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `format` | string | yes | Target format. MP4 and GIF render a preview animation. one of: `STL`, `USDZ`, `FBX`, `OBJ`, `GLB`, `MP4`, `GIF` |
| `model_url` | string | yes | File or URL of the 3D model (FBX, GLB, or a ZIP containing an OBJ with its MTL and textures; up to 60 MB).  |

## Details

Hunyuan 3D Format by Tencent converts an FBX or GLB model, or a zipped OBJ, to STL, USDZ, FBX, OBJ or GLB, or renders it as an MP4 or GIF turntable.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | File or URL of the 3D model (FBX, GLB, or a ZIP containing an OBJ with its MTL and textures; up to 60 MB). |
| `format` | `STL` / `USDZ` / `FBX` / `OBJ` / `GLB` / `MP4` / `GIF`, required | — | Target format. MP4 and GIF render a preview animation. |
### Output
- `url`: Converted file.
### Billing
$0.10 per run (5 Tencent Hy3D credits). Failed runs are not charged.

---
Machine-readable: [`catalog/models/tencent/hunyuan-3d/format.json`](../../../../catalog/models/tencent/hunyuan-3d/format.json) · Store page: https://www.sandbase.ai/model/tencent/hunyuan-3d/format
