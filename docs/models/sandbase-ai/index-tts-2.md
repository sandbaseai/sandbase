# Index TTS 2.0 API: pricing, parameters and code examples

`sandbase-ai/index-tts-2` · audio model · sandbase-ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.02 per call · **Modes:** async

Index TTS 2.0 from bilibili's IndexTeam speaks text in the voice of a reference recording (zero-shot cloning) and controls emotion separately through a second reference clip, per-emotion strengths, or a text description.

## Pricing

- Depends on parameters (`usage.duration`).

Formula: `(usage.duration ?? 10.0) * 0.002`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/index-tts-2", "audio": "https://static.sandbase.ai/examples/d8c43903-8f1e-4654-8867-ea8c78ae7ea2/input/4edbff79-d274-4364-a491-e9e46b9f2737.mp3", "emotion_prompt": "You scared me to death! What are you, a ghost?", "should_use_prompt_for_emotion": true, "text": "Hide! He'\''s coming! He'\''s coming to get us!"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase-ai/index-tts-2', {'audio': 'https://static.sandbase.ai/examples/d8c43903-8f1e-4654-8867-ea8c78ae7ea2/input/4edbff79-d274-4364-a491-e9e46b9f2737.mp3', 'emotion_prompt': 'You scared me to death! What are you, a ghost?', 'should_use_prompt_for_emotion': True, 'text': "Hide! He's coming! He's coming to get us!"})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sandbase-ai/index-tts-2", {
  "audio": "https://static.sandbase.ai/examples/d8c43903-8f1e-4654-8867-ea8c78ae7ea2/input/4edbff79-d274-4364-a491-e9e46b9f2737.mp3",
  "emotion_prompt": "You scared me to death! What are you, a ghost?",
  "should_use_prompt_for_emotion": true,
  "text": "Hide! He's coming! He's coming to get us!"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sandbase-ai/index-tts-2", sandbase.Params{
	"audio": "https://static.sandbase.ai/examples/d8c43903-8f1e-4654-8867-ea8c78ae7ea2/input/4edbff79-d274-4364-a491-e9e46b9f2737.mp3",
	"emotion_prompt": "You scared me to death! What are you, a ghost?",
	"should_use_prompt_for_emotion": true,
	"text": "Hide! He's coming! He's coming to get us!",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `text` | string | yes | The text to speak.  |
| `audio` | string | yes | Reference speech audio file or URL; the output is spoken in this voice (zero-shot cloning).  |
| `strength` | number |  | Strength of the emotional style transfer. Higher values give stronger emotional influence. default `1`; range 0–1 |
| `emotion_prompt` | string |  | Text whose emotion is used instead of the spoken text. Requires should_use_prompt_for_emotion.  |
| `emotional_audio` | string |  | Optional audio file or URL whose emotional style is transferred to the output.  |
| `emotional_strengths` | object |  | Per-emotion strengths (0-1) for fine-grained control: happy, angry, sad, afraid, disgusted, melancholic, surprised, calm.  |
| `should_use_prompt_for_emotion` | boolean |  | Derive emotional strengths from the text (or from emotion_prompt when set). Overrides emotional_strengths. default `false` |

## Details

Index TTS 2.0 clones the voice in a reference clip and speaks new text with it. Emotion is controlled separately: from a second reference clip, eight per-emotion strengths, or the emotion inferred from text.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Text to speak. |
| `audio` | audio file or URL, required | — | Voice to clone. |
| `emotional_audio` | audio file or URL | — | Clip whose emotional style is transferred. |
| `strength` | number 0–1 | 1 | Strength of the emotional style transfer. |
| `emotional_strengths` | object of numbers 0–1 | — | `happy`, `angry`, `sad`, `afraid`, `disgusted`, `melancholic`, `surprised`, `calm`. |
| `should_use_prompt_for_emotion` | boolean | false | Infer emotion from the text or `emotion_prompt`; overrides `emotional_strengths`. |
| `emotion_prompt` | string | — | Text describing the emotion; used when `should_use_prompt_for_emotion` is true. |

### Billing

$0.002 per second of generated audio. The quote before submission assumes 10 seconds; the final charge uses the measured output length.

| Output | Price |
|---|---|
| 10 seconds | $0.02 |
| 30 seconds | $0.06 |
| 1 minute | $0.12 |

Failed runs are not charged.

### Prompting

- Use a clean 5–15 second reference clip of a single speaker.
- Pick one emotion control: a reference clip, `emotional_strengths`, or `should_use_prompt_for_emotion`.

---
Machine-readable: [`catalog/models/sandbase-ai/index-tts-2.json`](../../../catalog/models/sandbase-ai/index-tts-2.json) · Store page: https://www.sandbase.ai/model/sandbase-ai/index-tts-2
