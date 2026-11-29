# ACE-Step Prompt to Audio API: pricing, parameters and code examples

`ace/ace-step/prompt-to-audio` · audio model · ACE Studio · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.001 to $0.048 per run, depending on parameters · **Modes:** async

ACE-Step Prompt to Audio turns a plain-language music brief into a complete song up to 4 minutes, writing the genre tags and lyrics for you, or an instrumental track.

## Pricing

- Depends on parameters (`params.duration`).

| parameters | USD |
|---|---|
| duration=5 | 0.001 |
| duration=60 | 0.012 |
| duration=240 | 0.048 |

Formula: `(params.duration ?? 60.0) * 0.0002`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ace/ace-step/prompt-to-audio", "prompt": "A lofi hiphop song with a chill vibe about a sunny day on the boardwalk."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ace/ace-step/prompt-to-audio', {'prompt': 'A lofi hiphop song with a chill vibe about a sunny day on the boardwalk.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ace/ace-step/prompt-to-audio", {
  "prompt": "A lofi hiphop song with a chill vibe about a sunny day on the boardwalk."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ace/ace-step/prompt-to-audio", sandbase.Params{
	"prompt": "A lofi hiphop song with a chill vibe about a sunny day on the boardwalk.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seed` | integer |  | Random seed for reproducible results. Leave empty for a random seed.  |
| `prompt` | string | yes | Description of the song to generate. ACE-Step writes the tags and lyrics from it.  |
| `duration` | number |  | Length of the generated audio in seconds (5–240). default `60`; range 5–240 |
| `instrumental` | boolean |  | When true, generates an instrumental track without vocals. default `false` |

## Details

ACE-Step Prompt to Audio writes a full song up to 4 minutes from a plain-language brief; it generates the tags and lyrics itself.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Genre, mood, and what the song is about. |
| `instrumental` | boolean | false | Generate without vocals. |
| `duration` | number 5–240 | 60 | Length in seconds. |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Output

| Field | Notes |
|---|---|
| `url` | WAV file. |
| `tags` | Genre tags ACE-Step wrote. |
| `lyrics` | Lyrics ACE-Step wrote. |
| `seed` | Seed used; pass it back to reproduce. |

### Billing

$0.0002 per second of generated audio.

| Length | Price |
|---|---|
| 30 s | $0.006 |
| 60 s | $0.012 |
| 240 s | $0.048 |

Failed runs are not charged.

### Prompting

- Say what the song is about; the returned `tags` and `lyrics` can be edited and sent to `ace/ace-step`.

### Also on SandBase

Related: `ace/ace-step`, `ace/ace-step/audio-to-audio`, `ace/ace-step/audio-inpaint`, `ace/ace-step/audio-outpaint`.

---
Machine-readable: [`catalog/models/ace/ace-step/prompt-to-audio.json`](../../../../catalog/models/ace/ace-step/prompt-to-audio.json) · Store page: https://www.sandbase.ai/model/ace/ace-step/prompt-to-audio
