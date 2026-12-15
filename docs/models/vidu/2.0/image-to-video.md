# Vidu 2.0 Image to Video API: pricing, parameters and code examples

`vidu/2.0/image-to-video` · video generation model · Vidu · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.3 per run, depending on parameters · **Modes:** async

Vidu 2.0 image-to-video animates a first-frame image into a 4 second clip from a text prompt, with adjustable motion strength.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.3 |

Formula: `0.30`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vidu/2.0/image-to-video", "prompt": "A stylish woman walks down a Tokyo street filled with warm glowing neon and animated city signage. She wears a black leather jacket, a long red dress, and black boots, and carries a black purse.", "image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/image-to-video/input_image_0.webp"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vidu/2.0/image-to-video', {'prompt': 'A stylish woman walks down a Tokyo street filled with warm glowing neon and animated city signage. She wears a black leather jacket, a long red dress, and black boots, and carries a black purse.', 'image': 'https://static.sandbase.ai/examples/shengshu/vidu/2.0/image-to-video/input_image_0.webp'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("vidu/2.0/image-to-video", {
  "prompt": "A stylish woman walks down a Tokyo street filled with warm glowing neon and animated city signage. She wears a black leather jacket, a long red dress, and black boots, and carries a black purse.",
  "image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/image-to-video/input_image_0.webp"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "vidu/2.0/image-to-video", sandbase.Params{
	"prompt": "A stylish woman walks down a Tokyo street filled with warm glowing neon and animated city signage. She wears a black leather jacket, a long red dress, and black boots, and carries a black purse.",
	"image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/image-to-video/input_image_0.webp",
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
| `movement_amplitude` | string |  | The movement amplitude of objects in the frame one of: `auto`, `small`, `medium`, `large`; default `"auto"` |

## Details

Vidu 2.0 image-to-video animates a first-frame image into a 4 second clip from a text prompt, with adjustable motion strength.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `seed` | integer | random | Fix it to compare prompt changes. |
| `movement_amplitude` | `auto` / `small` / `medium` / `large` | `auto` | How much the subject and camera move. |
### Billing
You pay a flat price per image:
| Output | Price |
|---|---|
| 1 image | $0.30 |
Failed runs are not charged.
### Prompting
- Describe the motion and camera in one or two sentences.
### Also on SandBase
Related: `vidu/2.0/reference-to-image`, `vidu/2.0/reference-to-video`, `vidu/2.0/start-end-to-video`, `vidu/q4/image-to-video`, `vidu/q3/text-to-video`.

---
Machine-readable: [`catalog/models/vidu/2.0/image-to-video.json`](../../../../catalog/models/vidu/2.0/image-to-video.json) · Store page: https://www.sandbase.ai/model/vidu/2.0/image-to-video
