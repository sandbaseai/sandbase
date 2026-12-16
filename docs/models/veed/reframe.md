# VEED Reframe API: pricing, parameters and code examples

`veed/reframe` · video generation model · VEED · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $5 per call · **Modes:** async

VEED Reframe turns a landscape, square or 4:5 talking video into a 9:16 vertical video that follows the active speaker by voice, with optional burned-in word-timed captions. Up to 10 minutes of input, output up to 1080x1920 with the original audio.

## Pricing

- Depends on parameters (`params.video`, `usage.duration`).

Formula: `Math.max(1.0, Math.ceil((usage.duration ?? media_duration(params.video) ?? 600.0) / 60.0)) * 0.50`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "veed/reframe", "captions": "highlight", "video": "https://static.sandbase.ai/examples/3d0a89b9-8669-49ec-ba69-48e61a8cccad/input/2213e457-d87d-41d5-9ee6-f2f824f7ed07.mp4"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('veed/reframe', {'captions': 'highlight', 'video': 'https://static.sandbase.ai/examples/3d0a89b9-8669-49ec-ba69-48e61a8cccad/input/2213e457-d87d-41d5-9ee6-f2f824f7ed07.mp4'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("veed/reframe", {
  "captions": "highlight",
  "video": "https://static.sandbase.ai/examples/3d0a89b9-8669-49ec-ba69-48e61a8cccad/input/2213e457-d87d-41d5-9ee6-f2f824f7ed07.mp4"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "veed/reframe", sandbase.Params{
	"captions": "highlight",
	"video": "https://static.sandbase.ai/examples/3d0a89b9-8669-49ec-ba69-48e61a8cccad/input/2213e457-d87d-41d5-9ee6-f2f824f7ed07.mp4",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `video` | string | yes | Video to reframe to 9:16, wider than 9:16 (landscape, square or 4:5), up to 10 minutes. It needs an audio track: the active speaker is found by voice.  |
| `captions` | string |  | Burn word-timed captions into the output, placed where the layout leaves room for them: clean (white text with an outline), boxed (black text on a white box), highlight (the spoken word in colour), pill (the spoken… one of: `none`, `clean`, `boxed`, `highlight`, `pill`; default `"none"` |
| `accent_color` | string |  | #rrggbb for the spoken word: its text in the highlight captions (yellow #ffd43b by default), its pill in the pill captions (violet #7b61ff by default). The other styles do not mark the spoken word and ignore it.  |

## Details

VEED Reframe turns a landscape, square or 4:5 talking video into a 9:16 vertical video. It finds the active speaker by voice and keeps them in frame, and can burn in word-timed captions.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | video URL, required | — | Wider than 9:16 (landscape, square or 4:5), with an audio track, up to 10 minutes. mp4, mov, mkv, webm and similar. |
| `captions` | `none` / `clean` / `boxed` / `highlight` / `pill` | `none` | `clean`: white text with outline. `boxed`: black text on a white box. `highlight`: spoken word in colour. `pill`: spoken word on a coloured pill. |
| `accent_color` | `#rrggbb` | — | Colour for the spoken word in `highlight` (default yellow #ffd43b) and `pill` (default violet #7b61ff). Other styles ignore it. |
### Billing
$0.50 per minute of video, rounded up to whole minutes, 1-minute minimum. Captions do not change the price.
| Video length | Price |
|---|---|
| Up to 1 min | $0.50 |
| 3 min | $1.50 |
| 10 min (max) | $5.00 |
The balance check before a run assumes 10 minutes when the video length cannot be read. The final charge uses the actual length. Failed runs are not charged.
### Prompting
- Use footage where the speaker is clearly audible; reframing follows the voice.
### Limits
- Input must be wider than 9:16 and include audio.
- Output is 9:16 H.264 MP4 at the source height, at most 1080x1920, with the source audio.
### Also on SandBase
- `veed/subtitles`: add styled subtitles without reframing.
- `veed/fabric-1.0/image-to-video`: talking video from an image and audio.

---
Machine-readable: [`catalog/models/veed/reframe.json`](../../../catalog/models/veed/reframe.json) · Store page: https://www.sandbase.ai/model/veed/reframe
