# HeyGen Voice Turbo API (heygen/voice/turbo): pricing, parameters and code examples

`heygen/voice/turbo` · audio model · HeyGen · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/heygen.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=heygen%2Fvoice%2Fturbo#inspect)

**Price:** $0.000544 per run in this example (actual price may vary) · **Modes:** async

HeyGen Voice Turbo turns text into natural, expressive speech in 39 languages with 24 public voices or an instant voice clone from a reference recording. Turbo is the faster, lower-cost tier.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.000544 |

Formula: `len(params.text ?? "") / 1000 * 0.004`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=heygen%2Fvoice%2Fturbo#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=heygen%2Fvoice%2Fturbo#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "heygen/voice/turbo", "language": "en", "reference_audio": "https://static.sandbase.ai/examples/2c502f6e-d560-489f-adbb-72466f11e66c/input/fafd1d8e-92b1-45f4-ae9b-e531f444e364.wav", "text": "Welcome to the hall of old sea charts. These maps were drawn by hand, and some of them show islands that turned out not to exist at all."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('heygen/voice/turbo', {'language': 'en', 'reference_audio': 'https://static.sandbase.ai/examples/2c502f6e-d560-489f-adbb-72466f11e66c/input/fafd1d8e-92b1-45f4-ae9b-e531f444e364.wav', 'text': 'Welcome to the hall of old sea charts. These maps were drawn by hand, and some of them show islands that turned out not to exist at all.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("heygen/voice/turbo", {
  "language": "en",
  "reference_audio": "https://static.sandbase.ai/examples/2c502f6e-d560-489f-adbb-72466f11e66c/input/fafd1d8e-92b1-45f4-ae9b-e531f444e364.wav",
  "text": "Welcome to the hall of old sea charts. These maps were drawn by hand, and some of them show islands that turned out not to exist at all."
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "heygen/voice/turbo", sandbase.Params{
		"language": "en",
		"reference_audio": "https://static.sandbase.ai/examples/2c502f6e-d560-489f-adbb-72466f11e66c/input/fafd1d8e-92b1-45f4-ae9b-e531f444e364.wav",
		"text": "Welcome to the hall of old sea charts. These maps were drawn by hand, and some of them show islands that turned out not to exist at all.",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `text` | string | yes | The text to speak.  |
| `voice` | string |  | HeyGen public voice. Ignored when `reference_audio` is set. one of: `Jonah`, `Nadine`, `Tabitha`, `Soren`, `Elowen`, `Vincent`, `Jocelyn`, `Marielle`, `Corinne`, `Lucian`, `Kieran`, `Hugh` …; default `"Jonah"` |
| `language` | string |  | Language of the text. Detected from the text when omitted. It does not translate the text. one of: `ar`, `be`, `bg`, `ca`, `cs`, `da`, `de`, `el`, `en`, `es`, `fa`, `fi` … |
| `reference_audio` | string |  | Recording of a single speaker to clone instead of using a public voice, as an audio file or URL (MP3, WAV, or OGG). Only the first 3 minutes are used.  |
| `expressiveness_boost` | number |  | How expressive the delivery is. default `1`; range 0–1 |

## Details

HeyGen Voice Turbo speaks up to 5,000 characters of text in 39 languages with 24 public voices or an instant clone of a single-speaker reference recording, and returns a 44.1 kHz WAV file. Turbo is the fast, low-cost tier.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Text to speak. |
| `voice` | string | `Jonah` | Public voice; ignored when `reference_audio` is set. See the schema for supported values. |
| `reference_audio` | audio file or URL | — | Single-speaker clip (MP3/WAV/OGG) to clone; first 3 minutes used. |
| `language` | string | — | Language code; detected from the text when omitted. See the schema for supported values. |
| `expressiveness_boost` | number 0–1 | 1 | 0 = flat, 1 = most expressive. |

### Billing

$0.004 per 1,000 characters of input text, billed per character.

| Text | Price |
|---|---|
| 200 characters | $0.0008 |
| 1,000 characters | $0.004 |
| 5,000 characters | $0.02 |

Failed runs are not charged.

### Prompting

- Use punctuation to guide phrasing; give a clean, single-speaker clip for cloning.

### Also on SandBase

Related: [`heygen/voice`](../voice.md), [`heygen/avatar6/image-to-video`](../avatar6/image-to-video.md).

---
Machine-readable: [`catalog/models/heygen/voice/turbo.json`](../../../../catalog/models/heygen/voice/turbo.json) · Store page: https://www.sandbase.ai/model/heygen/voice/turbo
