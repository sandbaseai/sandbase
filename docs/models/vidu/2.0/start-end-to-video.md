# Vidu 2.0 Start-End to Video API: pricing, parameters and code examples

`vidu/2.0/start-end-to-video` · video generation model · Vidu · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.2 per run, depending on parameters · **Modes:** async

Vidu 2.0 start-end-to-video generates a 4 second clip that moves from a start frame to an end frame, guided by a text prompt.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.2 |

Formula: `0.20`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vidu/2.0/start-end-to-video", "prompt": "Transform the car frame into a complete vehicle.", "image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/start-end-to-video/input_image_0.png", "end_image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/start-end-to-video/input_end_image_1.png"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vidu/2.0/start-end-to-video', {'prompt': 'Transform the car frame into a complete vehicle.', 'image': 'https://static.sandbase.ai/examples/shengshu/vidu/2.0/start-end-to-video/input_image_0.png', 'end_image': 'https://static.sandbase.ai/examples/shengshu/vidu/2.0/start-end-to-video/input_end_image_1.png'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("vidu/2.0/start-end-to-video", {
  "prompt": "Transform the car frame into a complete vehicle.",
  "image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/start-end-to-video/input_image_0.png",
  "end_image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/start-end-to-video/input_end_image_1.png"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "vidu/2.0/start-end-to-video", sandbase.Params{
	"prompt": "Transform the car frame into a complete vehicle.",
	"image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/start-end-to-video/input_image_0.png",
	"end_image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/start-end-to-video/input_end_image_1.png",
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
| `image` | string | yes | URL of the image to use as the first frame  |
| `prompt` | string | yes | Text prompt for video generation, max 1500 characters  |
| `end_image` | string | yes | URL of the image to use as the last frame  |
| `movement_amplitude` | string |  | The movement amplitude of objects in the frame one of: `auto`, `small`, `medium`, `large`; default `"auto"` |

## Details

Vidu 2.0 start-end-to-video generates a 4 second clip that moves from a start frame to an end frame, guided by a text prompt.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `end_image` | image URL, required | — | End frame image URL. |
| `seed` | integer | random | Fix it to compare prompt changes. |
| `movement_amplitude` | `auto` / `small` / `medium` / `large` | `auto` | How much the subject and camera move. |
### Billing
You pay a flat price per clip:
| Output | Price |
|---|---|
| 1 clip | $0.20 |
Failed runs are not charged.
### Prompting
- Use two frames with similar framing and describe how the scene changes between them.
### Also on SandBase
Related: `vidu/2.0/image-to-video`, `vidu/2.0/reference-to-image`, `vidu/2.0/reference-to-video`, `vidu/q4/image-to-video`, `vidu/q3/text-to-video`.

---
Machine-readable: [`catalog/models/vidu/2.0/start-end-to-video.json`](../../../../catalog/models/vidu/2.0/start-end-to-video.json) · Store page: https://www.sandbase.ai/model/vidu/2.0/start-end-to-video
