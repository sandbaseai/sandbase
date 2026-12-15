# Vidu Q2 Text to Image API: pricing, parameters and code examples

`vidu/q2/text-to-image` · image generation model · Vidu · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.1 per run, depending on parameters · **Modes:** async

Vidu Q2 text-to-image generates an image from a text prompt in 16:9, 9:16 or 1:1.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.1 |

Formula: `0.10`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vidu/q2/text-to-image", "prompt": "A majestic dragon perches on the mountaintop, its eyes fixed intently on a small baby dragon."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vidu/q2/text-to-image', {'prompt': 'A majestic dragon perches on the mountaintop, its eyes fixed intently on a small baby dragon.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("vidu/q2/text-to-image", {
  "prompt": "A majestic dragon perches on the mountaintop, its eyes fixed intently on a small baby dragon."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "vidu/q2/text-to-image", sandbase.Params{
	"prompt": "A majestic dragon perches on the mountaintop, its eyes fixed intently on a small baby dragon.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Random seed for generation  |
| `prompt` | string | yes | Text prompt for video generation, max 1500 characters  |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `16:9`, `1:1`, `9:16`; default `"16:9"` |

## Details

Vidu Q2 text-to-image generates an image from a text prompt in 16:9, 9:16 or 1:1.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `aspect_ratio` | `16:9` / `1:1` / `9:16` | `16:9` | Output frame shape. |
| `seed` | integer | random | Fix it to compare prompt changes. |
### Billing
You pay a flat price per image:
| Output | Price |
|---|---|
| 1 image | $0.10 |
Failed runs are not charged.
### Prompting
- Describe subject, setting, lighting and style in one or two sentences.
### Also on SandBase
Related: `vidu/q2/image-to-video/pro`, `vidu/q2/image-to-video/turbo`, `vidu/q2/reference-to-image`, `vidu/q4/image-to-video`, `vidu/q3/text-to-video`.

---
Machine-readable: [`catalog/models/vidu/q2/text-to-image.json`](../../../../catalog/models/vidu/q2/text-to-image.json) · Store page: https://www.sandbase.ai/model/vidu/q2/text-to-image
