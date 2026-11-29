# Sonilo 1.1 Video to Music API: pricing, parameters and code examples

`sonilo/1.1/video-to-music` · audio model · Sonilo · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.27 per call · **Modes:** async

Sonilo 1.1 Video to Music scores a video with a matching music track that follows its pacing and scene changes, optionally steered by a style prompt.

## Pricing

- Depends on parameters (`params.duration`, `params.start_offset`, `params.video`, `usage.duration`).

Formula: `Math.max(10.0, Math.ceil(usage.duration ?? params.duration ?? ((media_duration(params.video) ?? 600.0) - (params.start_offset ?? 0.0)))) * 0.009`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sonilo/1.1/video-to-music", "video": "https://static.sandbase.ai/examples/98bc2c06-2dae-4494-95b8-039246ea81d2/input/7d61af4d-6340-4659-b6da-2b28a1b4cc0b.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sonilo/1.1/video-to-music', {'video': 'https://static.sandbase.ai/examples/98bc2c06-2dae-4494-95b8-039246ea81d2/input/7d61af4d-6340-4659-b6da-2b28a1b4cc0b.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sonilo/1.1/video-to-music", {
  "video": "https://static.sandbase.ai/examples/98bc2c06-2dae-4494-95b8-039246ea81d2/input/7d61af4d-6340-4659-b6da-2b28a1b4cc0b.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sonilo/1.1/video-to-music", sandbase.Params{
	"video": "https://static.sandbase.ai/examples/98bc2c06-2dae-4494-95b8-039246ea81d2/input/7d61af4d-6340-4659-b6da-2b28a1b4cc0b.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `video` | string | yes | Source video file or URL to score.  |
| `prompt` | string |  | Optional music style. If omitted, a prompt is generated from the video.  |
| `duration` | number |  | Optional length in seconds (1–600) of the segment to score, starting at start_offset. Defaults to the rest of the video. range 1–600 |
| `start_offset` | number |  | Optional offset in seconds (0–600) to start scoring from. start_offset + duration must not exceed the video length. range 0–600 |
| `prompt_influence` | number |  | How closely the music follows the prompt (0–1). default `0.5`; range 0–1 |

## Details

Sonilo 1.1 Video to Music writes a soundtrack that follows a video's pacing and scene changes.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | video file or URL, required | — | Video to score. |
| `prompt` | string | — | Optional style; generated from the video when empty. |
| `duration` | number 1–600 | — | Length of the segment to score; defaults to the rest of the video. |
| `start_offset` | number 0–600 | — | Where scoring starts, in seconds. |
| `prompt_influence` | number 0–1 | 0.5 | Higher follows the prompt more. |

### Billing

$0.009 per started second of generated music, with a 10-second minimum. The quote uses `duration`, or the video length minus `start_offset`; the final charge uses the output length.

| Music length | Price |
|---|---|
| 5 s | $0.09 |
| 30 s | $0.27 |
| 120 s | $1.08 |

Failed runs are not charged.

### Prompting

- Name genre and mood; leave `prompt` empty to let Sonilo read the video.

### Also on SandBase

Related: `sonilo/1.1/text-to-music`, `sonilo/1.1/text-to-sound-effects`, `sonilo/1.1/video-to-sound-effects`.

---
Machine-readable: [`catalog/models/sonilo/1.1/video-to-music.json`](../../../../catalog/models/sonilo/1.1/video-to-music.json) · Store page: https://www.sandbase.ai/model/sonilo/1.1/video-to-music
