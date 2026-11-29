# Kling Video to Audio API: pricing, parameters and code examples

`kwaivgi/kling-video/video-to-audio` · audio model · KwaiVGI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.035 per run, depending on parameters · **Modes:** async

Kling Video to Audio generates sound effects and background music for a 3–20 second video and returns both the MP3 soundtrack and the video with the new audio.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.035 |

Formula: `0.035`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kwaivgi/kling-video/video-to-audio", "background_music_prompt": "intense car race", "sound_effect_prompt": "Car tires screech as they accelerate in a drag race", "video": "https://static.sandbase.ai/examples/3b3a73f6-f24f-4b0e-ba17-e9b4f96bedf7/input/94835b30-bac0-4910-b049-3063a454780f.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kwaivgi/kling-video/video-to-audio', {'background_music_prompt': 'intense car race', 'sound_effect_prompt': 'Car tires screech as they accelerate in a drag race', 'video': 'https://static.sandbase.ai/examples/3b3a73f6-f24f-4b0e-ba17-e9b4f96bedf7/input/94835b30-bac0-4910-b049-3063a454780f.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("kwaivgi/kling-video/video-to-audio", {
  "background_music_prompt": "intense car race",
  "sound_effect_prompt": "Car tires screech as they accelerate in a drag race",
  "video": "https://static.sandbase.ai/examples/3b3a73f6-f24f-4b0e-ba17-e9b4f96bedf7/input/94835b30-bac0-4910-b049-3063a454780f.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "kwaivgi/kling-video/video-to-audio", sandbase.Params{
	"background_music_prompt": "intense car race",
	"sound_effect_prompt": "Car tires screech as they accelerate in a drag race",
	"video": "https://static.sandbase.ai/examples/3b3a73f6-f24f-4b0e-ba17-e9b4f96bedf7/input/94835b30-bac0-4910-b049-3063a454780f.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `video` | string | yes | Video file or URL to add sound to. Only .mp4 and .mov, up to 100 MB, 3–20 seconds long.  |
| `asmr_mode` | boolean |  | Enhances detailed sound effects for immersive ASMR-style content. default `false` |
| `sound_effect_prompt` | string |  | Optional sound effect description, up to 200 characters.  |
| `background_music_prompt` | string |  | Optional background music description, up to 200 characters.  |

## Details

Kling Video to Audio adds sound effects and background music to a 3–20 second video.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | video file or URL, required | — | .mp4 or .mov, up to 100 MB, 3–20 s. |
| `sound_effect_prompt` | string, up to 200 chars | — | Optional, up to 200 characters. |
| `background_music_prompt` | string, up to 200 chars | — | Optional, up to 200 characters. |
| `asmr_mode` | boolean | false | Stronger detail for close-up sounds. |

### Output

| Field | Notes |
|---|---|
| `url` | MP3 soundtrack. |
| `video_url` | The input video with the new audio. |

### Billing

$0.035 per video.

| Request | Price |
|---|---|
| One video | $0.035 |
| 10 videos | $0.35 |

Failed runs are not charged.

### Prompting

- Describe sound effects and music separately; leave both empty to let Kling infer them from the video.

### Also on SandBase

Related: `sonilo/1.1/video-to-sound-effects`, `sonilo/1.1/video-to-music`.

---
Machine-readable: [`catalog/models/kwaivgi/kling-video/video-to-audio.json`](../../../../catalog/models/kwaivgi/kling-video/video-to-audio.json) · Store page: https://www.sandbase.ai/model/kwaivgi/kling-video/video-to-audio
