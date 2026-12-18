# Seedance 2.6 Reference to Video API: pricing, parameters and code examples

`bytedance/seedance/2.6/reference-to-video` · video generation model · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $1.9 per call · **Modes:** async

ByteDance's Seedance 2.6 reference-to-video model generates 4 to 30 seconds of 720p, 1080p, or 4K video from reference images, videos, and audio, and can edit or extend a reference clip.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`, `params.task_type`, `params.videos`, `usage.duration`).

Formula: see the JSON record.

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/seedance/2.6/reference-to-video", "aspect_ratio": "16:9", "duration": 5, "generate_audio": true, "images": ["https://static.sandbase.ai/examples/e6bc6d54-73e3-4bba-a871-867906f2ca01/input/29682cb8-f553-4d7f-a1c0-0ee9198995ba.jpg", "https://static.sandbase.ai/examples/e6bc6d54-73e3-4bba-a871-867906f2ca01/input/736e0911-ed43-4b29-a4b7-2b11e893de12.jpg"], "prompt": "Use @Image1 as the chef and @Image2 as the market. The chef walks through the market, picks up a bundle of lavender, smells it and smiles, then drops it into a wicker basket. Handheld tracking shot at shoulder height. Sound: market chatter in French, birds, footsteps on stone.", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bytedance/seedance/2.6/reference-to-video', {'aspect_ratio': '16:9', 'duration': 5, 'generate_audio': True, 'images': ['https://static.sandbase.ai/examples/e6bc6d54-73e3-4bba-a871-867906f2ca01/input/29682cb8-f553-4d7f-a1c0-0ee9198995ba.jpg', 'https://static.sandbase.ai/examples/e6bc6d54-73e3-4bba-a871-867906f2ca01/input/736e0911-ed43-4b29-a4b7-2b11e893de12.jpg'], 'prompt': 'Use @Image1 as the chef and @Image2 as the market. The chef walks through the market, picks up a bundle of lavender, smells it and smiles, then drops it into a wicker basket. Handheld tracking shot at shoulder height. Sound: market chatter in French, birds, footsteps on stone.', 'resolution': '720p'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bytedance/seedance/2.6/reference-to-video", {
  "aspect_ratio": "16:9",
  "duration": 5,
  "generate_audio": true,
  "images": [
    "https://static.sandbase.ai/examples/e6bc6d54-73e3-4bba-a871-867906f2ca01/input/29682cb8-f553-4d7f-a1c0-0ee9198995ba.jpg",
    "https://static.sandbase.ai/examples/e6bc6d54-73e3-4bba-a871-867906f2ca01/input/736e0911-ed43-4b29-a4b7-2b11e893de12.jpg"
  ],
  "prompt": "Use @Image1 as the chef and @Image2 as the market. The chef walks through the market, picks up a bundle of lavender, smells it and smiles, then drops it into a wicker basket. Handheld tracking shot at shoulder height. Sound: market chatter in French, birds, footsteps on stone.",
  "resolution": "720p"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bytedance/seedance/2.6/reference-to-video", sandbase.Params{
	"aspect_ratio": "16:9",
	"duration": 5,
	"generate_audio": true,
	"images": []any{"https://static.sandbase.ai/examples/e6bc6d54-73e3-4bba-a871-867906f2ca01/input/29682cb8-f553-4d7f-a1c0-0ee9198995ba.jpg", "https://static.sandbase.ai/examples/e6bc6d54-73e3-4bba-a871-867906f2ca01/input/736e0911-ed43-4b29-a4b7-2b11e893de12.jpg"},
	"prompt": "Use @Image1 as the chef and @Image2 as the market. The chef walks through the market, picks up a bundle of lavender, smells it and smiles, then drops it into a wicker basket. Handheld tracking shot at shoulder height. Sound: market chatter in French, birds, footsteps on stone.",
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
| `audios` | array |  | Reference audio clips to guide video generation, as files or URLs. Up to 10 files, 2-30 seconds each; combined duration must not exceed 30 seconds.  |
| `images` | array |  | Reference images to guide video generation, as files or URLs. Up to 30 images. Refer to them in the prompt as @Image1, @Image2, etc.  |
| `prompt` | string | yes | The text prompt to generate a video from. default `"Use Image1 as the visual reference and Video1 as the motion reference. Create a peaceful cinematic shoreline scene with rolling ocean waves at golden hour, soft foam, natural water movement, and no people."` |
| `videos` | array |  | Reference videos to guide video generation, as files or URLs. Up to 10 MP4 or MOV files, 2-30 seconds each; combined duration must not exceed 30 seconds. A video to edit must be 4-30 seconds.  |
| `duration` | enum |  | Output duration in seconds (4-30), or `auto` to let the model pick a length from the prompt and inputs. `auto` is pre-authorized at 30 seconds and billed on the actual output length. When a reference video is edited or… one of: `auto`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14` …; default `5` |
| `task_type` | string |  | `reference` generates a new video from the references, `edit` edits a reference video (replace subjects, add or remove objects, repaint), `extend` extends a reference video forward or backward, `auto` (or omitted) lets… one of: `auto`, `reference`, `edit`, `extend` |
| `resolution` | string |  | The resolution of the video to generate. 4K renders more slowly and has a lower concurrency limit. one of: `720p`, `1080p`, `4k`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Omit to let the model choose from the prompt and reference inputs. one of: `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9`, `adaptive` |
| `generate_audio` | boolean |  | Whether to generate synchronized audio (voice, SFX, BGM) for the video. default `true` |

## Details

Seedance 2.6 is ByteDance's newest Seedance video model, with steadier high-motion action, better prompt following, and stronger character consistency than Seedance 2.5. Combine up to 30 reference images, 10 reference videos, and 10 reference audio clips to lock a character, set, motion, or voice, or edit and extend a reference clip.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 50,000 characters. |
| `images` | image files or URLs (≤30) | — | Reference images, Image 1, Image 2, … |
| `videos` | video files or URLs (≤10) | — | Reference clips, Video 1, Video 2, … 2–30 seconds each, combined up to 30 seconds. |
| `audios` | audio files or URLs (≤10) | — | Reference audio, Audio 1, Audio 2, … 2–30 seconds each, combined up to 30 seconds. |
| `task_type` | `auto` / `reference` / `edit` / `extend` | `auto` | Reference sub-task; see below. |
| `duration` | `auto` / 4–30 | 5 | Output length in seconds (4–30), or `auto` to let the model choose. |
| `aspect_ratio` | `16:9` / `9:16` / `1:1` / `4:3` / `3:4` / `21:9` / `adaptive` | — | Output frame shape. Omit to let the model choose. |
| `resolution` | `720p` / `1080p` / `4k` | `720p` | Sets the per-second rate. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects. Same price on or off. |
| `seed` | integer -1–4294967295 | random | Fix it to compare prompt changes; `-1` is random. |

### Billing

Without reference videos you pay for output seconds: $0.38 at 720p, $0.95 at 1080p, $1.52 at 4K. With reference videos, the input video seconds (at least 2) are added to the output length and billed at a lower rate: $0.23 at 720p, $0.58 at 1080p, $0.94 at 4K. With `duration: "auto"` or `task_type: "edit"` the quote assumes 30 seconds and the final charge uses the generated length.

| Output | 720p | 1080p | 4K |
|---|---|---|---|
| 5s, images only | $1.90 | $4.75 | $7.60 |
| 10s, images only | $3.80 | $9.50 | $15.20 |
| 5s + 5s reference video | $2.30 | $5.80 | $9.40 |
| 10s + 10s reference video | $4.60 | $11.60 | $18.80 |

Failed runs are not charged.

### Prompting

- Give each reference a role: “Image 1 is the dancer, Video 1 sets the choreography, Audio 1 is the music”.
- Numbering follows array order within each type.

### Limits

- Clips are 4–30 seconds.
- Output is 720p, 1080p, or 4K; 480p and draft mode are not available on Seedance 2.6.
- 4K renders more slowly and runs fewer tasks at once; expect queueing under load.
- Up to 30 images, 10 videos, and 10 audio clips per request.
- Reference video seconds count toward billing (minimum 2, up to 30).

### Task types

`task_type` selects the reference sub-task: `reference` (new video guided by the references), `edit` (edit a reference video), `extend` (extend a reference video forward or backward), or `auto` (default, inferred from the prompt). `edit` and `extend` need at least one video and use the source clip's aspect ratio; `edit` also follows the source clip's length and is billed on the actual output length. If the prompt contradicts an explicit `task_type`, the task fails.

```json
{"prompt": "Replace the man in @Video1 with the character in @Image1.", "images": ["https://example.com/character.png"], "videos": ["https://example.com/source.mp4"], "task_type": "edit"}
```

### Also on SandBase

Other Seedance endpoints and tiers: `bytedance/seedance/2.6/text-to-video`, `bytedance/seedance/2.6/image-to-video`, `bytedance/seedance/2.6/flash/reference-to-video`, `bytedance/seedance/2.5/reference-to-video`.

---
Machine-readable: [`catalog/models/bytedance/seedance/2.6/reference-to-video.json`](../../../../../catalog/models/bytedance/seedance/2.6/reference-to-video.json) · Store page: https://www.sandbase.ai/model/bytedance/seedance/2.6/reference-to-video
