# Qwen: Qwen3.8 27B API: pricing, parameters and code examples

`alibaba/qwen3.8-27b` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.425 input / $2.55 output per 1M tokens · **Modes:** sync

Qwen3.8 27B is the compact dense member of Alibaba's Qwen3.8 family, an open-weight native vision-language model that understands images and video, with thinking mode on by default. Compared with Qwen3.6 27B, Alibaba focuses the upgrade on coding and office tasks across text and visual inputs, aiming for more reliable end-to-end completion of complex multi-step work. It suits teams that want Qwen3.8-generation agent skills in a smaller, deployment-friendly model.

## Pricing

- Input **$0.425** / output **$2.55** per 1M tokens (USD)
- cache read multiplier: 0.2
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen3.8-27b", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen3.8-27b', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen3.8-27b", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen3.8-27b", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Qwen3.8-27B is the compact dense model of Alibaba's Qwen3.8 open-weight family, released in August 2026 under Apache 2.0. Qwen describes it as "a native vision-language model that understands images and videos, with flexible thinking control", designed to carry complex, multi-step tasks to completion. Compared with Qwen3.6-27B, Alibaba focuses the upgrade on coding and office tasks across text and visual inputs.

### Model specs

| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Released | August 2026 (Model Studio: August 17, 2026) |
| Parameters / architecture | 27B dense; 64 layers mixing Gated DeltaNet linear attention and Gated Attention, with a vision encoder |
| Input | Text, images, video |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |
| Thinking | On by default, can be disabled per request; `reasoning_effort` `xhigh` (default), `medium`, `low`; `preserve_thinking` on by default |
| License | Apache 2.0 (open weights) |
| Vendor model ID | `qwen3.8-27b` |

### Key capabilities

These points come from the Qwen3.8-27B Hugging Face model card and its Model Studio page.

- **Big jump over Qwen3.6-27B in coding.** The card reports 73.0 on Terminal Bench 2.1 (Qwen3.6-27B: 63.4) and 61.7 on SWE-bench Pro (Qwen3.6-27B: 53.5; Qwen3.7-Plus: 57.6).
- **Computer and mobile use.** It scores 84.3 on OSWorld-Verified (Qwen3.7-Plus: 73.3) and 81.9 on AndroidWorld, per the card.
- **Office work.** Qwen reports 70.7 on its in-house CoWorkBench for long-horizon office tasks (Qwen3.6-27B: 61.0).
- **Visual reasoning.** 90.0 on MathVision without code interpreter and 91.1 on OmniDocBench 1.5 for documents.
- **Deployment-friendly.** Qwen calls it "a compact, deployment-friendly dense model" with 262,144 tokens of native context, extensible to 1M.

### When to use it

- Agentic coding and terminal work where a 27B model is easier to host than a MoE flagship.
- Computer-use and mobile-use agents that read screens.
- Office documents, charts and video that need visual understanding in a small model.
- For Max-class quality on text tasks, the open-weight Qwen3.8-2.4T-A95B is the larger option.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="alibaba/qwen3.8-27b",
    messages=[{"role": "user", "content": "From this screenshot of a settings page, list the steps to turn on two-factor authentication."}],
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
| Structured output | No | `response_format` with a JSON schema was accepted but ignored; the model answered in prose. Describe the JSON in the prompt instead. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 101 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "A spreadsheet column holds dates as text like '03/04/2026'. In 2-3 sentences, explain why sorting it gives the wrong order and give one formula-free fix." through Chat Completions, trimmed.

```json
{
  "id": "c331fca7-032d…",
  "object": "chat.completion",
  "model": "alibaba/qwen3.8-27b",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Sorting treats the values as text, so it compares characters left to right instead of recognizing day, month, and year. Use a non-formula conversion such as…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 262,
    "completion_tokens_details": {
      "reasoning_tokens": 201
    },
    "prompt_tokens": 103,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 365
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.425 |
| Output | $2.55 |
| Cached input (read) | $0.085 |
| Cache write, 5-minute | $0.53125 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Qwen3.6 27B](/models/alibaba/qwen3.6-27b): the previous 27B dense model, weaker in coding and office tasks
- [Qwen3.8 2.4T A95B](/models/alibaba/qwen3.8-2.4t-a95b): the open-weight Max-class Qwen3.8 model, text only
- [Qwen3.8 Max](/models/alibaba/qwen3.8-max): the hosted flagship of the same generation

---
Machine-readable: [`catalog/models/alibaba/qwen3.8-27b.json`](../../../catalog/models/alibaba/qwen3.8-27b.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen3.8-27b
