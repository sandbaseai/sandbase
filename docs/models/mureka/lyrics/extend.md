# Mureka Lyrics Extension API: pricing, parameters and code examples

`mureka/lyrics/extend` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.002 per run, depending on parameters · **Modes:** async

Mureka Lyrics Extension continues existing song lyrics while keeping their theme, structure and section labels.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002 |

Formula: `0.002`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/lyrics/extend", "lyrics": "[Verse]\n In the stormy night, I wander alone\nLost in the rain, feeling like I have been thrown"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/lyrics/extend', {'lyrics': '[Verse]\n In the stormy night, I wander alone\nLost in the rain, feeling like I have been thrown'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mureka/lyrics/extend", {
  "lyrics": "[Verse]\n In the stormy night, I wander alone\nLost in the rain, feeling like I have been thrown"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mureka/lyrics/extend", sandbase.Params{
	"lyrics": "[Verse]\n In the stormy night, I wander alone\nLost in the rain, feeling like I have been thrown",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `lyrics` | string | yes | Existing lyrics to continue from, including any section labels such as [Verse] or [Chorus].  |

## Details

Mureka Lyrics Extension continues lyrics you already have, keeping their theme and section structure.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `lyrics` | string, required | — | Lyrics to continue, with section labels. |

### Output

- `lyrics`: the extended lyrics.

### Billing

$0.002 per extension.

| Request | Price |
|---|---|
| One request | $0.002 |
| 100 requests | $0.20 |

Failed runs are not charged.

### Prompting

- Keep section labels in the input so the continuation follows the same structure.

### Also on SandBase

Related: `mureka/lyrics`, `mureka/9.5/song`.

---
Machine-readable: [`catalog/models/mureka/lyrics/extend.json`](../../../../catalog/models/mureka/lyrics/extend.json) · Store page: https://www.sandbase.ai/model/mureka/lyrics/extend
