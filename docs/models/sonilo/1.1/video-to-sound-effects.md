# Sonilo 1.1 Video to Sound Effects API: pricing, parameters and code examples

`sonilo/1.1/video-to-sound-effects` · audio model · Sonilo · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.27 per call · **Modes:** async

Sonilo 1.1 Video to Sound Effects generates synchronized sound effects and foley that match the length of a video, scene by scene or from your own timed prompts.

## Pricing

- Depends on parameters (`params.video`, `usage.duration`).

Formula: `Math.ceil(usage.duration ?? media_duration(params.video) ?? 600.0) * 0.009`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sonilo/1.1/video-to-sound-effects", "video": "https://static.sandbase.ai/examples/56915d66-d574-4c20-9341-77f78bf7605d/input/3ff9f8aa-dcf9-4284-b155-8e9a025e080a.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sonilo/1.1/video-to-sound-effects', {'video': 'https://static.sandbase.ai/examples/56915d66-d574-4c20-9341-77f78bf7605d/input/3ff9f8aa-dcf9-4284-b155-8e9a025e080a.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sonilo/1.1/video-to-sound-effects", {
  "video": "https://static.sandbase.ai/examples/56915d66-d574-4c20-9341-77f78bf7605d/input/3ff9f8aa-dcf9-4284-b155-8e9a025e080a.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sonilo/1.1/video-to-sound-effects", sandbase.Params{
	"video": "https://static.sandbase.ai/examples/56915d66-d574-4c20-9341-77f78bf7605d/input/3ff9f8aa-dcf9-4284-b155-8e9a025e080a.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `video` | string | yes | Video file or URL to add sound to. The generated audio matches the video length.  |
| `prompt` | string |  | Optional description of the sound for every scene. Leave empty to caption the video automatically.  |
| `segments` | array |  | Optional contiguous time ranges, each with its own sound description. Leave empty to split into scenes automatically.  |
| `output_format` | string |  | Audio file format. one of: `wav`, `mp3`, `aac`, `flac`; default `"aac"` |
| `keep_speech_vocal` | boolean |  | Keep the original video's speech and vocals and mix the generated sound under them; the rest of the original soundtrack is dropped. default `false` |

## Details

Sonilo 1.1 Video to Sound Effects adds synchronized sound effects and foley to a video, scene by scene or from timed prompts.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | video file or URL, required | — | Video to add sound to. |
| `prompt` | string | — | Optional sound description for all scenes. |
| `keep_speech_vocal` | boolean | false | Keep the original speech and mix the new sound under it. |
| `output_format` | `wav` / `mp3` / `aac` / `flac` | `aac` | Output file format. |
| `segments` | array of objects | — | `{start, end, prompt}` ranges; first starts at 0, no gaps. |

### Output

| Field | Notes |
|---|---|
| `url` | Audio file, same length as the video. |
| `segments` | Segments used, with start, end, and sound tags. |

### Billing

$0.009 per started second of video. The quote uses the video length; the final charge uses the output length.

| Video length | Price |
|---|---|
| 10 s | $0.09 |
| 30 s | $0.27 |
| 120 s | $1.08 |

Failed runs are not charged.

### Prompting

- Use `segments` when different shots need different sounds.

### Also on SandBase

Related: `sonilo/1.1/text-to-music`, `sonilo/1.1/text-to-sound-effects`, `sonilo/1.1/video-to-music`.

---
Machine-readable: [`catalog/models/sonilo/1.1/video-to-sound-effects.json`](../../../../catalog/models/sonilo/1.1/video-to-sound-effects.json) · Store page: https://www.sandbase.ai/model/sonilo/1.1/video-to-sound-effects
