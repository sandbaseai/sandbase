# MiniMax: MiniMax M3.1 Flash API: pricing, parameters and code examples

`minimax/minimax-m3.1-flash` · LLM · Minimax · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.15 input / $0.6 output per 1M tokens · **Modes:** sync

MiniMax-M3.1-Flash is the fast, cost-efficient tier of MiniMax's M3.1 generation, which MiniMax describes as an ultra-efficient open-weight model for everyday work. It is a multimodal coding model that accepts text, image and video input and supports a context window of up to 1M tokens. Thinking is always on, and its depth can be tuned with reasoning effort levels from low to max, making it suited to agentic coding, tool use and routine software development at lower latency and cost than MiniMax-M3.

## Pricing

- Input **$0.15** / output **$0.6** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "minimax/minimax-m3.1-flash", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='minimax/minimax-m3.1-flash', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "minimax/minimax-m3.1-flash", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "minimax/minimax-m3.1-flash", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

MiniMax M3.1 Flash is the efficiency tier of MiniMax's M3.1 generation, released on October 19, 2026 as the follow-up to MiniMax M3. MiniMax's release notes call it "an ultra-efficient open-weight model for everyday work", and its announcement says it makes "online inference nearly three times faster and reducing usage costs by 70%" compared with its predecessor. MiniMax says a larger Pro model "will also arrive later."

### Model specs

| Spec | Value |
|---|---|
| Developer | MiniMax |
| Released | October 19, 2026 |
| Parameters / architecture | About 428B total, 23B active per token; builds on M3 with sparse attention in the first three layers, quantization-aware training and DSpark speculative decoding |
| Input | Text, images, video |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 512,000 tokens per request (`max_tokens`) |
| Thinking | Always on; `reasoning_effort` takes `low`, `medium`, `high`, `xhigh`, `max`, default `max`. `thinking: {"type": "disabled"}` returns a 400 error |
| License | Open weights, `minimax-community` license |
| Vendor model ID | `MiniMax-M3.1-Flash` |

### Key capabilities

These points come from MiniMax's M3.1 Flash announcement, its Hugging Face model card and the API docs.

- **Speed and cost.** MiniMax reports output speeds of "200+ TPS" with a median above 170 TPS, and says overall usage cost is 70% lower than M3.
- **Agentic coding.** 73.7% on DeepSWE v1.1 and 61.2 on NL2Repo-Bench, per MiniMax's model card.
- **Business workflows and tool chains.** 76.2 on BankerToolBench and 62.8 on Automation-Bench v1.0.6; MiniMax targets SaaS workflows in sales, marketing, operations, customer service, finance and HR.
- **Computer use.** 61.7 on OSWorld 2.0 and 29.6 on Agents' Last Exam; MiniMax says it "ranks first among Chinese models on both benchmarks."
- **Security work.** 82.2 on CyberGym, with MiniMax citing code auditing, vulnerability patching, penetration testing, malware analysis and reverse engineering.

### When to use it

- High-volume agent loops where token cost and latency dominate.
- Multi-step enterprise automation with chained tool calls, including finance and compliance workflows.
- Routine software development and code review at lower cost than the flagship.
- Defensive security tasks such as code auditing and patching.
- For the hardest long-horizon coding work, MiniMax positions MiniMax M4 as its most capable model.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="minimax/minimax-m3.1-flash",
    messages=[{"role": "user", "content": "Read this CRM export and draft follow-up emails for every lead with no contact in 30 days."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature` and `top_p`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 46 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "An expense-approval agent can call get_policy(category), get_receipt(id) and approve(id, amount). A $420 hotel receipt arrives and the hotel policy cap is $350 per night. List the tool calls you would make, in order, and the final action, in at most four lines." through Chat Completions, trimmed.

```json
{
  "id": "df094e9e-410d…",
  "object": "chat.completion",
  "model": "minimax/minimax-m3.1-flash",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "get_policy(\"hotel\")\nget_receipt(\"<hotel-receipt-id>\")\napprove(\"<hotel-receipt-id>\", 350)"
      }
    }
  ],
  "usage": {
    "completion_tokens": 430,
    "completion_tokens_details": {
      "reasoning_tokens": 402
    },
    "prompt_tokens": 263,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 693
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.15 |
| Output | $0.60 |
| Cached input (read) | $0.015 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [MiniMax M4](/models/minimax/minimax-m4): MiniMax's larger flagship, priced higher, for the hardest long-horizon coding
- [MiniMax M3](/models/minimax/minimax-m3): the predecessor, slower and pricier per MiniMax, but able to turn thinking off

---
Machine-readable: [`catalog/models/minimax/minimax-m3.1-flash.json`](../../../catalog/models/minimax/minimax-m3.1-flash.json) · Store page: https://www.sandbase.ai/model/minimax/minimax-m3.1-flash
