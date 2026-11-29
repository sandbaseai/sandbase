# Kling Create Voice API: pricing, parameters and code examples

`kwaivgi/kling-video/create-voice` · audio model · KwaiVGI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.007 per call · **Modes:** async

Kling Create Voice turns a 5-30 second voice sample into a reusable custom voice ID. Pass the returned voice_id in voice_ids of kwaivgi/kling-video/v2.6/pro/image-to-video to make generated characters speak in that voice.

## Pricing

- **$0.007 per call** (USD)

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kwaivgi/kling-video/create-voice", "voice_url": "https://static.sandbase.ai/examples/efae8096-8b2c-4f1f-863a-34d32f07b751/input/7fec8eae-2ef6-40b7-a89c-797d101802c0.wav"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kwaivgi/kling-video/create-voice', {'voice_url': 'https://static.sandbase.ai/examples/efae8096-8b2c-4f1f-863a-34d32f07b751/input/7fec8eae-2ef6-40b7-a89c-797d101802c0.wav'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("kwaivgi/kling-video/create-voice", {
  "voice_url": "https://static.sandbase.ai/examples/efae8096-8b2c-4f1f-863a-34d32f07b751/input/7fec8eae-2ef6-40b7-a89c-797d101802c0.wav"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "kwaivgi/kling-video/create-voice", sandbase.Params{
	"voice_url": "https://static.sandbase.ai/examples/efae8096-8b2c-4f1f-863a-34d32f07b751/input/7fec8eae-2ef6-40b7-a89c-797d101802c0.wav",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `voice_url` | string | yes | Voice sample file or URL: .mp3/.wav audio or .mp4/.mov video, 5-30 seconds of clean speech from a single speaker.  |

## Details

Kling Create Voice registers a custom voice from a 5–30 second sample of one clean speaker and returns a `voice_id`. Use it in `voice_ids` of `kwaivgi/kling-video/v2.6/pro/image-to-video` and reference it in the prompt as `<<<voice_1>>>`.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `voice_url` | audio file or URL, required | — | .mp3/.wav audio or .mp4/.mov video, 5–30 seconds, one speaker, no background noise. |

### Output

| Field | Notes |
|---|---|
| `voice_id` | Custom voice ID for Kling video generation. |
| `url` | Preview clip of the voice, when the route returns one. |

### Billing

$0.007 per voice created.

| Request | Price |
|---|---|
| One voice | $0.007 |
| 10 voices | $0.07 |

Failed runs are not charged.

### Also on SandBase

Related: `kwaivgi/kling-video/v2.6/pro/image-to-video`, `kwaivgi/kling-tts`.

---
Machine-readable: [`catalog/models/kwaivgi/kling-video/create-voice.json`](../../../../catalog/models/kwaivgi/kling-video/create-voice.json) · Store page: https://www.sandbase.ai/model/kwaivgi/kling-video/create-voice
