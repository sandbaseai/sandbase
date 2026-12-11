# Video to Prompt API: pricing, parameters and code examples

`sandbase/video-to-prompt` · data API · SandBase · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.01 per run, depending on parameters · **Modes:** sync

Watch a clip and write a text-to-video prompt for Sora, Veo, Kling or any model, with a negative prompt and a shot list.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.01 |

Formula: `0.01`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase/video-to-prompt"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase/video-to-prompt', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sandbase/video-to-prompt", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sandbase/video-to-prompt", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sandbase/video-to-prompt` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `video` | string |  | Base64 MP4, MOV or WebM (or a data URL), up to 20 MB. Send this, video_url or frames.  |
| `width` | integer |  | With frames: video width in pixels.  |
| `detail` | string |  | short or detailed (default). one of: `short`, `detailed` |
| `frames` | array |  | Instead of a video: 2 to 8 frames {image: base64 JPEG/PNG/WebP up to 300 kB, at: seconds}.  |
| `height` | integer |  | With frames: video height in pixels.  |
| `target` | string |  | general (default), sora, veo or kling. one of: `general`, `sora`, `veo`, `kling` |
| `duration` | number |  | With frames: clip length in seconds.  |
| `video_url` | string |  | Public https URL of an MP4, MOV or WebM up to 20 MB. The first 60 seconds are read.  |

## Details

Send a clip and get back a prompt that recreates it with a text-to-video model, plus a negative prompt and a shot list.

### Input

- `video_url`: a public https URL, or `video`: base64 MP4, MOV or WebM. Up to 20 MB; the first 60 seconds are read, with motion and camera moves.
- Or `frames`: 2 to 8 stills `{image, at}`, with optional `duration`, `width`, `height`.
- `target`: `general` (default), `sora`, `veo` or `kling`.
- `detail`: `short` or `detailed` (default).

### Example

```bash
curl https://api.sandbase.ai/v1/api/sandbase/video-to-prompt \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"video_url":"https://example.com/clip.mp4","target":"veo"}'
```

The answer is in `outputs[0].data`: `prompt`, `negative_prompt`, `shots`, `target`, `detail`, `source`, `model`.

### Price

$0.01 per call. Calls that fail (bad input, unreadable or refused video) are not charged.

Videos with nudity, sexual content or graphic violence are refused.

---
Machine-readable: [`catalog/models/sandbase/video-to-prompt.json`](../../../catalog/models/sandbase/video-to-prompt.json) · Store page: https://www.sandbase.ai/model/sandbase/video-to-prompt
