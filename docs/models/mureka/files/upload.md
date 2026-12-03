# Mureka File Upload API: pricing, parameters and code examples

`mureka/files/upload` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.01 per run, depending on parameters · **Modes:** async

Mureka File Upload stores an audio, image or video file with Mureka and returns a reusable ID for other Mureka models, such as reference, melody, remix, voice or soundtrack inputs.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.01 |

Formula: `0.01`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/files/upload", "file": "https://static.sandbase.ai/examples/94a01361-5278-464b-8360-b337262f05e7/input/39944de1-1946-4001-8cd4-3a39b3316f1f.mp3", "purpose": "audio"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/files/upload', {'file': 'https://static.sandbase.ai/examples/94a01361-5278-464b-8360-b337262f05e7/input/39944de1-1946-4001-8cd4-3a39b3316f1f.mp3', 'purpose': 'audio'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mureka/files/upload", {
  "file": "https://static.sandbase.ai/examples/94a01361-5278-464b-8360-b337262f05e7/input/39944de1-1946-4001-8cd4-3a39b3316f1f.mp3",
  "purpose": "audio"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mureka/files/upload", sandbase.Params{
	"file": "https://static.sandbase.ai/examples/94a01361-5278-464b-8360-b337262f05e7/input/39944de1-1946-4001-8cd4-3a39b3316f1f.mp3",
	"purpose": "audio",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `file` | string | yes | MP3 or M4A audio file or URL to upload (WAV is not accepted; also accepts video and image files or URLs for purpose `soundtrack`, and images for `lyrics-video`). Up to 10 MB; for purpose `soundtrack`, videos up to 100…  |
| `purpose` | string | yes | Where the returned ID will be used: `reference` → `reference_id` and `melody` → `melody_id` in `mureka/9.5/song`, `mureka/9/song`, `mureka/8/song`; `instrumental` → `instrumental_id` in the Mureka instrumental models;… one of: `reference`, `melody`, `instrumental`, `voice`, `audio`, `remix`, `soundtrack`, `lyrics-video` |

## Details

Mureka File Upload uploads a file to Mureka and returns an `id` that other Mureka models accept as `reference_id`, `melody_id`, `instrumental_id`, `upload_audio_id`, `voice_id`, `image_id`, `video_id` or `background_id`, depending on `purpose`.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `file` | audio, video or image file or URL, required | — | Audio must be MP3 or M4A (WAV is rejected). Max 10 MB (soundtrack: video 100 MB, image 50 MB). |
| `purpose` | `reference` / `melody` / `instrumental` / `voice` / `audio` / `remix` / `soundtrack` / `lyrics-video`, required | — | Decides which Mureka field accepts the returned ID. |

### Output

- `id`: uploaded-file ID for the field matching `purpose`.
- `purpose`, `filename`, `bytes`, `created_at`: upload details.

### Billing

$0.01 per uploaded file.

| Request | Price |
|---|---|
| One upload | $0.01 |
| 100 uploads | $1.00 |

Failed runs are not charged.

### Also on SandBase

Related: `mureka/9.5/song`, `mureka/song/edit`, `mureka/9.5/song/remix`.

---
Machine-readable: [`catalog/models/mureka/files/upload.json`](../../../../catalog/models/mureka/files/upload.json) · Store page: https://www.sandbase.ai/model/mureka/files/upload
