# Mureka Voice Clone API: pricing, parameters and code examples

`mureka/voice/clone` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $7.5 per run, depending on parameters · **Modes:** async

Mureka Voice Clone creates a reusable singing voice from a 15–30 second vocal recording and returns a vocal ID for Mureka song generation.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 7.5 |

Formula: `7.5`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/voice/clone", "audio": "<audio>"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/voice/clone', {'audio': '<audio>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mureka/voice/clone", {
  "audio": "<audio>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mureka/voice/clone", sandbase.Params{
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
| `audio` | string | yes | MP3 or M4A vocal sample file or URL, 15–30 seconds and smaller than 10 MB.  |
| `description` | string |  | Optional text describing the cloned voice, up to 1,024 characters.  |

## Details

Mureka Voice Clone turns a 15–30 second vocal sample into a `vocal_id` that the `vocal_id` field of `mureka/9.5/song`, `mureka/9/song` and `mureka/8/song` accepts.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | MP3/M4A vocal, 15–30 s, < 10 MB. |
| `description` | string, up to 1,024 chars | — | Note to identify the voice. |

### Output

- `vocal_id`: pass it as `vocal_id` to Mureka song models.
- `description`, `created_at`: voice details.

### Billing

$7.50 per cloned voice.

| Request | Price |
|---|---|
| One voice | $7.50 |

Failed runs are not charged.

### Prompting

- Use a clean solo vocal with no backing music.

### Also on SandBase

Related: `mureka/9.5/song`.

---
Machine-readable: [`catalog/models/mureka/voice/clone.json`](../../../../catalog/models/mureka/voice/clone.json) · Store page: https://www.sandbase.ai/model/mureka/voice/clone
