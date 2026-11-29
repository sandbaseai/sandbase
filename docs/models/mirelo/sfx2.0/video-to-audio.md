# Mirelo SFX 2.0 Video to Audio API: pricing, parameters and code examples

`mirelo/sfx2.0/video-to-audio` · audio model · Mirelo · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.15 per call · **Modes:** async

Mirelo SFX 2.0 generates a soundtrack of synchronized sound effects for a video and returns it as an audio file. It can keep or remove the original speech, return the separated speech, and take a text prompt for off-screen sounds and ambience.

## Pricing

- Depends on parameters (`params.duration`, `params.video`).

Formula: `Math.min((params.duration ?? 10.0), (media_duration(params.video) ?? 600.0)) * 0.015`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mirelo/sfx2.0/video-to-audio", "negative_prompt": "music, crowd noise", "prompt": "Distant police sirens, tires screeching on asphalt", "video": "https://static.sandbase.ai/examples/ec3d4054-b9a3-436c-bdde-dd7ff60f1a42/input/ad39b219-0352-4fce-a729-c9dcf12f5330.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mirelo/sfx2.0/video-to-audio', {'negative_prompt': 'music, crowd noise', 'prompt': 'Distant police sirens, tires screeching on asphalt', 'video': 'https://static.sandbase.ai/examples/ec3d4054-b9a3-436c-bdde-dd7ff60f1a42/input/ad39b219-0352-4fce-a729-c9dcf12f5330.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mirelo/sfx2.0/video-to-audio", {
  "negative_prompt": "music, crowd noise",
  "prompt": "Distant police sirens, tires screeching on asphalt",
  "video": "https://static.sandbase.ai/examples/ec3d4054-b9a3-436c-bdde-dd7ff60f1a42/input/ad39b219-0352-4fce-a729-c9dcf12f5330.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mirelo/sfx2.0/video-to-audio", sandbase.Params{
	"negative_prompt": "music, crowd noise",
	"prompt": "Distant police sirens, tires screeching on asphalt",
	"video": "https://static.sandbase.ai/examples/ec3d4054-b9a3-436c-bdde-dd7ff60f1a42/input/ad39b219-0352-4fce-a729-c9dcf12f5330.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Seed for reproducible outputs. -1 or omitted is random. range -1– |
| `video` | string | yes | Video file or URL to add sound to (base64 data URIs up to 8 MB). Must be at least 1 second long.  |
| `prompt` | string |  | Optional text guiding the soundtrack (up to 2,000 characters). Name sounds the picture does not show, such as off-screen sounds or an ambience bed.  |
| `duration` | number |  | Seconds of sound to generate (1–600), clamped to the video's length. default `10`; range 1–600 |
| `output_format` | string |  | Audio format of the returned files. one of: `wav`, `mp3`, `aac`, `flac`; default `"wav"` |
| `return_speech` | boolean |  | Also return the input's separated speech as its own audio file (`speech_url`). default `false` |
| `negative_prompt` | string |  | Sounds to keep out of the result, as a short comma-separated list (up to 1,000 characters).  |
| `preserve_speech` | boolean |  | Keep the speech in the input's audio and generate the rest of the soundtrack around it. False generates sound effects only and suppresses speech. default `true` |

## Details

Mirelo SFX 2.0 generates synchronized sound effects for a video (up to 600 s) as an audio file, keeping or removing the original speech.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | video file or URL, required | — | Source video, at least 1 s long. |
| `prompt` | string | — | Off-screen sounds or ambience to add. |
| `duration` | number 1–600 | 10 | Length in seconds, capped at the video length; sets the price. |
| `negative_prompt` | string | — | Sounds to keep out. |
| `preserve_speech` | boolean | true | Keep the original speech in the soundtrack. |
| `return_speech` | boolean | false | Also return the separated speech as `speech_url`. |
| `output_format` | `wav` / `mp3` / `aac` / `flac` | `wav` | Output file format. |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Output

| Field | Notes |
|---|---|
| `url` | Generated soundtrack (audio only, no video). |
| `content_type` | MIME type of the soundtrack. |
| `speech_url` | Separated input speech, only when `return_speech` is true and speech was found. |

### Billing

$0.015 per second of generated audio: the requested `duration`, capped at the measured video length. One soundtrack per request.

| Length | Price |
|---|---|
| 10 s (default) | $0.15 |
| 30 s | $0.45 |
| 120 s | $1.80 |

Failed runs are not charged.

### Prompting

- Describe only what the picture does not show, such as off-screen sirens or a room tone.

### Also on SandBase

Related: `mirelo/sfx2.0/text-to-audio`.

---
Machine-readable: [`catalog/models/mirelo/sfx2.0/video-to-audio.json`](../../../../catalog/models/mirelo/sfx2.0/video-to-audio.json) · Store page: https://www.sandbase.ai/model/mirelo/sfx2.0/video-to-audio
