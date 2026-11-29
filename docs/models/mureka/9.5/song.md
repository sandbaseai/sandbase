# Mureka 9.5 Song API: pricing, parameters and code examples

`mureka/9.5/song` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.75 per run, depending on parameters · **Modes:** async

Mureka 9.5 Song generates a complete song with vocals from your lyrics or from a text description, with genre, vocal gender, reference music, cloned voice and melody controls.

## Pricing

- Depends on parameters (`params.lyrics`).

| parameters | USD |
|---|---|
| defaults | 0.75 |

Formula: `((params.lyrics ?? "") != "" ? 0.225 : 0.75)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/9.5/song", "prompt": "A bright summer love song with a catchy chorus", "styles": ["pop", "rock"]}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/9.5/song', {'prompt': 'A bright summer love song with a catchy chorus', 'styles': ['pop', 'rock']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mureka/9.5/song", {
  "prompt": "A bright summer love song with a catchy chorus",
  "styles": [
    "pop",
    "rock"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mureka/9.5/song", sandbase.Params{
	"prompt": "A bright summer love song with a catchy chorus",
	"styles": []any{"pop", "rock"},
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `gender` | string |  | Preferred vocal gender for lyrics-to-song generation. A reference or cloned voice takes precedence. one of: `female`, `male` |
| `lyrics` | string |  | Lyrics to sing, up to 5,000 characters. Provide `lyrics` for lyrics-to-song, or leave it empty and provide `prompt` for prompt-to-song. Supplying lyrics also lowers the price.  |
| `prompt` | string |  | Describe the song, mood, instrumentation and vocals. Required when `lyrics` is empty (up to 2,000 characters). With `lyrics` it acts as a style control and supports up to 1,024 characters. Cannot be combined with…  |
| `styles` | array |  | One or more genres for prompt-to-song generation. Cannot be used when `lyrics` is provided.  |
| `duration` | integer |  | Target song length in seconds (120–300). If omitted, the model picks the length; the length of the lyrics also affects it. range 120–300 |
| `vocal_id` | string |  | Cloned voice ID (`vocal_id`) returned by `mureka/voice/clone`. Cannot be combined with `melody_id`.  |
| `melody_id` | string |  | Melody ID returned by `mureka/files/upload` with purpose `melody`. Cannot be combined with `prompt`, `reference_id` or `vocal_id`; use it with `lyrics`.  |
| `reference_id` | string |  | Reference-music ID returned by `mureka/files/upload` with purpose `reference`. Cannot be combined with `melody_id`.  |

## Details

Mureka 9.5 Song writes and sings a full song (target length 120–300 seconds via `duration`) from `lyrics` or from a `prompt` alone, and returns a reusable `song_id`.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `lyrics` | string, up to 5,000 chars | — | Lyrics to sing. Provide `lyrics` or `prompt`; with lyrics the song is cheaper. |
| `prompt` | string, up to 2,000 chars | — | Required without `lyrics`. Style control (≤1,024 chars) with lyrics. Not with `melody_id`. |
| `styles` | array of `pop` / `rock` / `jazz` / `r&b` / `edm` / `ambient` / `folk` / `latin` / `k-pop` / `j-pop` / `house` / `gospel` / `lo-fi` | — | Prompt-to-song only; not with `lyrics`. |
| `duration` | integer 120–300 | — | Target length in seconds; omit to let the model decide. |
| `gender` | `female` / `male` | — | Vocal gender; a cloned voice takes precedence. |
| `reference_id` | string | — | From `mureka/files/upload` (purpose `reference`). Not with `melody_id`. |
| `vocal_id` | string | — | From `mureka/voice/clone`. Not with `melody_id`. |
| `melody_id` | string | — | From `mureka/files/upload` (purpose `melody`). Not with `prompt`, `reference_id` or `vocal_id`. |

### Output

- `url`: generated audio file.
- `song_id`: reusable ID for other Mureka models that accept `song_id`.
- `lyrics_sections`: timed lyric sections (times in milliseconds), when available.

### Billing

$0.225 per song when `lyrics` is provided; $0.75 per song when only a prompt (or other inputs without lyrics) is given.

| Request | Price |
|---|---|
| Song from your lyrics | $0.225 |
| Song from a prompt only | $0.75 |

Failed runs are not charged.

### Prompting

- Provide `lyrics` for direct control over the words (and a lower price); use `prompt` + `styles` to let the model write them.
- `melody_id` works with `lyrics` only; leave `prompt`, `reference_id` and `vocal_id` empty.

### Also on SandBase

Related: `mureka/9/song`, `mureka/8/song`, `mureka/lyrics`, `mureka/voice/clone`.

---
Machine-readable: [`catalog/models/mureka/9.5/song.json`](../../../../catalog/models/mureka/9.5/song.json) · Store page: https://www.sandbase.ai/model/mureka/9.5/song
