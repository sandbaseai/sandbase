# Vidu 2.0 Reference to Video API: pricing, parameters and code examples

`vidu/2.0/reference-to-video` · video generation model · Vidu · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.4 per run, depending on parameters · **Modes:** async

Vidu 2.0 reference-to-video generates a 4 second clip that keeps the subjects of one or more reference images, guided by a text prompt.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.4 |

Formula: `0.40`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vidu/2.0/reference-to-video", "prompt": "The little devil is looking at the apple on the beach and walking around it.", "reference_image_urls": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/reference-to-video/input_reference_image_urls_0.png"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vidu/2.0/reference-to-video', {'prompt': 'The little devil is looking at the apple on the beach and walking around it.', 'reference_image_urls': 'https://static.sandbase.ai/examples/shengshu/vidu/2.0/reference-to-video/input_reference_image_urls_0.png'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("vidu/2.0/reference-to-video", {
  "prompt": "The little devil is looking at the apple on the beach and walking around it.",
  "reference_image_urls": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/reference-to-video/input_reference_image_urls_0.png"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "vidu/2.0/reference-to-video", sandbase.Params{
	"prompt": "The little devil is looking at the apple on the beach and walking around it.",
	"reference_image_urls": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/reference-to-video/input_reference_image_urls_0.png",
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
| `movement_amplitude` | string |  | The movement amplitude of objects in the frame one of: `auto`, `small`, `medium`, `large`; default `"auto"` |
| `reference_image_urls` | array | yes | URLs of the reference images to use for consistent subject appearance  |

## Details

Vidu 2.0 reference-to-video generates a 4 second clip that keeps the subjects of one or more reference images, guided by a text prompt.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `aspect_ratio` | `16:9` / `1:1` / `9:16` | `16:9` | Output frame shape. |
| `seed` | integer | random | Fix it to compare prompt changes. |
| `movement_amplitude` | `auto` / `small` / `medium` / `large` | `auto` | How much the subject and camera move. |
| `reference_image_urls` | array, required | — | Reference image URLs; the subjects are kept in the output (up to 7; 4 when videos are given). |
### Billing
You pay a flat price per clip:
| Output | Price |
|---|---|
| 1 clip | $0.40 |
Failed runs are not charged.
### Prompting
- Use clean reference images of each subject and describe how they interact.
### Also on SandBase
Related: `vidu/2.0/image-to-video`, `vidu/2.0/reference-to-image`, `vidu/2.0/start-end-to-video`, `vidu/q4/image-to-video`, `vidu/q3/text-to-video`.

---
Machine-readable: [`catalog/models/vidu/2.0/reference-to-video.json`](../../../../catalog/models/vidu/2.0/reference-to-video.json) · Store page: https://www.sandbase.ai/model/vidu/2.0/reference-to-video
