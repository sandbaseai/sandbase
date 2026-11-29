# Mureka Song Description API: pricing, parameters and code examples

`mureka/song/describe` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.15 per run, depending on parameters · **Modes:** async

Mureka Song Description analyzes a song and returns a written description with its instruments, genres and descriptive tags.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.15 |

Formula: `0.15`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/song/describe", "audio": "<audio>"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/song/describe', {'audio': '<audio>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mureka/song/describe", {
  "audio": "<audio>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mureka/song/describe", sandbase.Params{
	"audio": "<audio>",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audio` | string | yes | MP3 or M4A song file or URL to analyze, up to 10 MB.  |

## Details

Mureka Song Description listens to an MP3 or M4A song (up to 10 MB) and returns a description, instruments, genres and tags.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | MP3 or M4A, up to 10 MB. |

### Output

- `description`: written description.
- `instruments`, `genres`, `tags`: lists of strings.

### Billing

$0.15 per analyzed song.

| Request | Price |
|---|---|
| One song | $0.15 |
| 10 songs | $1.50 |

Failed runs are not charged.

### Also on SandBase

Related: `mureka/song/recognize`, `mureka/song/transcribe`.

---
Machine-readable: [`catalog/models/mureka/song/describe.json`](../../../../catalog/models/mureka/song/describe.json) · Store page: https://www.sandbase.ai/model/mureka/song/describe
