# Nano Banana 3 Segment API: pricing, parameters and code examples

`google/nano-banana-3/segment` · image generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.0336 to $0.3402 per run, depending on parameters · **Modes:** async

Nano Banana 3 Segment cuts a described object out of an image onto a transparent background with Google's Nano Banana 3, keeping it at its original position on the full canvas for recompositing.

## Pricing

- Depends on parameters (`params.resolution`).

| parameters | USD |
|---|---|
| resolution="1k" | 0.0336 |
| resolution="2k" | 0.0504 |
| resolution="4k" | 0.113 |
| resolution="8k" | 0.3402 |

Formula: `((params.resolution ?? "2k") == "8k" ? 0.3402 : (params.resolution ?? "2k") == "4k" ? 0.113 : (params.resolution ?? "2k") == "1k" ? 0.0336 : 0.0504)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/nano-banana-3/segment", "image": "https://static.sandbase.ai/examples/1955d4cd-bdd5-478c-a820-dcbbce8cf291/input/89a28468-778c-4651-ba71-0da5966893bd.jpg", "prompt": "the butterfly"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/nano-banana-3/segment', {'image': 'https://static.sandbase.ai/examples/1955d4cd-bdd5-478c-a820-dcbbce8cf291/input/89a28468-778c-4651-ba71-0da5966893bd.jpg', 'prompt': 'the butterfly'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("google/nano-banana-3/segment", {
  "image": "https://static.sandbase.ai/examples/1955d4cd-bdd5-478c-a820-dcbbce8cf291/input/89a28468-778c-4651-ba71-0da5966893bd.jpg",
  "prompt": "the butterfly"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "google/nano-banana-3/segment", sandbase.Params{
	"image": "https://static.sandbase.ai/examples/1955d4cd-bdd5-478c-a820-dcbbce8cf291/input/89a28468-778c-4651-ba71-0da5966893bd.jpg",
	"prompt": "the butterfly",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string | yes | URL of the input image.  |
| `prompt` | string | yes | What to extract, for example "red car" or "the woman on the left". Only the object description is needed; the extraction instructions are added for you.  |
| `resolution` | string |  | Output resolution tier. Tiers are by pixel area; the output keeps the input aspect ratio. one of: `1k`, `2k`, `4k`, `8k`; default `"2k"` |

## Details

Cut one described object out of an image onto a transparent background with Nano Banana 3. The cutout stays at its original position on the full canvas, so it can be laid back over the source.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image URL, required | — | Source image. |
| `prompt` | string, required | — | What to extract, for example `red car` or `the woman on the left`. Up to 300 characters. |
| `resolution` | `1k` / `2k` / `4k` / `8k` | `2k` | Output tier by pixel area. The output keeps the input aspect ratio. |
### Billing
| Resolution | Price |
|---|---|
| 1K | $0.0336 |
| 2K (default) | $0.0504 |
| 4K | $0.113 |
| 8K | $0.3402 |
Failed runs are not charged.
### Prompting
- Name the object the way you would point it out to a person; add position or color when the scene has several similar objects.
### Limits
- One object per request. Run again for each additional object.
- The cutout is generated, not a pixel mask: check edges and fine details such as hair.
### Also on SandBase
- `google/nano-banana-3/edit`, `google/nano-banana-3/upscale`, `google/nano-banana-3/dense-perception`.

---
Machine-readable: [`catalog/models/google/nano-banana-3/segment.json`](../../../../catalog/models/google/nano-banana-3/segment.json) · Store page: https://www.sandbase.ai/model/google/nano-banana-3/segment
