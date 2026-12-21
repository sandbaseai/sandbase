# Seedance 2.6 Flash Reference to Video API: pricing, parameters and code examples

`bytedance/seedance/2.6/flash/reference-to-video` · video generation model · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.8 per call · **Modes:** async

ByteDance's Seedance 2.6 Flash, the faster and lower-cost tier of Seedance 2.6, reference-to-video model generates 4 to 30 seconds of 720p or 1080p video from reference images, videos, and audio, and can edit or extend a reference clip.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`, `params.task_type`, `params.videos`, `usage.duration`).

Formula: see the JSON record.

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/seedance/2.6/flash/reference-to-video", "aspect_ratio": "16:9", "duration": 5, "generate_audio": true, "images": ["https://static.sandbase.ai/examples/de4794f8-f577-4b4d-a918-02a5d9a80fe0/input/0a8608dd-2335-421a-b97c-77f59d498bcc.jpg"], "prompt": "Use @Image1 as the driver. He tips his cap to the camera, climbs into the yellow tram cab and rings the bell, and the tram pulls away down a sunny hillside street. Sound: the tram bell, electric whine, distant gulls.", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bytedance/seedance/2.6/flash/reference-to-video', {'aspect_ratio': '16:9', 'duration': 5, 'generate_audio': True, 'images': ['https://static.sandbase.ai/examples/de4794f8-f577-4b4d-a918-02a5d9a80fe0/input/0a8608dd-2335-421a-b97c-77f59d498bcc.jpg'], 'prompt': 'Use @Image1 as the driver. He tips his cap to the camera, climbs into the yellow tram cab and rings the bell, and the tram pulls away down a sunny hillside street. Sound: the tram bell, electric whine, distant gulls.', 'resolution': '720p'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bytedance/seedance/2.6/flash/reference-to-video", {
  "aspect_ratio": "16:9",
  "duration": 5,
  "generate_audio": true,
  "images": [
    "https://static.sandbase.ai/examples/de4794f8-f577-4b4d-a918-02a5d9a80fe0/input/0a8608dd-2335-421a-b97c-77f59d498bcc.jpg"
  ],
  "prompt": "Use @Image1 as the driver. He tips his cap to the camera, climbs into the yellow tram cab and rings the bell, and the tram pulls away down a sunny hillside street. Sound: the tram bell, electric whine, distant gulls.",
  "resolution": "720p"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bytedance/seedance/2.6/flash/reference-to-video", sandbase.Params{
	"aspect_ratio": "16:9",
	"duration": 5,
	"generate_audio": true,
	"images": []any{"https://static.sandbase.ai/examples/de4794f8-f577-4b4d-a918-02a5d9a80fe0/input/0a8608dd-2335-421a-b97c-77f59d498bcc.jpg"},
	"prompt": "Use @Image1 as the driver. He tips his cap to the camera, climbs into the yellow tram cab and rings the bell, and the tram pulls away down a sunny hillside street. Sound: the tram bell, electric whine, distant gulls.",
	"resolution": "720p",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Random seed for reproducible results. Omit or use -1 for a random seed. range -1–4294967295 |
