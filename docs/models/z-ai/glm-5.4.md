# Z.ai: GLM 5.4 API: pricing, parameters and code examples

`z-ai/glm-5.4` · LLM · Z-Ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.4 input / $4.4 output per 1M tokens · **Modes:** sync

GLM-5.4 is Z.ai's flagship model for complex software engineering, long-horizon agent work and code-driven tasks such as game building, video editing and 3D modeling. It is the first GLM built on a Loop Transformer, which runs 28 shared layers of the GLM-5 base model twice to reason more deeply without adding parameters. It always runs with reasoning enabled, accepts text, image, video and file input, and supports a 1M-token context window with up to 128K output tokens.

## Pricing

- Input **$1.4** / output **$4.4** per 1M tokens (USD)
- cache read multiplier: 0.1857

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "z-ai/glm-5.4", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='z-ai/glm-5.4', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "z-ai/glm-5.4", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "z-ai/glm-5.4", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GLM-5.4 is Z.ai's flagship model in the GLM-5 series, announced on November 23, 2026 as the company's first model built on a Loop Transformer. It reuses 28 layers of the GLM-5 base model for two passes at the 750B scale, and Z.ai says this reaches "intelligence levels comparable to 2T-3T parameter models." Z.ai presents it as "the start of Generalized Coding", where code becomes the basis for tasks such as video editing, game building and 3D modeling.

### Model specs

| Spec | Value |
|---|---|
| Developer | Z.ai |
| Released | November 23, 2026 |
| Parameters / architecture | About 750B; Loop Transformer that runs 28 shared layers of the GLM-5 base model for two iterations |
| Input | Text, images, video, files |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Thinking | Always on (`thinking.type` accepts only `enabled`); Z.ai recommends `reasoning_effort: max` |
| Vendor model ID | `glm-5.4` |

### Key capabilities

These points come from Z.ai's GLM-5.4 announcement and API docs.

- **Loop Transformer depth.** A group of weight-shared layers runs twice per forward pass, so the model gets deeper without adding parameters. Z.ai adapted an existing pre-trained base through continued training instead of training a looped model from scratch.
- **Cheaper extra loop.** The second pass reuses the first pass's sparse KV cache and attention indices and keeps only its own sliding window of new KV. Z.ai says this keeps the 1M-context deployment cost increase over GLM-5.3 "well under control."
- **Shorter reasoning chains.** In a 30B iso-parameter ablation, Z.ai reports the looped version gained most on math, scientific reasoning and long-context tasks, and average output length fell 10 to 14% on GPQA-Diamond and MMLU-Pro.
- **Generalized Coding with vision.** Unlike text-only GLM-5.3, it accepts images, video and files. Z.ai's demos show it writing code to produce a music video, model a 6-axis robotic arm in FreeCAD, build a complete game, and render a 3D scene with custom GLSL shaders.
- **Speed.** Z.ai reports up to 200 tokens per second off-peak and 70 to 80 tokens per second at peak load.

### When to use it

- Large-scale software engineering and long-horizon agent tasks that need long causal reasoning chains.
- Code-driven work outside classic software: video generation and editing, game building, CAD and 3D modeling.
- Cybersecurity and other ultra-long-chain reasoning tasks Z.ai lists for the model.
- Z.ai notes it can get caught in overly long "marathon thinking" loops; for text-only coding at the same per-token price, GLM-5.3 is the previous flagship, and GLM-5.3-Flash is the low-cost multimodal option.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="z-ai/glm-5.4",
    messages=[{"role": "user", "content": "Write a Python script using build123d that models a simple L-shaped mounting bracket with two bolt holes."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p` and `top_k`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 11 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "In two or three sentences, explain how a looped transformer can reason more deeply without adding parameters." through Chat Completions, trimmed.

```json
{
  "id": "ed6bc4ac-f481…",
  "object": "chat.completion",
  "model": "z-ai/glm-5.4",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "A looped transformer reuses the same block of weights repeatedly instead of stacking distinct layers, so applying it K times gives the model the effective…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 640,
    "completion_tokens_details": {
      "reasoning_tokens": 520
    },
    "prompt_tokens": 32,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 672
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $1.40 |
| Output | $4.40 |
| Cached input (read) | $0.25998 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GLM 5.3](/models/z-ai/glm-5.3): previous text-only flagship on the same GLM-5 base, without the loop architecture
- [GLM 5.3 Flash](/models/z-ai/glm-5.3-flash): smaller 320B multimodal model with a new base, much lower price
- [GLM 5.2](/models/z-ai/glm-5.2): June 2026 long-horizon flagship that GLM-5.3 and GLM-5.4 build on

---
Machine-readable: [`catalog/models/z-ai/glm-5.4.json`](../../../catalog/models/z-ai/glm-5.4.json) · Store page: https://www.sandbase.ai/model/z-ai/glm-5.4
