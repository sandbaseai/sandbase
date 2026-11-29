# Lyria 3 Pro Preview API: pricing, parameters and code examples

`google/lyria-3-pro-preview` · audio model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0 input / $0 output per 1M tokens · **Modes:** async

Lyria 3 Pro is Google's music generation model for full-length songs up to about three minutes, with verses, choruses, bridges, vocals, and timed lyrics. It generates 48 kHz stereo MP3 audio from a text prompt, optionally guided by an image.

## Pricing

- Input **$0** / output **$0** per 1M tokens (USD)

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/lyria-3-pro-preview", "image": "https://static.sandbase.ai/examples/15c51259-b4ab-44ae-8bfd-e2773cc73f09/input/edee4862-3a49-42d5-a6c4-889ced921910.png", "prompt": "An energetic electronic dance track with soaring synth leads, punchy four-on-the-floor kick drums, and a catchy vocal hook singing '\''Feel the rhythm, feel the night'\''. 128 BPM."}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/lyria-3-pro-preview', {'image': 'https://static.sandbase.ai/examples/15c51259-b4ab-44ae-8bfd-e2773cc73f09/input/edee4862-3a49-42d5-a6c4-889ced921910.png', 'prompt': "An energetic electronic dance track with soaring synth leads, punchy four-on-the-floor kick drums, and a catchy vocal hook singing 'Feel the rhythm, feel the night'. 128 BPM."})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("google/lyria-3-pro-preview", {
  "image": "https://static.sandbase.ai/examples/15c51259-b4ab-44ae-8bfd-e2773cc73f09/input/edee4862-3a49-42d5-a6c4-889ced921910.png",
  "prompt": "An energetic electronic dance track with soaring synth leads, punchy four-on-the-floor kick drums, and a catchy vocal hook singing 'Feel the rhythm, feel the night'. 128 BPM."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "google/lyria-3-pro-preview", sandbase.Params{
	"image": "https://static.sandbase.ai/examples/15c51259-b4ab-44ae-8bfd-e2773cc73f09/input/edee4862-3a49-42d5-a6c4-889ced921910.png",
	"prompt": "An energetic electronic dance track with soaring synth leads, punchy four-on-the-floor kick drums, and a catchy vocal hook singing 'Feel the rhythm, feel the night'. 128 BPM.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string |  | Optional image file or URL used as inspiration; the music will match the mood and theme of the image.  |
| `prompt` | string | yes | The text prompt describing the music you want to generate. Include genre, mood, instrumentation, tempo, and vocal style for best results. Supports vocals, lyrics, and multiple languages.  |

## Details

Lyria 3 Pro is Google's music model for full songs up to about three minutes: verses, choruses, and bridges with vocals and lyrics. An optional image sets the mood.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, up to 5000 chars, required | — | Genre, mood, instruments, tempo, vocal style, and lyrics. Up to 5,000 characters. |
| `image` | image file or URL | — | Optional image whose mood the music should match. |

### Output

| Field | Notes |
|---|---|
| `url` | MP3 file. |
| `lyrics` | Lyrics and caption the model used, when available. |

### Billing

$0.08 per song.

| Request | Price |
|---|---|
| One song | $0.08 |
| 10 songs | $0.80 |

Failed runs are not charged.

### Prompting

- Name the genre, tempo, and instrumentation first, then the vocal style.
- Mark lyric sections, e.g. `[Verse]`, `[Chorus]`.

### Also on SandBase

Related: `google/lyria-3.5`, `google/lyria-3-clip-preview`, `google/lyria-2`.

---
Machine-readable: [`catalog/models/google/lyria-3-pro-preview.json`](../../../catalog/models/google/lyria-3-pro-preview.json) · Store page: https://www.sandbase.ai/model/google/lyria-3-pro-preview
