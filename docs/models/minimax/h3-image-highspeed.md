# MiniMax H3 Image Highspeed Text to Image API: pricing, parameters and code examples

`minimax/h3-image-highspeed` · image generation model · MiniMax · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.039 to $0.13 per run, depending on parameters · **Modes:** async

MiniMax H3 Image Highspeed is the faster version of MiniMax's H3 image generation model, with the same prompt enhancement, aspect ratios from 1:3 to 3:1 and 1K, 2K or 4K output at lower latency.

## Pricing

- Depends on parameters (`params.resolution`).

| parameters | USD |
|---|---|
| resolution="1k" | 0.039 |
| resolution="2k" | 0.039 |
| resolution="4k" | 0.13 |

Formula: `((params.resolution ?? "1k") == "4k" ? 0.13 : 0.039)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "minimax/h3-image-highspeed", "prompt": "A rustic farm-to-table feast on a weathered wooden table, overhead food photograph, warm side light"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('minimax/h3-image-highspeed', {'prompt': 'A rustic farm-to-table feast on a weathered wooden table, overhead food photograph, warm side light'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("minimax/h3-image-highspeed", {
  "prompt": "A rustic farm-to-table feast on a weathered wooden table, overhead food photograph, warm side light"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "minimax/h3-image-highspeed", sandbase.Params{
	"prompt": "A rustic farm-to-table feast on a weathered wooden table, overhead food photograph, warm side light",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prompt` | string | yes | The text prompt to generate an image from. default `"A rustic farm-to-table feast on a weathered wooden table, overhead food photograph, warm side light"` |
| `resolution` | string |  | Output resolution tier: 1k (about 1 MP), 2k (about 4 MP) or 4k (about 16 MP). one of: `1k`, `2k`, `4k`; default `"1k"` |
| `aspect_ratio` | string |  | Output aspect ratio. one of: `21:9`, `16:9`, `2:1`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `1:2`, `9:16` …; default `"1:1"` |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`, `webp`; default `"png"` |

---
Machine-readable: [`catalog/models/minimax/h3-image-highspeed.json`](../../../catalog/models/minimax/h3-image-highspeed.json) · Store page: https://www.sandbase.ai/model/minimax/h3-image-highspeed
