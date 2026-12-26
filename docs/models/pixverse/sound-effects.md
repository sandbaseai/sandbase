# PixVerse Sound Effects API: pricing, parameters and code examples

`pixverse/sound-effects` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.6 per call · **Modes:** async

PixVerse Sound Effects generates a soundtrack of effects and ambience for a silent or existing video, optionally guided by a text prompt and mixed with the original audio.

## Pricing

- Depends on parameters (`params.video`, `usage.duration`).

Formula: `Math.ceil((usage.duration ?? media_duration(params.video) ?? 30.0) / 5.0) * 0.10`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/sound-effects", "prompt": "crunching snow footsteps, cold wind, distant birds", "video": "https://static.sandbase.ai/examples/267a0794-2d9b-44fe-afe4-f820e49b3e03/input/e31723d2-700a-4a72-a9bb-3d57f46ec56d.mp4"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/sound-effects', {'prompt': 'crunching snow footsteps, cold wind, distant birds', 'video': 'https://static.sandbase.ai/examples/267a0794-2d9b-44fe-afe4-f820e49b3e03/input/e31723d2-700a-4a72-a9bb-3d57f46ec56d.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pixverse/sound-effects", {
  "prompt": "crunching snow footsteps, cold wind, distant birds",
  "video": "https://static.sandbase.ai/examples/267a0794-2d9b-44fe-afe4-f820e49b3e03/input/e31723d2-700a-4a72-a9bb-3d57f46ec56d.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pixverse/sound-effects", sandbase.Params{
	"prompt": "crunching snow footsteps, cold wind, distant birds",
	"video": "https://static.sandbase.ai/examples/267a0794-2d9b-44fe-afe4-f820e49b3e03/input/e31723d2-700a-4a72-a9bb-3d57f46ec56d.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `video` | string | yes | URL of the input video to add sound effects to  |
| `prompt` | string |  | Description of the sound effect to generate. If empty, a random sound effect will be generated default `""` |
| `original_sound_switch` | boolean |  | Whether to keep the original audio from the video default `false` |

## Details

PixVerse Sound Effects generates a soundtrack of effects and ambience for a silent or existing video, optionally guided by a text prompt and mixed with the original audio.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string | — | Text instruction. |
| `video` | video URL, required | — | Input video URL. |
| `original_sound_switch` | boolean | false | Keep the input video's original audio. |
### Billing
You pay $0.10 per started 5 seconds of input video:
| Video length | Price |
|---|---|
| 5s | $0.10 |
| 10s | $0.20 |
| 30s | $0.60 |
Failed runs are not charged.
### Prompting
- Name the sounds you want ("rain on a tin roof, distant thunder"); leave `prompt` empty to let the model choose.
### Also on SandBase
Related: `pixverse/v6/image-to-video`, `pixverse/v6/text-to-video`.

---
Machine-readable: [`catalog/models/pixverse/sound-effects.json`](../../../catalog/models/pixverse/sound-effects.json) · Store page: https://www.sandbase.ai/model/pixverse/sound-effects
