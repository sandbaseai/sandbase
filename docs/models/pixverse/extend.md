# PixVerse Extend API: pricing, parameters and code examples

`pixverse/extend` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.15 to $0.8 per run, depending on parameters · **Modes:** async

PixVerse Extend continues an existing video from its last frame, following a text prompt, using a selectable PixVerse model version at 360p to 1080p.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=5, resolution="360p" | 0.15 |
| duration=5, resolution="540p" | 0.15 |
| duration=5, resolution="720p" | 0.2 |
| duration=5, resolution="1080p" | 0.4 |
| duration=8, resolution="360p" | 0.3 |
| duration=8, resolution="540p" | 0.3 |
| duration=8, resolution="720p" | 0.4 |
| duration=8, resolution="1080p" | 0.8 |

Formula: `((params.resolution ?? "720p") == "1080p" ? 0.40 : (params.resolution ?? "720p") == "720p" ? 0.20 : 0.15) * ((params.duration ?? 5) == 8 ? 2.0 : 1.0)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/extend", "prompt": "The fox stops, lifts its head and howls as the sun rises higher", "video": "https://static.sandbase.ai/examples/ffd62049-8fce-4b44-95c0-054c226be8c2/input/d279665c-6139-4e62-a08b-063ae9ad7aea.mp4"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/extend', {'prompt': 'The fox stops, lifts its head and howls as the sun rises higher', 'video': 'https://static.sandbase.ai/examples/ffd62049-8fce-4b44-95c0-054c226be8c2/input/d279665c-6139-4e62-a08b-063ae9ad7aea.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pixverse/extend", {
  "prompt": "The fox stops, lifts its head and howls as the sun rises higher",
  "video": "https://static.sandbase.ai/examples/ffd62049-8fce-4b44-95c0-054c226be8c2/input/d279665c-6139-4e62-a08b-063ae9ad7aea.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pixverse/extend", sandbase.Params{
	"prompt": "The fox stops, lifts its head and howls as the sun rises higher",
	"video": "https://static.sandbase.ai/examples/ffd62049-8fce-4b44-95c0-054c226be8c2/input/d279665c-6139-4e62-a08b-063ae9ad7aea.mp4",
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
| `style` | string |  | The style of the extended video one of: `anime`, `3d_animation`, `clay`, `comic`, `cyberpunk` |
| `video` | string | yes | URL of the input video to extend  |
| `prompt` | string | yes | Prompt describing how to extend the video  |
| `duration` | integer |  | The duration of the generated video in seconds. 1080p videos are limited to 5 seconds one of: `5`, `8`; default `5` |
| `resolution` | string |  | The resolution of the generated video one of: `360p`, `540p`, `720p`, `1080p`; default `"720p"` |
| `model_version` | string |  | PixVerse model version used for the extension. Generated audio requires v6. one of: `v3.5`, `v4`, `v4.5`, `v5`, `v5.5`, `v5.6`, `v6`; default `"v4.5"` |
| `generate_audio_switch` | boolean |  | Enable audio generation (BGM, SFX, dialogue). Supported in v5.6+ models. default `false` |

## Details

PixVerse Extend continues an existing video from its last frame, following a text prompt, using a selectable PixVerse model version at 360p to 1080p.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `video` | video URL, required | — | Input video URL. |
| `resolution` | `360p` / `540p` / `720p` / `1080p` | `720p` | Sets the price tier. |
| `duration` | `5` / `8` | 5 | Output length in seconds. |
| `style` | `anime` / `3d_animation` / `clay` / `comic` / `cyberpunk` | — | Optional style preset. |
| `generate_audio_switch` | boolean | false | Generate audio with the video. Requires `model_version` `v6`. |
| `seed` | integer | random | Fix it to compare prompt changes. |
| `model_version` | `v3.5` / `v4` / `v4.5` / `v5` / `v5.5` / `v5.6` / `v6` | `v4.5` | PixVerse version used for the extension. |
### Billing
You pay per clip; the price depends on resolution and duration:
| Output | 360p | 540p | 720p | 1080p |
|---|---|---|---|---|
| 5s (default) | $0.15 | $0.15 | $0.20 | $0.40 |
| 8s | $0.30 | $0.30 | $0.40 | $0.80 |
Failed runs are not charged.
### Prompting
- Describe what happens next, not the whole video again.
### Also on SandBase
Related: `pixverse/v6/image-to-video`, `pixverse/v6/text-to-video`.

---
Machine-readable: [`catalog/models/pixverse/extend.json`](../../../catalog/models/pixverse/extend.json) · Store page: https://www.sandbase.ai/model/pixverse/extend
