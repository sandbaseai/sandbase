# PixVerse V5 Effects API: pricing, parameters and code examples

`pixverse/v5/effects` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.225 to $1.2 per run, depending on parameters · **Modes:** async

PixVerse V5 effects turns a photo into a 5 or 8 second clip using one of 99 preset effect templates, at 360p to 1080p.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=5, resolution="360p" | 0.225 |
| duration=5, resolution="540p" | 0.225 |
| duration=5, resolution="720p" | 0.3 |
| duration=5, resolution="1080p" | 0.6 |
| duration=8, resolution="360p" | 0.45 |
| duration=8, resolution="540p" | 0.45 |
| duration=8, resolution="720p" | 0.6 |
| duration=8, resolution="1080p" | 1.2 |

Formula: `((params.resolution ?? "720p") == "1080p" ? 0.60 : (params.resolution ?? "720p") == "720p" ? 0.30 : 0.225) * ((params.duration ?? 5) == 8 ? 2.0 : 1.0)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/v5/effects", "effect": "Holy Wings", "image": "https://static.sandbase.ai/examples/3c1f5d4a-8e90-4db9-90d5-128eff4367a3/input/4d2cefa5-e34d-4a61-a043-e2defcb9051b.jpg"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/v5/effects', {'effect': 'Holy Wings', 'image': 'https://static.sandbase.ai/examples/3c1f5d4a-8e90-4db9-90d5-128eff4367a3/input/4d2cefa5-e34d-4a61-a043-e2defcb9051b.jpg'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pixverse/v5/effects", {
  "effect": "Holy Wings",
  "image": "https://static.sandbase.ai/examples/3c1f5d4a-8e90-4db9-90d5-128eff4367a3/input/4d2cefa5-e34d-4a61-a043-e2defcb9051b.jpg"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pixverse/v5/effects", sandbase.Params{
	"effect": "Holy Wings",
	"image": "https://static.sandbase.ai/examples/3c1f5d4a-8e90-4db9-90d5-128eff4367a3/input/4d2cefa5-e34d-4a61-a043-e2defcb9051b.jpg",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string | yes | Optional URL of the image to use as the first frame. If not provided, generates from text  |
| `effect` | string | yes | The effect to apply to the video one of: `Kiss Me AI`, `Kiss`, `Muscle Surge`, `Warmth of Jesus`, `Anything, Robot`, `The Tiger Touch`, `Hug`, `Holy Wings`, `Microwave`, `Zombie Mode`, `Squid Game`, `Baby Face` … |
| `duration` | integer |  | The duration of the generated video in seconds one of: `5`, `8`; default `5` |
| `resolution` | string |  | The resolution of the generated video. one of: `360p`, `540p`, `720p`, `1080p`; default `"720p"` |

## Details

PixVerse V5 effects turns a photo into a 5 or 8 second clip using one of 99 preset effect templates, at 360p to 1080p.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image URL, required | — | Photo of the subject. JPEG, PNG, or WebP URL. |
| `effect` | string, 99 options, required | — | Effect template name. |
| `resolution` | `360p` / `540p` / `720p` / `1080p` | `720p` | Sets the price tier. |
| `duration` | `5` / `8` | 5 | Output length in seconds. |
### Billing
You pay per clip; the price depends on resolution and duration:
| Output | 360p | 540p | 720p | 1080p |
|---|---|---|---|---|
| 5s (default) | $0.225 | $0.225 | $0.30 | $0.60 |
| 8s | $0.45 | $0.45 | $0.60 | — |
1080p supports up to 5 seconds.
Failed runs are not charged.
### Prompting
- Use a clear, front-facing photo of the subject; the effect template drives the motion.
### Also on SandBase
Related: `pixverse/v5/image-to-video`, `pixverse/v5/text-to-video`, `pixverse/v5/transition`, `pixverse/v6/image-to-video`, `pixverse/v6/text-to-video`.

---
Machine-readable: [`catalog/models/pixverse/v5/effects.json`](../../../../catalog/models/pixverse/v5/effects.json) · Store page: https://www.sandbase.ai/model/pixverse/v5/effects
