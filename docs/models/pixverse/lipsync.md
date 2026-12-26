# PixVerse Lipsync API: pricing, parameters and code examples

`pixverse/lipsync` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $1.2 per call · **Modes:** async

PixVerse Lipsync re-times the mouth movement in a video to match an audio track, or to speech generated from text with one of 14 preset voices.

## Pricing

- Depends on parameters (`params.audio`, `params.text`, `params.video`, `usage.duration`).

Formula: `Math.max(0.12, (usage.duration ?? media_duration(params.audio) ?? media_duration(params.video) ?? 30.0) * 0.04) + ((params.audio ?? "") == "" ? Math.ceil(len(params.text ?? "") / 100.0) * 0.24 : 0.0)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/lipsync", "audio": "https://static.sandbase.ai/examples/6b4efbd2-700f-4019-9a00-a436666c9251/input/f7b5fabc-1f1a-4f25-85ff-f94d5b8ddbd7.mp3", "video": "https://static.sandbase.ai/examples/6b4efbd2-700f-4019-9a00-a436666c9251/input/2ec6c1af-d2b1-4a47-a94e-877633709638.mp4"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/lipsync', {'audio': 'https://static.sandbase.ai/examples/6b4efbd2-700f-4019-9a00-a436666c9251/input/f7b5fabc-1f1a-4f25-85ff-f94d5b8ddbd7.mp3', 'video': 'https://static.sandbase.ai/examples/6b4efbd2-700f-4019-9a00-a436666c9251/input/2ec6c1af-d2b1-4a47-a94e-877633709638.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pixverse/lipsync", {
  "audio": "https://static.sandbase.ai/examples/6b4efbd2-700f-4019-9a00-a436666c9251/input/f7b5fabc-1f1a-4f25-85ff-f94d5b8ddbd7.mp3",
  "video": "https://static.sandbase.ai/examples/6b4efbd2-700f-4019-9a00-a436666c9251/input/2ec6c1af-d2b1-4a47-a94e-877633709638.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pixverse/lipsync", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/6b4efbd2-700f-4019-9a00-a436666c9251/input/f7b5fabc-1f1a-4f25-85ff-f94d5b8ddbd7.mp3",
	"video": "https://static.sandbase.ai/examples/6b4efbd2-700f-4019-9a00-a436666c9251/input/2ec6c1af-d2b1-4a47-a94e-877633709638.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `text` | string |  | Text content for TTS when audio_url is not provided  |
| `audio` | string |  | URL of the input audio. If not provided, TTS will be used.  |
| `video` | string | yes | URL of the input video  |
| `voice_id` | string |  | Voice to use for TTS when audio_url is not provided one of: `Emily`, `James`, `Isabella`, `Liam`, `Chloe`, `Adrian`, `Harper`, `Ava`, `Sophia`, `Julia`, `Mason`, `Jack` …; default `"Auto"` |

## Details

PixVerse Lipsync re-times the mouth movement in a video to match an audio track, or to speech generated from text with one of 14 preset voices.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | video URL, required | — | Input video URL. |
| `audio` | audio URL | — | Audio URL to lip-sync to. Leave empty to use `text`. |
| `text` | string | — | Script spoken with `voice_id` when no audio is given. |
| `voice_id` | string, 15 options | `Auto` | Preset voice for `text`. |
### Billing
You pay $0.04 per output second (minimum $0.12). Without `audio`, text-to-speech adds $0.24 per 100 characters of `text`:
| Audio length | Price |
|---|---|
| 3s | $0.12 |
| 5s | $0.20 |
| 10s | $0.40 |
| 30s | $1.20 |
| 60s | $2.40 |
Failed runs are not charged.
### Prompting
- Use a video with a clearly visible, mostly frontal face.
### Also on SandBase
Related: `pixverse/v6/image-to-video`, `pixverse/v6/text-to-video`.

---
Machine-readable: [`catalog/models/pixverse/lipsync.json`](../../../catalog/models/pixverse/lipsync.json) · Store page: https://www.sandbase.ai/model/pixverse/lipsync
