# Mureka 9.5 Instrumental API: pricing, parameters and code examples

`mureka/9.5/instrumental` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.225 per run, depending on parameters · **Modes:** async

Mureka 9.5 Instrumental generates instrumental music without vocals from a text description or from an uploaded instrumental reference.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.225 |

Formula: `0.225`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/9.5/instrumental", "prompt": "Calm lo-fi beat with warm piano and soft vinyl crackle"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/9.5/instrumental', {'prompt': 'Calm lo-fi beat with warm piano and soft vinyl crackle'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mureka/9.5/instrumental", {
  "prompt": "Calm lo-fi beat with warm piano and soft vinyl crackle"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mureka/9.5/instrumental", sandbase.Params{
	"prompt": "Calm lo-fi beat with warm piano and soft vinyl crackle",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prompt` | string |  | Description of the desired instrumental. Provide exactly one of `prompt` or `instrumental_id`.  |
| `instrumental_id` | string |  | Instrumental reference ID returned by `mureka/files/upload` with purpose `instrumental`. Provide exactly one of `prompt` or `instrumental_id`.  |

## Details

Mureka 9.5 Instrumental composes a vocal-free track from a `prompt` or an uploaded instrumental reference (`instrumental_id`).

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, up to 1,024 chars | — | Describe the instrumental. One of `prompt` / `instrumental_id`. |
| `instrumental_id` | string | — | From `mureka/files/upload` (purpose `instrumental`). One of `prompt` / `instrumental_id`. |

### Output

- `url`: generated audio file.
- `song_id`: reusable ID for other Mureka models that accept `song_id`.
- `lyrics_sections`: timed lyric sections (times in milliseconds), when available.

### Billing

$0.225 per track. Each request returns one result.

| Request | Price |
|---|---|
| One track | $0.225 |
| 10 tracks | $2.25 |

Failed runs are not charged.

### Prompting

- Name genre, instruments, tempo and mood in `prompt`.

### Also on SandBase

Related: `mureka/9/instrumental`, `mureka/8/instrumental`.

---
Machine-readable: [`catalog/models/mureka/9.5/instrumental.json`](../../../../catalog/models/mureka/9.5/instrumental.json) · Store page: https://www.sandbase.ai/model/mureka/9.5/instrumental
