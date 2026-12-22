# Qwen: Qwen3.7 Max API: pricing, parameters and code examples

`alibaba/qwen3.7-max` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.475 input / $4.425 output per 1M tokens · **Modes:** sync

Qwen3.7 Max is the largest and most capable model in Alibaba's Qwen3.7 series as of its May 2026 release, a reasoning model built for agent-centric work and offered here with text input and output. Alibaba highlights its strengths in programming, office and productivity tasks, and long-running autonomous execution. Model Studio now lists the Qwen3.7 line as legacy and recommends Qwen3.8 Max for the strongest reasoning, so it fits workloads already validated on Qwen3.7 Max.

## Pricing

- Input **$1.475** / output **$4.425** per 1M tokens (USD)
- cache read multiplier: 0.2
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen3.7-max", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen3.7-max', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen3.7-max", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen3.7-max", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `reasoning`, `structured_output`, `function_calling`
## Details

Qwen3.7-Max is the largest model in Alibaba's Qwen3.7 series, released on Model Studio on May 21, 2026 with a text-only interface. Model Studio calls Qwen3.7 "a next-generation flagship model designed for the agent-centric era", strongest at "programming, office and productivity tasks, and long-term autonomous execution." Alibaba describes it as having "advanced agentic coding, complex reasoning and long-horizon task execution."

### Model specs

| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Released | May 21, 2026 (snapshot `qwen3.7-max-2026-05-20`) |
| Status | Listed by Model Studio under older models; Qwen3.8-Max and Qwen4-Max are newer |
| Input | Text |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Thinking | Thinking mode; chain of thought up to 262,144 tokens |
| Vendor model ID | `qwen3.7-max` (equivalent to `qwen3.7-max-2026-05-20`) |

### Key capabilities

These points come from the Model Studio model page and release notes, Alibaba Cloud's June 2026 press release and the Qwen3.8-2.4T-A95B card's comparison table.

- **Agent-centric design.** Model Studio says its core strength is "the breadth and depth of its agent-level capabilities", across programming, office tasks and long autonomous runs.
- **Coding and reasoning.** Qwen's Qwen3.8 card lists Qwen3.7-Max at 74.5 on Terminal Bench 2.1, 60.6 on SWE-bench Pro and 92.4 on GPQA Diamond.
- **Instruction following.** The same table reports 79.1 on IFBench, above Claude Opus 4.8 (62.2).
- **Independent ranking.** Alibaba says that "according to Artificial Analysis, it outperforms leading Chinese models and matches top global systems."
- **Tools.** Model Studio lists function calling, web search, prefix completion and caching; structured output is listed as unsupported for this ID.

### When to use it

- Text-only coding and agent workloads already validated on Qwen3.7-Max.
- Long-running office and productivity automations on text input.
- Reasoning tasks where a fixed May 2026 model is preferred.
- For new work, Qwen3.8-Max and Qwen4-Max are stronger, and both accept images and video.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="alibaba/qwen3.7-max",
    messages=[{"role": "user", "content": "Draft a step-by-step plan for an agent that triages new GitHub issues by label and severity."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `presence_penalty` and `seed`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | No | Text-only model. |
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 146 reasoning tokens at `low` and 595 at `high`. |

### Example response

Real response to "A support queue gets 120 tickets a day; an agent resolves 65% automatically and the rest take 12 minutes each by hand. In 2 sentences, give the daily human hours needed." through Chat Completions, trimmed.

```json
{
  "id": "ddd190f9-73a9…",
  "object": "chat.completion",
  "model": "alibaba/qwen3.7-max",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Since 65% of the 120 daily tickets are resolved automatically, agents must manually process the remaining 42 tickets at 12 minutes each. This requires a total…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 1432,
    "completion_tokens_details": {
      "reasoning_tokens": 1367
    },
    "prompt_tokens": 54,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 1486
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $1.475 |
| Output | $4.425 |
| Cached input (read) | $0.295 |
| Cache write, 5-minute | $1.84375 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Qwen3.8 Max](/models/alibaba/qwen3.8-max): the next flagship, adding vision and higher coding scores
- [Qwen3.7 Plus](/models/alibaba/qwen3.7-plus): the cheaper Qwen3.7 tier with image and video input
- [Qwen4 Max](/models/alibaba/qwen4-max): the current Qwen flagship

---
Machine-readable: [`catalog/models/alibaba/qwen3.7-max.json`](../../../catalog/models/alibaba/qwen3.7-max.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen3.7-max
