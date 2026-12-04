# ByteDance: Seed-2.1-Pro API: pricing, parameters and code examples

`bytedance/seed-2.1-pro` · LLM · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.890208 input / $4.451039 output per 1M tokens · **Modes:** sync

Seed 2.1 Pro is the larger of the two models in ByteDance Seed's Seed2.1 family, offered as Doubao-Seed-2.1-Pro through Doubao and Volcano Engine. ByteDance built Seed2.1 for real-world productivity: multi-step general agent work such as planning, document processing and tool use, end-to-end coding from requirement analysis to validation, and computer-use tasks. It also brings strong image, document and long-video understanding, and Seed 2.1 Turbo is the smaller sibling.

## Pricing

- Input **$0.890208** / output **$4.451039** per 1M tokens (USD)
- cache read multiplier: 0.2

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/seed-2.1-pro", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='bytedance/seed-2.1-pro', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "bytedance/seed-2.1-pro", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "bytedance/seed-2.1-pro", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Seed2.1 Pro is the larger model in ByteDance Seed's Seed2.1 family, released on June 23, 2026 and served as Doubao-Seed-2.1-Pro on Doubao and Volcano Engine. ByteDance describes Seed2.1 as "a new generation of agent-capable models built for real-world productivity" and says the Pro variant "targets stronger reasoning, agentic execution, and complex productivity workflows," while Seed2.1 Turbo handles high-throughput use. The current API snapshot, `doubao-seed-2-1-pro-260915`, raises the context window from 256K to 1,024K tokens.

### Model specs

| Spec | Value |
|---|---|
| Developer | ByteDance Seed |
| Released | June 23, 2026 (snapshot `260915` with 1,024K context in September 2026) |
| Input | Text, images, video |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 262,144 tokens per request (`max_tokens`) |
| Thinking | Deep thinking on by default; `reasoning_effort` default `high`, `minimal` turns thinking off, `xhigh` and `max` map to `high` |
| Vendor model ID | `doubao-seed-2-1-pro-260915` (earlier `doubao-seed-2-1-pro-260628`) |

### Key capabilities

These points come from ByteDance Seed's Seed2.1 page, the Seed2.1 model card and launch post, and Volcano Engine's Ark model docs.

- **Economically valuable deliverables.** The model card reports 87.9 on GDPVal, the best listed score, against 84.9 for GPT-5.5 and 82.7 for Claude Opus 4.7.
- **Tool use.** 83.8 on MCP-Atlas, the highest listed score, ahead of GPT-5.5, Claude Opus 4.7 and Gemini 3.1 Pro.
- **Computer use.** 78.8 on OSWorld in the generalist setting (GPT-5.5: 78.7) and 73.1 on MobileWorld (GPT-5.5: 54.7).
- **Coding.** 71.0 on Terminal Bench 2.1 (GPT-5.5: 73.8). In a blind developer comparison inside TRAE it was preferred in 81 of 167 tasks against Claude Opus 4.7.
- **Vision and video.** 89.2 on VideoMME and 73.7 on BabyVision (GPT-5.5: 55.9); ByteDance says "Seed2.1 achieves SOTA results across multiple video understanding benchmarks."

### When to use it

- Multi-step office and agent work: project planning, file processing and tool use.
- End-to-end coding from requirement analysis through implementation, debugging and validation.
- Phone and desktop computer-use agents.
- Long-video and image understanding, such as turning a film into a narrated short or building a page from a design mockup.
- ByteDance positions Seed2.1 Turbo for cheaper, high-throughput scenarios; it is not on SandBase.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="bytedance/seed-2.1-pro",
    messages=[{"role": "user", "content": "Turn this product requirement into a task plan, then implement the first API endpoint in Python."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `frequency_penalty` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 35 reasoning tokens at `low` and 261 at `high`. |

### Example response

Real response to "You must book three client meetings next week, each 90 minutes, only on Tuesday to Thursday between 9:00 and 17:00, with no two on the same day. Propose one valid schedule in three lines." through Chat Completions, trimmed.

```json
{
  "id": "874386bb-d389…",
  "object": "chat.completion",
  "model": "bytedance/seed-2.1-pro",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "- Tuesday, 9:00–10:30\n- Wednesday, 11:00–12:30\n- Thursday, 14:00–15:30"
      }
    }
  ],
  "usage": {
    "completion_tokens": 380,
    "completion_tokens_details": {
      "reasoning_tokens": 334
    },
    "prompt_tokens": 97,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 477
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.890208 |
| Output | $4.451039 |
| Cached input (read) | $0.1780416 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-5.5](/models/openai/gpt-5.5): the frontier model ByteDance compares against most, ahead of Seed2.1 Pro on Terminal Bench 2.1 but behind on GDPVal and MCP-Atlas
- [Claude Opus 4.7](/models/anthropic/claude-opus-4.7): the coding reference ByteDance uses in its blind TRAE comparison, still ahead on long-horizon code benchmarks
- [DeepSeek V4 Pro](/models/deepseek/deepseek-v4-pro): another Chinese flagship with a 1M-token context served on Volcano Engine Ark

---
Machine-readable: [`catalog/models/bytedance/seed-2.1-pro.json`](../../../catalog/models/bytedance/seed-2.1-pro.json) · Store page: https://www.sandbase.ai/model/bytedance/seed-2.1-pro
