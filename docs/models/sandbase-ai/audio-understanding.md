# Audio Understanding API: pricing, parameters and code examples

`sandbase-ai/audio-understanding` · audio model · SandBase AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** async

Analyzes an audio recording and answers a question about it in text, such as what is being discussed, who is speaking or what emotions are expressed. An optional detailed mode returns a longer analysis.

## Pricing

- Depends on parameters (`params.audio`).

Formula: `Math.ceil((media_duration(params.audio) ?? 600.0) / 5.0) * 0.01`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/audio-understanding", "audio": "https://static.sandbase.ai/examples/e7689774-e5a2-470c-b0ef-6616c9d25d86/input/c135d046-fb4d-4a12-b396-8f852d6bd1bf.mp3", "prompt": "What is being discussed in this audio?"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase-ai/audio-understanding', {'audio': 'https://static.sandbase.ai/examples/e7689774-e5a2-470c-b0ef-6616c9d25d86/input/c135d046-fb4d-4a12-b396-8f852d6bd1bf.mp3', 'prompt': 'What is being discussed in this audio?'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sandbase-ai/audio-understanding", {
  "audio": "https://static.sandbase.ai/examples/e7689774-e5a2-470c-b0ef-6616c9d25d86/input/c135d046-fb4d-4a12-b396-8f852d6bd1bf.mp3",
  "prompt": "What is being discussed in this audio?"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sandbase-ai/audio-understanding", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/e7689774-e5a2-470c-b0ef-6616c9d25d86/input/c135d046-fb4d-4a12-b396-8f852d6bd1bf.mp3",
	"prompt": "What is being discussed in this audio?",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audio` | string | yes | Audio file or URL to analyze.  |
| `prompt` | string | yes | The question or prompt about the audio content (1–10,000 characters).  |
| `detailed_analysis` | boolean |  | Whether to request a more detailed analysis of the audio. default `false` |

## Details

Ask a question about an audio recording and get a text answer: topics, speakers, emotions, sounds and more.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Recording to analyze. |
| `prompt` | string, required | — | Question about the audio, up to 10,000 characters. |
| `detailed_analysis` | boolean | false | Ask for a longer, more detailed answer. |

### Output

| Field | Notes |
|---|---|
| `text` | Answer to the prompt. |

### Billing

$0.01 per started 5 seconds of input audio ($0.12 per minute), using the measured audio length. If the length cannot be read, the quote assumes 10 minutes.

| Audio | Price |
|---|---|
| 5 s | $0.01 |
| 1 min | $0.12 |
| 5 min | $0.60 |

Failed runs are not charged.

### Prompting

- Ask one specific question per request, such as the main topic, the number of speakers or the mood.

---
Machine-readable: [`catalog/models/sandbase-ai/audio-understanding.json`](../../../catalog/models/sandbase-ai/audio-understanding.json) · Store page: https://www.sandbase.ai/model/sandbase-ai/audio-understanding
