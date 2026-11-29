# Mureka Lyrics Generation API: pricing, parameters and code examples

`mureka/lyrics` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.009 per run, depending on parameters · **Modes:** async

Mureka Lyrics Generation writes a song title and complete structured lyrics from a topic, theme or title.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `0.009`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/lyrics", "prompt": "Embrace of Night"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/lyrics', {'prompt': 'Embrace of Night'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mureka/lyrics", {
  "prompt": "Embrace of Night"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mureka/lyrics", sandbase.Params{
	"prompt": "Embrace of Night",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prompt` | string | yes | Topic, theme or title to write the lyrics about.  |

## Details

Mureka Lyrics Generation writes a title and full song lyrics with section labels from a short prompt; the output can go straight into the `lyrics` field of Mureka song models.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Topic, theme or title. |

### Output

- `lyrics`: generated lyrics with section labels.
- `title`: generated song title.

### Billing

$0.009 per set of lyrics.

| Request | Price |
|---|---|
| One request | $0.009 |
| 100 requests | $0.90 |

Failed runs are not charged.

### Prompting

- A short theme or title works; add mood or story details to steer the words.

### Also on SandBase

Related: `mureka/lyrics/extend`, `mureka/9.5/song`.

---
Machine-readable: [`catalog/models/mureka/lyrics.json`](../../../catalog/models/mureka/lyrics.json) · Store page: https://www.sandbase.ai/model/mureka/lyrics
