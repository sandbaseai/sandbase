# Seed Audio 1.5 Video Translation API: pricing, parameters and code examples

`bytedance/seed-audio/1.5/video-translation` · video generation model · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.9 per call · **Modes:** async

Seed Audio 1.5 Video Translation by ByteDance translates Chinese or English speech in a video into one of 30 languages and returns the dubbed video, the dubbed audio track, and target and source subtitles, keeping the original timing and voice.

## Pricing

- Depends on parameters (`params.video`, `usage.duration`).

Formula: `(media_duration(params.video) ?? usage.duration ?? 60.0) / 60.0 * 0.9`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/seed-audio/1.5/video-translation", "target_language": "es-ES", "video": "https://static.sandbase.ai/examples/e78354ab-8789-47c1-95db-ad648bb9eaaf/input/b6620cc0-4b46-46e6-9165-76ae63bcb22e.mp4"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bytedance/seed-audio/1.5/video-translation', {'target_language': 'es-ES', 'video': 'https://static.sandbase.ai/examples/e78354ab-8789-47c1-95db-ad648bb9eaaf/input/b6620cc0-4b46-46e6-9165-76ae63bcb22e.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bytedance/seed-audio/1.5/video-translation", {
  "target_language": "es-ES",
  "video": "https://static.sandbase.ai/examples/e78354ab-8789-47c1-95db-ad648bb9eaaf/input/b6620cc0-4b46-46e6-9165-76ae63bcb22e.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bytedance/seed-audio/1.5/video-translation", sandbase.Params{
	"target_language": "es-ES",
	"video": "https://static.sandbase.ai/examples/e78354ab-8789-47c1-95db-ad648bb9eaaf/input/b6620cc0-4b46-46e6-9165-76ae63bcb22e.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `video` | string | yes | Source video with Chinese or English speech (mp4 or mov, 4-360 s, 12-60 fps, up to 200 MB).  |
| `subtitle` | string |  | Optional UTF-8 SRT subtitle file URL in the target language. When provided, machine translation is skipped and the video is dubbed from these subtitles (each segment at most 15 s). Cannot be combined with glossaries.  |
| `glossaries` | array |  | Fixed translations for specific terms, as {source, target} pairs. Cannot be combined with subtitle.  |
| `sample_rate` | integer |  | Sample rate of the output audio in Hz. Leave unset for 44100 (48000 for ogg_opus, the only rate ogg_opus supports). one of: `8000`, `16000`, `24000`, `32000`, `44100`, `48000` |
| `output_format` | string |  | Output audio format. one of: `mp3`, `wav`, `pcm`, `ogg_opus`; default `"mp3"` |
| `target_language` | string | yes | Language to dub the video into. one of: `zh`, `en`, `ja`, `ko`, `de`, `fr`, `pt-BR`, `th`, `id`, `vi`, `ms`, `fil` … |
| `dialogue_enhancement` | string |  | Dialogue enhancement level applied to the dubbed audio. one of: `off`, `low`, `medium`, `high`; default `"off"` |

## Details

Seed Audio 1.5 Video Translation by ByteDance translates Chinese or English speech in a video into one of 30 languages and returns the dubbed video, the dubbed audio track, and target and source subtitles, keeping the original timing and voice.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | file or URL, required | — | Input video file or URL. |
| `target_language` | `zh` / `en` / `ja` / `ko` / `de` / `fr` / `pt-BR` / `th` / `id` / `vi` / `ms` / `fil` / `it` / `ru` / `nl` / `pl` / `tr` / `sv` / `es-ES` / `es-MX` / `ar` / `pt-PT` / `fi` / `da` / `no` / `cs` / `hu` / `el` / `ro` / `hi`, required | — | Language to dub into. |
| `subtitle` | string | — | Target-language SRT URL; skips machine translation. |
| `glossaries` | array | — | `{source, target}` term pairs. |
| `dialogue_enhancement` | `off` / `low` / `medium` / `high` | `off` | Dialogue enhancement level. |
| `output_format` | `mp3` / `wav` / `pcm` / `ogg_opus` | `mp3` | Output audio format. |
| `sample_rate` | `8000` / `16000` / `24000` / `32000` / `44100` / `48000` | — | Output sample rate in Hz; unset means 44100 (48000 for ogg_opus). |

### Billing

$0.90 per minute of input video, prorated by the second. Target language, glossaries, subtitles, and audio format do not change the price. The estimate before the run assumes 1 minute if the video length cannot be read.

| Input video | Price |
| --- | --- |
| 10 s | $0.15 |
| 1 min | $0.90 |
| 6 min | $5.40 |

Failed runs are not charged.

### Prompting

- The source speech must be Chinese or English.
- Use glossaries for names and product terms that must not be translated freely; use subtitle instead when you already have a target-language SRT.

### Also on SandBase

Related: `bytedance/seed-audio/1.5/text-to-audio`, `bytedance/seed-audio/1.5/video-dubbing`, `bytedance/seed-audio/1.5/stem-separation`, `bytedance/seed-audio/1.0`, `bytedance/seed-tts/3.0`.

---
Machine-readable: [`catalog/models/bytedance/seed-audio/1.5/video-translation.json`](../../../../../catalog/models/bytedance/seed-audio/1.5/video-translation.json) · Store page: https://www.sandbase.ai/model/bytedance/seed-audio/1.5/video-translation
