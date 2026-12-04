# Z.ai: GLM 5.2 API: pricing, parameters and code examples

`z-ai/glm-5.2` · LLM · Z-Ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.4 input / $4.4 output per 1M tokens · **Modes:** sync

GLM-5.2 is Z.ai's open-weight flagship text model released in June 2026 for long-horizon tasks, and the first GLM model to deliver that capability on a usable 1M-token context. Z.ai positions it for project-scale software engineering, deep debugging and full development workflows from requirements to deployable products, with steadier long-task execution and closer adherence to engineering standards. GLM-5.3 builds on the same base model with further post-training for coding.

## Pricing

- Input **$1.4** / output **$4.4** per 1M tokens (USD)
- cache read multiplier: 0.1857

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "z-ai/glm-5.2", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='z-ai/glm-5.2', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "z-ai/glm-5.2", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "z-ai/glm-5.2", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `reasoning`, `structured_output`, `function_calling`
## Details

GLM-5.2 is Z.ai's open-weight flagship for long-horizon tasks, released on June 16, 2026 under the MIT license. Z.ai says it marks "a substantial leap in long-horizon task capability" over GLM-5.1 and, for the first time in the series, delivers it on "a solid 1M-token context" (up from 200K). It added selectable thinking effort levels, and GLM-5.3 later built on the same base model.

### Model specs

| Spec | Value |
|---|---|
| Developer | Z.ai |
| Released | June 16, 2026 |
| Parameters / architecture | Mixture of experts with DeepSeek Sparse Attention; IndexShare reuses one indexer across every four sparse attention layers |
| Input | Text |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 32,768 tokens per request (`max_tokens`) |
| Thinking | Hybrid: `thinking.type` `enabled` (default) or `disabled`, with multiple `reasoning_effort` levels up to `max` |
| Languages | English, Chinese (model card tags) |
| License | MIT (open weights) |
| Vendor model ID | `glm-5.2` |

### Key capabilities

These points come from Z.ai's GLM-5.2 announcement, API docs and Hugging Face model card.

- **Usable 1M context.** Z.ai expanded 1M-context training for coding-agent scenarios. IndexShare cuts per-token FLOPs by 2.9x at 1M context, and an improved MTP layer raises speculative decoding acceptance length by up to 20%.
- **Coding gains over GLM-5.1.** Z.ai reports 81.0 on Terminal-Bench 2.1 (GLM-5.1: 63.5; Claude Opus 4.8: 85.0) and 62.1 on SWE-bench Pro (GLM-5.1: 58.4).
- **Long-horizon benchmarks.** Z.ai says it trails Claude Opus 4.8 by about 1% on FrontierSWE (74.4 vs. 75.1) and ranks as the top open-source model on FrontierSWE, PostTrainBench and SWE-Marathon.
- **Effort control.** Effort levels let users trade capability against speed and cost; Z.ai places it between Claude Opus 4.7 and Opus 4.8 at similar token budgets.

### When to use it

- Taking over a whole codebase, starting with an architecture audit, and long refactors.
- Workflows that must follow engineering rules from files such as `CLAUDE.md` or `Agent.md`.
- Project-scale builds such as reproducing research papers in PyTorch or porting a web app to a WeChat Mini Program.
- Tasks where you want to turn thinking off, which GLM-5.3 no longer allows. For stronger coding on the same base, Z.ai offers GLM-5.3.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="z-ai/glm-5.2",
    messages=[{"role": "user", "content": "Audit this repository layout and propose a module boundary plan before refactoring: src/app.py, src/utils.py, src/db.py, src/api/routes.py."}],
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
| Image input | No | Text-only model. |
| Reasoning | By default | A short logic puzzle used 272 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "List three things to check first when a Python service's memory usage keeps growing during a long run. One line each." through Chat Completions, trimmed.

```json
{
  "id": "6c141658-f1b5…",
  "object": "chat.completion",
  "model": "z-ai/glm-5.2",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "1. Unbounded data structures like lists, dictionaries, or custom caches that continuously accumulate data without an eviction policy.\n2. Lingering object…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 750,
    "completion_tokens_details": {
      "reasoning_tokens": 678
    },
    "prompt_tokens": 36,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 786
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

- [GLM 5.3](/models/z-ai/glm-5.3): same base model with expanded post-training; thinking always on
- [GLM 5.3 Flash](/models/z-ai/glm-5.3-flash): newer and cheaper multimodal model that Z.ai says beats GLM-5.2
- [GLM 5.4](/models/z-ai/glm-5.4): current flagship with a Loop Transformer and multimodal input

---
Machine-readable: [`catalog/models/z-ai/glm-5.2.json`](../../../catalog/models/z-ai/glm-5.2.json) · Store page: https://www.sandbase.ai/model/z-ai/glm-5.2
