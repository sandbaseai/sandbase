# Qwen: Qwen3.8 Max (0902) API: pricing, parameters and code examples

`alibaba/qwen3.8-max-0902` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $6 output per 1M tokens · **Modes:** sync

Qwen3.8 Max (0902) is the pinned snapshot of Alibaba's Qwen3.8 Max dated September 2, 2026, intended for workloads that need a fixed version. Alibaba describes it as an upgraded snapshot with stronger engineering-scale coding and long-horizon autonomous development, steadier multi-tool orchestration and end-to-end task delivery, and refined chart reasoning, document parsing and multimodal perception. It keeps the flagship's vision input, thinking mode and full tool support.

## Pricing

- Input **$2** / output **$6** per 1M tokens (USD)
- cache read multiplier: 0.125
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen3.8-max-0902", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen3.8-max-0902', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen3.8-max-0902", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen3.8-max-0902", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Qwen3.8-Max-0902 is a dated snapshot of Alibaba's Qwen3.8-Max, released on September 2, 2026 under the model ID `qwen3.8-max-0902` (alias `qwen3.8-max-2026-09-02`). Model Studio calls it "an upgraded snapshot of qwen3.8-max": the weights are fixed at the September 2 version, so its behavior does not change when the `qwen3.8-max` alias is updated. Alibaba says coding "breaks new ground" on engineering-scale projects, with steadier multi-tool orchestration and sharper chart reasoning, document parsing and multimodal perception.

### Model specs

| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Released | September 2, 2026 |
| Status | Snapshot of Qwen3.8-Max, pinned to the 2026-09-02 version |
| Parameters / architecture | Same 2.4T-parameter sparse MoE family as Qwen3.8-Max (Model Studio describes it as a snapshot, not a new architecture) |
| Input | Text, images, video |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |
| Thinking | Thinking mode retained; chain of thought up to 262,144 tokens |
| Vendor model ID | `qwen3.8-max-0902` (alias `qwen3.8-max-2026-09-02`) |

### Key capabilities

These points come from the Model Studio Qwen3.8-Max page (snapshot section) and the Model Studio release notes.

- **Pinned version.** A snapshot ID points to one fixed model version. Calls to `qwen3.8-max-0902` keep returning the September 2, 2026 model, while the plain `qwen3.8-max` ID is the alias Alibaba can update over time.
- **Engineering-scale coding.** Alibaba says it handles "more complex engineering-scale projects and long-horizon autonomous development" than the August release of Qwen3.8-Max.
- **Steadier agents.** Model Studio reports "greater composure in multi-tool orchestration and end-to-end task delivery" compared with the original release.
- **Refined vision.** Native vision is improved "across chart reasoning, document parsing, and multimodal perception", according to Alibaba.
- **Same limits and tools.** It "retains the 1M context window, thinking mode, and full tool ecosystem": function calling, structured output, web search, prefix completion and caching are all listed.

### When to use it

- Production agents that need the September 2026 Qwen3.8-Max behavior to stay fixed across releases.
- Long coding projects that orchestrate many tools, where Alibaba reports the snapshot is steadier than the original.
- Chart-heavy reports and document parsing with visual input.
- Evaluation and regression testing against a version that will not change underneath you.
- For new top-tier work, Alibaba's current flagship is Qwen4-Max.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="alibaba/qwen3.8-max-0902",
    messages=[{"role": "user", "content": "Here is a bar chart of quarterly revenue by region. Which region grew fastest from Q1 to Q4, and by how much?"}],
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
| Reasoning | By default | A short logic puzzle used 91 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "A CI pipeline has four sequential stages taking 6, 14, 9 and 3 minutes. Stages 2 and 3 can run in parallel if split onto two runners. In 2 sentences, give the new total time and the time saved." through Chat Completions, trimmed.

```json
{
  "id": "7d209d4d-4536…",
  "object": "chat.completion",
  "model": "alibaba/qwen3.8-max-0902",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "The new total time is 23 minutes. This saves 9 minutes compared with the original 32-minute sequential run."
      }
    }
  ],
  "usage": {
    "completion_tokens": 200,
    "completion_tokens_details": {
      "reasoning_tokens": 171
    },
    "prompt_tokens": 115,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 315
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $2.00 |
| Output | $6.00 |
| Cached input (read) | $0.25 |
| Cache write, 5-minute | $2.50 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Qwen3.8 Max](/models/alibaba/qwen3.8-max): the floating alias for the same model family, which Alibaba can update
- [Qwen4 Max](/models/alibaba/qwen4-max): the newer flagship generation with fewer active parameters
- [Qwen3.8 Max Prime](/models/alibaba/qwen3.8-max-prime): a separate higher-speed listing of Qwen3.8 Max on SandBase

---
Machine-readable: [`catalog/models/alibaba/qwen3.8-max-0902.json`](../../../catalog/models/alibaba/qwen3.8-max-0902.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen3.8-max-0902
