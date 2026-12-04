# Z.ai: GLM 5.3 Flash API: pricing, parameters and code examples

`z-ai/glm-5.3-flash` · LLM · Z-Ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.15 input / $0.5 output per 1M tokens · **Modes:** sync

GLM-5.3-Flash is the first native multimodal model in Z.ai's GLM-5 series, a 320B-parameter mixture-of-experts model with 18B active parameters that combines sparse and linear attention to cut long-context compute and KV cache. Vision is built into its coding loop, letting it inspect rendered interfaces and GUI feedback for frontend, game and computer-use work, and it also handles office documents and financial research. Z.ai reports it outperforms GLM-5.2; GLM-5.3-FlashX serves it at higher speed.

## Pricing

- Input **$0.15** / output **$0.5** per 1M tokens (USD)
- cache read multiplier: 0.2

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "z-ai/glm-5.3-flash", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='z-ai/glm-5.3-flash', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "z-ai/glm-5.3-flash", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "z-ai/glm-5.3-flash", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GLM-5.3-Flash is the first natively multimodal model in Z.ai's GLM-5 series, released on August 26, 2026 with open weights. It is a 320B-parameter mixture-of-experts model with 18B active parameters on a newly trained base, and Z.ai says it "outperforms GLM-5.2 across benchmarks and real-world workloads at one-tenth the price." Z.ai builds vision into the coding loop so the model can render, inspect and fix its own visual output.

### Model specs

| Spec | Value |
|---|---|
| Developer | Z.ai |
| Released | August 26, 2026 |
| Parameters / architecture | 320B total, 18B active mixture of experts, 45 layers; hybrid linear plus sparse attention with IndexPool and Manifold-Constrained Hyper-Connections |
| Input | Text, images, video, files |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |
| Thinking | Always on (`thinking.type` accepts only `enabled`); `reasoning_effort` `low`, `high` or `max` (default `max`) |
| Languages | English, Chinese (model card tags) |
| License | MIT (open weights) |
| Vendor model ID | `glm-5.3-flash` |

### Key capabilities

These points come from Z.ai's GLM-5.3-Flash announcement, API docs and Hugging Face model card.

- **Beats GLM-5.2 at lower cost.** Z.ai reports 63.4 on DeepSWE v1.1 (GLM-5.2: 46.2) and 48.8 on AutomationBench (GLM-5.2: 26.2). On Z.ai Code Bench at max effort it scores 29.0 against Claude Opus 4.8's 29.5.
- **Efficient long context.** Compared with GLM-5.3, Z.ai says it uses 3.0x less attention compute and a 4.4x smaller KV cache, from combining linear and sparse attention.
- **Vision in the coding loop.** Z.ai trained it to render its output, inspect what users would see and revise, for frontend, games, slides and GUI work. It reports 59.1 on OSWorld 2.0 (Claude Opus 4.8: 54.8) and 77.8 on Vision2Web.
- **Documents and office work.** It reads documents, spreadsheets, charts and dashboards directly. Z.ai reports 62.4 on OfficeQA Pro and 89.4 on CharXiv Reasoning with tools.

### When to use it

- Building UIs from screenshots, URLs or screen recordings, with visual checks of the rendered result.
- Office deliverables (PPTX, PDF, DOCX, XLSX) and financial research reports and valuation models.
- Computer-use and browser-use loops that observe, act and verify.
- A low-cost default for coding and agent work; Z.ai says GLM-5.3-FlashX serves the same model faster for latency-sensitive use.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="z-ai/glm-5.3-flash",
    messages=[{"role": "user", "content": "Write the HTML and CSS for a three-tier pricing card section with a highlighted middle plan."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `top_k`, `frequency_penalty`, `presence_penalty`, `seed` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 157 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "In two sentences, explain why combining linear attention with sparse attention lowers the memory cost of very long inputs." through Chat Completions, trimmed.

```json
{
  "id": "24d3d832-ab5d…",
  "object": "chat.completion",
  "model": "z-ai/glm-5.3-flash",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Full attention must store an n×n matrix of pairwise scores, so memory grows quadratically with sequence length, whereas linear attention compresses the entire…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 1132,
    "completion_tokens_details": {
      "reasoning_tokens": 1008
    },
    "prompt_tokens": 33,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 1165
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.15 |
| Output | $0.50 |
| Cached input (read) | $0.03 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GLM 5.3 FlashX](/models/z-ai/glm-5.3-flashx): same model served at up to 200 tokens per second for a higher per-token price
- [GLM 5.3](/models/z-ai/glm-5.3): text-only flagship on the larger GLM-5 base, stronger on the hardest coding and cyber tasks
- [GLM 5.4](/models/z-ai/glm-5.4): newer flagship that also accepts images, video and files

---
Machine-readable: [`catalog/models/z-ai/glm-5.3-flash.json`](../../../catalog/models/z-ai/glm-5.3-flash.json) · Store page: https://www.sandbase.ai/model/z-ai/glm-5.3-flash
