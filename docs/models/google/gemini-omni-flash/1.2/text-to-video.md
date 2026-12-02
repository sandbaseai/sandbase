# Gemini Omni Flash 1.2 Text to Video API: pricing, parameters and code examples

`google/gemini-omni-flash/1.2/text-to-video` · video generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.069 to $3.15 per run, depending on parameters · **Modes:** async

Gemini Omni Flash 1.2 is Google's text-to-video model. Generate 3–15 second clips with synchronized audio from a written prompt, at 360p to 4K.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=3, resolution="360p" | 0.069 |
| duration=3, resolution="720p" | 0.21 |
| duration=3, resolution="1080p" | 0.315 |
| duration=3, resolution="4k" | 0.63 |
| duration=8, resolution="360p" | 0.184 |
| duration=8, resolution="720p" | 0.56 |
| duration=8, resolution="1080p" | 0.84 |
| duration=8, resolution="4k" | 1.68 |
| duration=15, resolution="360p" | 0.345 |
| duration=15, resolution="720p" | 1.05 |
| duration=15, resolution="1080p" | 1.575 |
| duration=15, resolution="4k" | 3.15 |

Formula: `(params.duration ?? 8) * ((params.resolution ?? "720p") == "360p" ? 0.023 : (params.resolution ?? "720p") == "1080p" ? 0.105 : (params.resolution ?? "720p") == "4k" ? 0.21 : 0.07)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-omni-flash/1.2/text-to-video", "aspect_ratio": "9:16", "duration": 6, "prompt": "Vertical handheld shot of two trekkers in windbreakers at a glacial lake below three granite towers in Patagonia. The woman points at the peaks and says in Spanish: \"Mira, las nubes se están abriendo.\" The man laughs and answers: \"Valió la pena cada paso.\" Strong gusty wind, flapping jackets, distant ice cracking.", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/gemini-omni-flash/1.2/text-to-video', {'aspect_ratio': '9:16', 'duration': 6, 'prompt': 'Vertical handheld shot of two trekkers in windbreakers at a glacial lake below three granite towers in Patagonia. The woman points at the peaks and says in Spanish: "Mira, las nubes se están abriendo." The man laughs and answers: "Valió la pena cada paso." Strong gusty wind, flapping jackets, distant ice cracking.', 'resolution': '720p'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("google/gemini-omni-flash/1.2/text-to-video", {
  "aspect_ratio": "9:16",
  "duration": 6,
  "prompt": "Vertical handheld shot of two trekkers in windbreakers at a glacial lake below three granite towers in Patagonia. The woman points at the peaks and says in Spanish: \"Mira, las nubes se están abriendo.\" The man laughs and answers: \"Valió la pena cada paso.\" Strong gusty wind, flapping jackets, distant ice cracking.",
  "resolution": "720p"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "google/gemini-omni-flash/1.2/text-to-video", sandbase.Params{
	"aspect_ratio": "9:16",
	"duration": 6,
	"prompt": "Vertical handheld shot of two trekkers in windbreakers at a glacial lake below three granite towers in Patagonia. The woman points at the peaks and says in Spanish: \"Mira, las nubes se están abriendo.\" The man laughs and answers: \"Valió la pena cada paso.\" Strong gusty wind, flapping jackets, distant ice cracking.",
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
| `prompt` | string | yes | The text prompt describing the video you want to generate.  |
| `duration` | integer |  | The duration of the generated video, in seconds. default `8`; range 3–15 |
| `resolution` | string |  | The resolution of the generated video. one of: `360p`, `720p`, `1080p`, `4k`; default `"720p"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated video. one of: `16:9`, `9:16`; default `"16:9"` |

## Details

Gemini Omni Flash 1.2 generates a 3–15 second clip with synchronized audio from a written prompt. Compared with 1.1, it supports longer clips, follows references more closely, and costs less per second.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 20,000 characters. |
| `resolution` | `360p` / `720p` / `1080p` / `4k` | `720p` | Sets the per-second rate. |
| `duration` | integer 3–15 | 8 | Output length in seconds. |
| `aspect_ratio` | `16:9` / `9:16` | `16:9` | Output frame shape. |

### Billing

You pay for output seconds: $0.023 at 360p, $0.07 at 720p, $0.105 at 1080p, and $0.21 at 4K.

| Output | 360p | 720p | 1080p | 4k |
|---|---|---|---|---|
| 3s | $0.07 | $0.21 | $0.32 | $0.63 |
| 8s (default) | $0.18 | $0.56 | $0.84 | $1.68 |
| 10s | $0.23 | $0.70 | $1.05 | $2.10 |
| 15s | $0.34 | $1.05 | $1.57 | $3.15 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera, and sound in plain sentences.
- Quote dialogue and name the speaker.

### Limits

- 16:9 or 9:16 only.

### Also on SandBase

Other Gemini Omni Flash 1.2 endpoints: `google/gemini-omni-flash/1.2/image-to-video`, `google/gemini-omni-flash/1.2/reference-to-video`, `google/gemini-omni-flash/1.2/edit`, `google/gemini-omni-flash/1.1/text-to-video` (previous version).

---
Machine-readable: [`catalog/models/google/gemini-omni-flash/1.2/text-to-video.json`](../../../../../catalog/models/google/gemini-omni-flash/1.2/text-to-video.json) · Store page: https://www.sandbase.ai/model/google/gemini-omni-flash/1.2/text-to-video
