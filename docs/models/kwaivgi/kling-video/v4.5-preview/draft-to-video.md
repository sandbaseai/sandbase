# Kling 4.5 Preview Draft to Video API: pricing, parameters and code examples

`kwaivgi/kling-video/v4.5-preview/draft-to-video` · video generation model · KwaiVGI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $8.865 per call · **Modes:** async

Kling 4.5 Preview Draft to Video re-renders a 480p Kling 4.5 Preview draft at 1080p, keeping its shot, duration and aspect ratio, so you can iterate cheaply at 480p and pay full price only for the takes you keep.

## Pricing

- Depends on parameters (`usage.duration`).

Formula: `Math.round(usage.duration ?? 45.0) * 0.197`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kwaivgi/kling-video/v4.5-preview/draft-to-video", "draft_id": "962168728413276400"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kwaivgi/kling-video/v4.5-preview/draft-to-video', {'draft_id': '962168728413276400'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("kwaivgi/kling-video/v4.5-preview/draft-to-video", {
  "draft_id": "962168728413276400"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "kwaivgi/kling-video/v4.5-preview/draft-to-video", sandbase.Params{
	"draft_id": "962168728413276400",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `draft_id` | string | yes | The `outputs[0].draft_id` of a succeeded 480p run of kwaivgi/kling-video/v4.5-preview/text-to-video or image-to-video, from the last 14 days. The 1080p result keeps the draft's prompt, frames, duration and aspect ratio.  |

## Details

Re-render a 480p Kling 4.5 Preview draft at 1080p. The shot, duration and aspect ratio come from the draft, so you can try ideas at the 480p rate and finish only the takes you keep.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `draft_id` | string, required | — | `outputs[0].draft_id` of a succeeded 480p run of Kling 4.5 Preview Text to Video or Image to Video, within 14 days. |
### Billing
$0.197 per output second at 1080p. The output length equals the draft length.
| Draft length | Price |
|---|---|
| 5s | $0.985 |
| 10s | $1.97 |
| 45s (max) | $8.865 |
The balance check before a run assumes 45 seconds; the final charge uses the actual output length. Failed runs are not charged.
### Draft mode
1. Run `kwaivgi/kling-video/v4.5-preview/text-to-video` or `image-to-video` with `"resolution": "480p"`.
2. Send `{"draft_id": "<outputs[0].draft_id>"}` to this model.
```json
{"draft_id": "<outputs[0].draft_id from the 480p run>"}
```
### Limits
- Only 480p drafts from Kling 4.5 Preview on SandBase can be finished, within 14 days of the draft.
- Kling 4.5 is in early access (preview). Output and availability may change when the final release ships.
### Also on SandBase
Kling 4.5 Preview: `kwaivgi/kling-video/v4.5-preview/text-to-video`, `kwaivgi/kling-video/v4.5-preview/image-to-video`.

---
Machine-readable: [`catalog/models/kwaivgi/kling-video/v4.5-preview/draft-to-video.json`](../../../../../catalog/models/kwaivgi/kling-video/v4.5-preview/draft-to-video.json) · Store page: https://www.sandbase.ai/model/kwaivgi/kling-video/v4.5-preview/draft-to-video