| `audios` | array |  | Reference audio clips to guide video generation, as files or URLs. Up to 5 files, 2-30 seconds each; combined duration must not exceed 30 seconds.  |
| `images` | array |  | Reference images to guide video generation, as files or URLs. Up to 10 images. Refer to them in the prompt as @Image1, @Image2, etc.  |
| `prompt` | string | yes | The text prompt to generate a video from. default `"Use Image1 as the visual reference and Video1 as the motion reference. Create a peaceful cinematic shoreline scene with rolling ocean waves at golden hour, soft foam, natural water movement, and no people."` |
| `videos` | array |  | Reference videos to guide video generation, as files or URLs. Up to 5 MP4 or MOV files, 2-30 seconds each; combined duration must not exceed 30 seconds. A video to edit must be 4-30 seconds.  |
| `duration` | enum |  | Output duration in seconds (4-30), or `auto` to let the model pick a length from the prompt and inputs. `auto` is pre-authorized at 30 seconds and billed on the actual output length. When a reference video is edited or… one of: `auto`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14` …; default `5` |
| `task_type` | string |  | `reference` generates a new video from the references, `edit` edits a reference video (replace subjects, add or remove objects, repaint), `extend` extends a reference video forward or backward, `auto` (or omitted) lets… one of: `auto`, `reference`, `edit`, `extend` |
| `resolution` | string |  | The resolution of the video to generate. one of: `720p`, `1080p`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Omit to let the model choose from the prompt and reference inputs. one of: `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9`, `adaptive` |
| `generate_audio` | boolean |  | Whether to generate synchronized audio (voice, SFX, BGM) for the video. default `true` |

## Details

Seedance 2.6 Flash is the faster, lower-cost tier of Seedance 2.6 and, unlike Seedance 2.5 Flash, renders at 1080p as well as 720p. Combine up to 10 reference images, 5 reference videos, and 5 reference audio clips to lock a character, set, motion, or voice, or edit and extend a reference clip.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 50,000 characters. |
| `images` | image files or URLs (≤10) | — | Reference images, Image 1, Image 2, … |
| `videos` | video files or URLs (≤5) | — | Reference clips, Video 1, Video 2, … 2–30 seconds each, combined up to 30 seconds. |
| `audios` | audio files or URLs (≤5) | — | Reference audio, Audio 1, Audio 2, … 2–30 seconds each, combined up to 30 seconds. |
| `task_type` | `auto` / `reference` / `edit` / `extend` | `auto` | Reference sub-task; see below. |
| `duration` | `auto` / 4–30 | 5 | Output length in seconds (4–30), or `auto` to let the model choose. |
| `aspect_ratio` | `16:9` / `9:16` / `1:1` / `4:3` / `3:4` / `21:9` / `adaptive` | — | Output frame shape. Omit to let the model choose. |
| `resolution` | `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects. Same price on or off. |
| `seed` | integer -1–4294967295 | random | Fix it to compare prompt changes; `-1` is random. |

### Billing

Without reference videos you pay for output seconds: $0.16 at 720p, $0.32 at 1080p. With reference videos, the input video seconds (at least 2) are added to the output length and billed at a lower rate: $0.09975 at 720p, $0.1995 at 1080p. With `duration: "auto"` or `task_type: "edit"` the quote assumes 30 seconds and the final charge uses the generated length.

| Output | 720p | 1080p |
|---|---|---|
| 5s, images only | $0.80 | $1.60 |
| 10s, images only | $1.60 | $3.20 |
| 5s + 5s reference video | $0.9975 | $1.995 |
| 10s + 10s reference video | $1.995 | $3.99 |

Failed runs are not charged.

### Prompting

- Give each reference a role: “Image 1 is the dancer, Video 1 sets the choreography, Audio 1 is the music”.
- Numbering follows array order within each type.

### Limits

- Clips are 4–30 seconds.
- Output is 720p or 1080p; 480p and draft mode are not available on Seedance 2.6. For 4K, use the matching `bytedance/seedance/2.6/...` model.
- Up to 10 images, 5 videos, and 5 audio clips per request.
- Reference video seconds count toward billing (minimum 2, up to 30).

### Task types

`task_type` selects the reference sub-task: `reference` (new video guided by the references), `edit` (edit a reference video), `extend` (extend a reference video forward or backward), or `auto` (default, inferred from the prompt). `edit` and `extend` need at least one video and use the source clip's aspect ratio; `edit` also follows the source clip's length and is billed on the actual output length. If the prompt contradicts an explicit `task_type`, the task fails.

```json
{"prompt": "Replace the man in @Video1 with the character in @Image1.", "images": ["https://example.com/character.png"], "videos": ["https://example.com/source.mp4"], "task_type": "edit"}
```

### Also on SandBase

Other Seedance endpoints and tiers: `bytedance/seedance/2.6/flash/text-to-video`, `bytedance/seedance/2.6/flash/image-to-video`, `bytedance/seedance/2.6/reference-to-video`, `bytedance/seedance/2.5/flash/reference-to-video`.

---
Machine-readable: [`catalog/models/bytedance/seedance/2.6/flash/reference-to-video.json`](../../../../../../catalog/models/bytedance/seedance/2.6/flash/reference-to-video.json) · Store page: https://www.sandbase.ai/model/bytedance/seedance/2.6/flash/reference-to-video
