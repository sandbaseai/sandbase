# Seed Audio 1.5 Video Dubbing API: pricing, parameters and code examples

`bytedance/seed-audio/1.5/video-dubbing` · audio model · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.6 per call · **Modes:** async

Seed Audio 1.5 Video Dubbing by ByteDance re-voices a video: given the full spoken text, it generates a new audio performance aligned to the video's lines, cadence, and timing, with optional reference voices.

## Pricing

- Depends on parameters (`params.video`, `usage.duration`).

Formula: `(media_duration(params.video) ?? usage.duration ?? 60.0) / 60.0 * 0.6`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/seed-audio/1.5/video-dubbing", "prompt": "Re-perform the video'\''s lines in a warm, calm female voice, aligned with the timing of the visuals: '\''OmniHuman generates video using an image paired with an audio file. It supports images of any aspect ratio that include a human figure. When combined with audio, it produces vivid, high-quality videos where the character'\''s emotions and movements maintain a strong correlation with the audio.'\''", "video": "https://static.sandbase.ai/examples/77fb6674-2464-4be1-83a2-1d5e693a7f68/input/d5e61a7e-67da-424f-8b0f-05861dee9378.mp4"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bytedance/seed-audio/1.5/video-dubbing', {'prompt': "Re-perform the video's lines in a warm, calm female voice, aligned with the timing of the visuals: 'OmniHuman generates video using an image paired with an audio file. It supports images of any aspect ratio that include a human figure. When combined with audio, it produces vivid, high-quality videos where the character's emotions and movements maintain a strong correlation with the audio.'", 'video': 'https://static.sandbase.ai/examples/77fb6674-2464-4be1-83a2-1d5e693a7f68/input/d5e61a7e-67da-424f-8b0f-05861dee9378.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bytedance/seed-audio/1.5/video-dubbing", {
  "prompt": "Re-perform the video's lines in a warm, calm female voice, aligned with the timing of the visuals: 'OmniHuman generates video using an image paired with an audio file. It supports images of any aspect ratio that include a human figure. When combined with audio, it produces vivid, high-quality videos where the character's emotions and movements maintain a strong correlation with the audio.'",
  "video": "https://static.sandbase.ai/examples/77fb6674-2464-4be1-83a2-1d5e693a7f68/input/d5e61a7e-67da-424f-8b0f-05861dee9378.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bytedance/seed-audio/1.5/video-dubbing", sandbase.Params{
	"prompt": "Re-perform the video's lines in a warm, calm female voice, aligned with the timing of the visuals: 'OmniHuman generates video using an image paired with an audio file. It supports images of any aspect ratio that include a human figure. When combined with audio, it produces vivid, high-quality videos where the character's emotions and movements maintain a strong correlation with the audio.'",
	"video": "https://static.sandbase.ai/examples/77fb6674-2464-4be1-83a2-1d5e693a7f68/input/d5e61a7e-67da-424f-8b0f-05861dee9378.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `pitch` | integer |  | Pitch shift in semitones. 0 is normal pitch. default `0`; range -12–12 |
| `speed` | number |  | Speech speed. 1.0 is normal speed. default `1`; range 0.5–2 |
| `video` | string | yes | Reference video whose lines, cadence, and timing the audio reproduces (mp4 or mov, 4-360 s, 12-60 fps, up to 200 MB).  |
| `prompt` | string | yes | The complete text spoken in the video, plus the voice, emotion, and pacing to perform it with.  |
| `volume` | number |  | Volume multiplier. 1.0 is normal volume. default `1`; range 0.5–2 |
| `sample_rate` | integer |  | Sample rate of the output audio in Hz. Leave unset for 44100 (48000 for ogg_opus, the only rate ogg_opus supports). one of: `8000`, `16000`, `24000`, `32000`, `44100`, `48000` |
| `output_format` | string |  | Output audio format. one of: `mp3`, `wav`, `pcm`, `ogg_opus`; default `"mp3"` |
| `reference_audios` | array |  | Up to 6 reference audio files or URLs that set timbre or performance (wav or mp3, 2-30 s, up to 15 MB each). With several references, say in the prompt which one each speaker uses, in input order.  |

## Details

Seed Audio 1.5 Video Dubbing by ByteDance re-voices a video: given the full spoken text, it generates a new audio performance aligned to the video's lines, cadence, and timing, with optional reference voices.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | file or URL, required | — | Input video file or URL. |
| `prompt` | string, required | — | Text prompt. |
| `reference_audios` | array | — | Up to 6 reference clips (wav/mp3, 2-30 s, up to 15 MB each). |
| `output_format` | `mp3` / `wav` / `pcm` / `ogg_opus` | `mp3` | Output audio format. |
| `sample_rate` | `8000` / `16000` / `24000` / `32000` / `44100` / `48000` | — | Output sample rate in Hz; unset means 44100 (48000 for ogg_opus). |
| `speed` | number 0.5-2 | 1 | 0.5-2x speaking rate. |
| `volume` | number 0.5-2 | 1 | 0.5-2x loudness. |
| `pitch` | integer -12-12 | 0 | Semitones, -12 to 12. |

### Billing

$0.60 per minute of input video, prorated by the second. The estimate before the run assumes 1 minute if the video length cannot be read.

| Input video | Price |
| --- | --- |
| 10 s | $0.10 |
| 1 min | $0.60 |
| 6 min | $3.60 |

Failed runs are not charged.

### Prompting

- Include every line spoken in the video, in order, so the new audio stays in sync.
- The returned file is an audio track; mux it with the original video yourself.

### Also on SandBase

Related: `bytedance/seed-audio/1.5/text-to-audio`, `bytedance/seed-audio/1.5/video-translation`, `bytedance/seed-audio/1.5/stem-separation`, `bytedance/seed-audio/1.0`, `bytedance/seed-tts/3.0`.

---
Machine-readable: [`catalog/models/bytedance/seed-audio/1.5/video-dubbing.json`](../../../../../catalog/models/bytedance/seed-audio/1.5/video-dubbing.json) · Store page: https://www.sandbase.ai/model/bytedance/seed-audio/1.5/video-dubbing
