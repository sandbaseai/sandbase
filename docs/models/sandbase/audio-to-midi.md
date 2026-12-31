# Audio to MIDI API: pricing, parameters and code examples

`sandbase/audio-to-midi` · audio model · SandBase · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/sandbase.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sandbase%2Faudio-to-midi#inspect)

**Price:** variable (reference: $0.1) · **Modes:** async

Transcribe a recording into a MIDI file. Select instruments, adjust timing quantization, preserve velocity and optionally return note data or separated tracks.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.1**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sandbase%2Faudio-to-midi#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sandbase%2Faudio-to-midi#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase/audio-to-midi", "include_notes": true, "input_url": "https://static.sandbase.ai/examples/1f88ee09-38d2-470a-a90c-2e3c16132e95/input/e8723fdf-d507-4398-a66c-5b5fc7091f5c.wav", "transcription_mode": "solo_piano"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase/audio-to-midi', {'include_notes': True, 'input_url': 'https://static.sandbase.ai/examples/1f88ee09-38d2-470a-a90c-2e3c16132e95/input/e8723fdf-d507-4398-a66c-5b5fc7091f5c.wav', 'transcription_mode': 'solo_piano'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sandbase/audio-to-midi", {
  "include_notes": true,
  "input_url": "https://static.sandbase.ai/examples/1f88ee09-38d2-470a-a90c-2e3c16132e95/input/e8723fdf-d507-4398-a66c-5b5fc7091f5c.wav",
  "transcription_mode": "solo_piano"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "sandbase/audio-to-midi", sandbase.Params{
		"include_notes": true,
		"input_url": "https://static.sandbase.ai/examples/1f88ee09-38d2-470a-a90c-2e3c16132e95/input/e8723fdf-d507-4398-a66c-5b5fc7091f5c.wav",
		"transcription_mode": "solo_piano",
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
| `quantize` | string |  | Snap note timing to a musical grid, or keep the detected timing. one of: `none`, `1/4`, `1/8`, `1/16`, `1/32`; default `"none"` |
| `input_url` | string | yes | Public HTTP(S) URL of the source audio file.  |
| `instruments` | array |  | Select stems to transcribe. Omit to include all instruments.  |
| `export_stems` | boolean |  | Request MP3 stem and accompaniment URLs in meta.stems when available. default `false` |
| `include_notes` | boolean |  | Include individual notes and the truncation flag in the result metadata. default `false` |
| `detect_velocity` | boolean |  | Estimate MIDI note velocity from the performance. default `true` |
| `transcription_mode` | string |  | Choose automatic detection, full mix, solo piano, solo instrument or fast transcription. one of: `auto`, `full_mix`, `solo_piano`, `solo_instrument`, `fast`; default `"auto"` |

## Details

Submit an accessible audio URL to convert the recording to a downloadable MIDI file. The standard tier runs asynchronously.

### Request

```json
{
  "model": "sandbase/audio-to-midi",
  "input_url": "https://example.org/recording.wav",
  "transcription_mode": "solo_piano",
  "quantize": "1/16",
  "detect_velocity": true,
  "include_notes": true,
  "export_stems": false
}
```

Use POST /v1/run. Supply model parameters at the top level. The platform reserves mode for request execution. Use transcription_mode for audio processing.

### Parameters

- input_url (required) accepts an HTTP or HTTPS URL that the worker can fetch. The worker supports MP3, WAV, FLAC, OGG, AAC and M4A, up to 100 MiB and 30 minutes.
- transcription_mode defaults to auto. Other options are full_mix, solo_piano, solo_instrument and fast.
- instruments accepts a list of piano, vocals, bass, guitar, drums and other. Omit it for all instruments.
- quantize defaults to none. Choose 1/4, 1/8, 1/16 or 1/32 for grid alignment.
- detect_velocity defaults to true.
- include_notes defaults to false. Enable it for meta.notes and meta.notes_truncated.
- export_stems defaults to false. Enable it to request separated MP3 tracks and the no_vocals accompaniment in meta.stems when available.

### Result

Poll GET /v1/run/{id} until a terminal status. On success, download outputs[0].url and read outputs[0].meta for tempo, meter, key, duration, instruments and processing times.

### Pricing

$0.10 per minute of source audio, prorated by duration. A 3-minute recording costs $0.30. The worker reports the decoded audio duration. When this is unavailable, the server uses the probed input duration. If the duration cannot be determined, the 30-minute maximum applies ($3.00). Estimates can show this maximum before processing.

---
Machine-readable: [`catalog/models/sandbase/audio-to-midi.json`](../../../catalog/models/sandbase/audio-to-midi.json) · Store page: https://www.sandbase.ai/model/sandbase/audio-to-midi
