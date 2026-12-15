# Vidu Q1 Text to Video API: pricing, parameters and code examples

`vidu/q1/text-to-video` · video generation model · Vidu · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.4 per run, depending on parameters · **Modes:** async

Vidu Q1 text-to-video generates a 5 second 1080p clip from a text prompt, in general or anime style.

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
  -d '{"model": "vidu/q1/text-to-video", "prompt": "In an ultra-realistic fashion photography style featuring light blue and pale amber tones, an astronaut in a spacesuit walks through the fog. The background consists of enchanting white and golden lights, creating a minimalist still life and an impressive panoramic scene."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vidu/q1/text-to-video', {'prompt': 'In an ultra-realistic fashion photography style featuring light blue and pale amber tones, an astronaut in a spacesuit walks through the fog. The background consists of enchanting white and golden lights, creating a minimalist still life and an impressive panoramic scene.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("vidu/q1/text-to-video", {
  "prompt": "In an ultra-realistic fashion photography style featuring light blue and pale amber tones, an astronaut in a spacesuit walks through the fog. The background consists of enchanting white and golden lights, creating a minimalist still life and an impressive panoramic scene."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "vidu/q1/text-to-video", sandbase.Params{
	"prompt": "In an ultra-realistic fashion photography style featuring light blue and pale amber tones, an astronaut in a spacesuit walks through the fog. The background consists of enchanting white and golden lights, creating a minimalist still life and an impressive panoramic scene.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Seed for the random number generator  |
| `style` | string |  | The style of output video one of: `general`, `anime`; default `"general"` |
| `prompt` | string | yes | Text prompt for video generation, max 1500 characters  |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `16:9`, `1:1`, `9:16`; default `"16:9"` |
| `movement_amplitude` | string |  | The movement amplitude of objects in the frame one of: `auto`, `small`, `medium`, `large`; default `"auto"` |

## Details

Vidu Q1 text-to-video generates a 5 second 1080p clip from a text prompt, in general or anime style.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `aspect_ratio` | `16:9` / `1:1` / `9:16` | `16:9` | Output frame shape. |
| `style` | `general` / `anime` | `general` | `general` or `anime`. |
| `seed` | integer | random | Fix it to compare prompt changes. |
| `movement_amplitude` | `auto` / `small` / `medium` / `large` | `auto` | How much the subject and camera move. |
### Billing
You pay a flat price per clip:
| Output | Price |
|---|---|
| 1 clip | $0.40 |
Failed runs are not charged.
### Prompting
- Describe subject, action, setting and camera in one or two sentences.
### Also on SandBase
Related: `vidu/q1/image-to-video`, `vidu/q1/reference-to-video`, `vidu/q1/start-end-to-video`, `vidu/q4/image-to-video`, `vidu/q3/text-to-video`.

---
Machine-readable: [`catalog/models/vidu/q1/text-to-video.json`](../../../../catalog/models/vidu/q1/text-to-video.json) · Store page: https://www.sandbase.ai/model/vidu/q1/text-to-video
