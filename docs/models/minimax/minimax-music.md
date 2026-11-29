# MiniMax Music 01 API: pricing, parameters and code examples

`minimax/minimax-music` · audio model · MiniMax · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.035 per run, depending on parameters · **Modes:** async

MiniMax Music 01 generates a full song with vocals and accompaniment from your lyrics, following the style and voice of a reference song longer than 15 seconds.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.035 |

Formula: `0.035`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "minimax/minimax-music", "lyrics": "## Fast and Limitless   \n In the heart of the code, where dreams collide,   \n\nFAL'\''s the name, taking tech for a ride.    \nGenerative media, blazing the trail,   \n\nFast inference power, we'\''ll never fail.\n##", "reference_audio": "https://static.sandbase.ai/examples/be5cfbe6-c169-42e4-b4fb-473842dadb71/input/48b89f9e-5852-4d45-8329-4981bb64b673.mp3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('minimax/minimax-music', {'lyrics': "## Fast and Limitless   \n In the heart of the code, where dreams collide,   \n\nFAL's the name, taking tech for a ride.    \nGenerative media, blazing the trail,   \n\nFast inference power, we'll never fail.\n##", 'reference_audio': 'https://static.sandbase.ai/examples/be5cfbe6-c169-42e4-b4fb-473842dadb71/input/48b89f9e-5852-4d45-8329-4981bb64b673.mp3'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("minimax/minimax-music", {
  "lyrics": "## Fast and Limitless   \n In the heart of the code, where dreams collide,   \n\nFAL's the name, taking tech for a ride.    \nGenerative media, blazing the trail,   \n\nFast inference power, we'll never fail.\n##",
  "reference_audio": "https://static.sandbase.ai/examples/be5cfbe6-c169-42e4-b4fb-473842dadb71/input/48b89f9e-5852-4d45-8329-4981bb64b673.mp3"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "minimax/minimax-music", sandbase.Params{
	"lyrics": "## Fast and Limitless   \n In the heart of the code, where dreams collide,   \n\nFAL's the name, taking tech for a ride.    \nGenerative media, blazing the trail,   \n\nFast inference power, we'll never fail.\n##",
	"reference_audio": "https://static.sandbase.ai/examples/be5cfbe6-c169-42e4-b4fb-473842dadb71/input/48b89f9e-5852-4d45-8329-4981bb64b673.mp3",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `lyrics` | string | yes | Lyrics to sing, up to 600 characters. Use a newline between lines and a blank line for a pause; wrap the lyrics in ## to add accompaniment.  |
| `reference_audio` | string | yes | Reference song file or URL that contains both music and vocals. Must be a .wav or .mp3 file longer than 15 seconds.  |

## Details

MiniMax Music 01 writes a full song with vocals from your lyrics, matching the style and voice of a reference song.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `lyrics` | string, up to 600 chars, required | — | Up to 600 characters. Newline between lines, blank line for a pause, wrap in `##` to add accompaniment. |
| `reference_audio` | audio file or URL, required | — | Song with music and vocals, .wav or .mp3, longer than 15 s. |

### Billing

$0.035 per song.

| Request | Price |
|---|---|
| One song | $0.035 |
| 10 songs | $0.35 |

Failed runs are not charged.

### Prompting

- Pick a reference song whose genre and voice you want; the lyrics set the words and structure.

### Also on SandBase

Related: `minimax/music/2.6`, `minimax/music/3`, `minimax/music/2.5`.

---
Machine-readable: [`catalog/models/minimax/minimax-music.json`](../../../catalog/models/minimax/minimax-music.json) · Store page: https://www.sandbase.ai/model/minimax/minimax-music
