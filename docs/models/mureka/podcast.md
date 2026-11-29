# Mureka Podcast API: pricing, parameters and code examples

`mureka/podcast` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.115 per call · **Modes:** async

Mureka Podcast generates multi-speaker podcast audio from up to 10 ordered conversation turns, each with its own text and built-in voice.

## Pricing

- Depends on parameters (`usage.duration`).

Formula: `(usage.duration ?? 60.0) / 60.0 * 0.115`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/podcast", "conversations": [{"text": "Welcome back to the show. Today we talk about AI music.", "voice": "Ethan"}, {"text": "Thanks, it is a great time to be making songs.", "voice": "Victoria"}]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/podcast', {'conversations': [{'text': 'Welcome back to the show. Today we talk about AI music.', 'voice': 'Ethan'}, {'text': 'Thanks, it is a great time to be making songs.', 'voice': 'Victoria'}]})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mureka/podcast", {
  "conversations": [
    {
      "text": "Welcome back to the show. Today we talk about AI music.",
      "voice": "Ethan"
    },
    {
      "text": "Thanks, it is a great time to be making songs.",
      "voice": "Victoria"
    }
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mureka/podcast", sandbase.Params{
	"conversations": []any{map[string]any{
		"text": "Welcome back to the show. Today we talk about AI music.",
		"voice": "Ethan",
	}, map[string]any{
		"text": "Thanks, it is a great time to be making songs.",
		"voice": "Victoria",
	}},
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `conversations` | array | yes | Ordered conversation turns (1–10). Each turn has `text` (1–400 characters) and `voice` (`Ethan`, `Victoria`, `Jake`, `Luna` or `Emma`).  |

## Details

Mureka Podcast turns an ordered script of up to 10 turns (400 characters each) into one multi-speaker audio file, with a built-in voice per turn.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `conversations` | array of `{text, voice}`, required, 1–10 turns | — | `text` up to 400 chars; `voice` is `Ethan` / `Victoria` / `Jake` / `Luna` / `Emma`. |

### Output

- `url`: generated audio file.
- `song_id`: reusable ID for other Mureka models that accept `song_id`.
- `lyrics_sections`: timed lyric sections (times in milliseconds), when available.

### Billing

$0.115 per minute of generated audio, prorated by the second. The quote before submission assumes 1 minute; the final charge uses the measured output length.

| Audio length | Price |
|---|---|
| 1 min | $0.115 |
| 5 min | $0.575 |
| 10 min | $1.15 |

Failed runs are not charged.

### Prompting

- Alternate voices between turns to make the speakers easy to tell apart.

### Also on SandBase

Related: `mureka/speech`.

---
Machine-readable: [`catalog/models/mureka/podcast.json`](../../../catalog/models/mureka/podcast.json) · Store page: https://www.sandbase.ai/model/mureka/podcast
