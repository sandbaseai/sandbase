# Gemini Omni Flash 1.2 Upscale API: pricing, parameters and code examples

`google/gemini-omni-flash/1.2/upscale` · video generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.4095 per call · **Modes:** async

Gemini Omni Flash 1.2 Upscale raises an existing video of up to 15 seconds to 720p, 1080p, or 4K resolution.

## Pricing

- Depends on parameters (`params.resolution`, `params.video`, `usage.duration`).

Formula: `(usage.duration ?? media_duration(params.video) ?? 5.0) * ((params.resolution ?? '1080p') == '720p' ? 0.041 : (params.resolution ?? '1080p') == '1080p' ? 0.0819 : 0.1638)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-omni-flash/1.2/upscale"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/gemini-omni-flash/1.2/upscale', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("google/gemini-omni-flash/1.2/upscale", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "google/gemini-omni-flash/1.2/upscale", sandbase.Params{})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `video` | string |  | URL of the video to upscale. Must be at most 15 seconds long.  |
| `resolution` | string |  | The target resolution of the upscaled video. Must be higher than the source video's resolution. one of: `720p`, `1080p`, `4k`; default `"1080p"` |

## Details

Gemini Omni Flash 1.2 upscale: raise an existing clip of up to 15 seconds to 720p, 1080p, or 4K.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | video URL | — | Source clip, up to 15 seconds. |
| `resolution` | `720p` / `1080p` / `4k` | `1080p` | Target resolution. Must be higher than the source resolution. Sets the per-second rate. |
### Billing
Billing is per second of video: $0.041 at 720p, $0.0819 at 1080p, $0.1638 at 4K. The quote before submission assumes a 5-second clip when the length is not known.
| Video length | 720p | 1080p | 4k |
|---|---|---|---|
| 5s video | $0.205 | $0.4095 | $0.819 |
| 10s video | $0.41 | $0.819 | $1.638 |
| 15s video | $0.615 | $1.2285 | $2.457 |
### Also on SandBase
Other Gemini Omni Flash 1.2 endpoints: `google/gemini-omni-flash/1.2/text-to-video`, `google/gemini-omni-flash/1.2/image-to-video`, `google/gemini-omni-flash/1.2/reference-to-video`, `google/gemini-omni-flash/1.2/edit`.

---
Machine-readable: [`catalog/models/google/gemini-omni-flash/1.2/upscale.json`](../../../../../catalog/models/google/gemini-omni-flash/1.2/upscale.json) · Store page: https://www.sandbase.ai/model/google/gemini-omni-flash/1.2/upscale
