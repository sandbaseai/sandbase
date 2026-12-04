# Anthropic: Claude Fable 5.2 API: pricing, parameters and code examples

`anthropic/claude-fable-5.2` · LLM · Anthropic · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $8 input / $40 output per 1M tokens · **Modes:** sync

Claude Fable 5.2 is Anthropic's most capable model for the most demanding technical work, with gains over Fable 5.1 in coding, reasoning, and vision. In prerelease testing it completed otherwise-infeasible...

## Pricing

- Input **$8** / output **$40** per 1M tokens (USD)
- cache read multiplier: 0.025
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "anthropic/claude-fable-5.2", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='anthropic/claude-fable-5.2', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "anthropic/claude-fable-5.2", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "anthropic/claude-fable-5.2", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Claude Fable 5.2 is Anthropic's top model in the Fable line, released on November 9, 2026 as the successor to Claude Fable 5.1. Anthropic describes Fable as "designed to tackle the most daunting technical challenges" and says Fable 5.2 shows improvements "in areas like coding, reasoning, and vision." It is the same underlying model as Claude Mythos 5.2, but ships with cybersecurity and biology safeguards so it can be offered to all customers.

### Model specs

| Spec | Value |
|---|---|
| Developer | Anthropic |
| Released | November 9, 2026 |
| Input | Text, images |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | June 2026 (reliable knowledge and training data) |
| Thinking | Adaptive thinking, always on; default effort `high`; levels `low`, `medium`, `high`, `xhigh`, `max` |
| Vendor model ID | `claude-fable-5-2` |
| Retirement | Not sooner than November 9, 2027 |

### Key capabilities

These points come from Anthropic's announcement and the Claude Fable 5.2 model docs.

- **A step above Opus 5.5 on most evaluations.** Anthropic reports 69.9% on FrontierSWE v2 (Opus 5.5: 62.3%, Fable 5.1: 56.3%) and 74.2% on Humanity's Last Exam with tools (Opus 5.5: 67.7%).
- **Cheaper per task at lower effort.** On FrontierCode 2.0, Anthropic says Fable 5.2 at `high` effort scores 45.3%, about level with Opus 5.5's best (45.5%), for roughly half the cost per task; at `xhigh` it reaches 49.1%.
- **Faster and lower priced than Fable 5.1.** Anthropic says it generates output up to 30% faster than Fable 5.1 and costs $8 / $40 per million input / output tokens, down from $10 / $50.
- **Vision and computer use.** 73.4% on Chartography without tools (Fable 5.1: 44.8%) and 89.3% on the OSWorld 2.1 offline set (Opus 5.5: 87.2%).
- **Safeguarded routing.** Classifiers block high-risk cyber work and most research-biology tasks; Anthropic says blocked queries get a response from Opus 4.8 (cyber) or Opus 5 (biology), with fewer unnecessary blocks than Fable 5.1.

### When to use it

- Agent sessions that run for hours, multistep deep research, and analysis carried through to a finished document, spreadsheet, or deck.
- Large software migrations and hard engineering problems where Opus 5.5 at higher effort still falls short.
- As an advisor that smaller Claude models consult, or as an orchestrator that hands simpler subtasks to smaller models.
- For most everyday coding and knowledge tasks, Anthropic recommends starting with Claude Opus 5.5 and moving up to Fable only when needed.

### Call it

The model works on Chat Completions (`/v1/chat/completions`) and on Anthropic's Messages API (`/v1/messages`). Use Messages for thinking and schema-constrained JSON.

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="anthropic/claude-fable-5.2",
    messages=[{"role": "user", "content": "Plan a step-by-step migration of a Python payment service to Rust, listing the main risks at each step."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature` and `stop`.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Messages API | `output_config.format` with a JSON schema on `/v1/messages` returned valid JSON. `response_format` on Chat Completions is ignored and the model answers in prose. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Thinking | Messages API | Send `thinking: {"type": "adaptive"}` with `output_config: {"effort": "high"}` to `/v1/messages`. A short logic puzzle used 22 thinking tokens. The reply starts with a `thinking` block. `reasoning_effort` on Chat Completions returns a 400 error. |

### Example response

Real response to "A team wants to port a 40,000-line Python service to Rust with zero downtime. In at most four lines, give the order of the first three steps you would take and why." through Chat Completions, trimmed.

```json
{
  "id": "3e55ddc8-79e0…",
  "object": "chat.completion",
  "model": "anthropic/claude-fable-5.2",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "1. Build a behavioral oracle first — characterization/golden tests plus recorded production traffic and metrics baselines — because \"zero downtime\" is really…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 540,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 57,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 597
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $8.00 |
| Output | $40.00 |
| Cached input (read) | $0.20 |
| Cache write, 5-minute | $10.00 |

Thinking tokens are part of the output count and are billed at the output price.

### Related models

- [Claude Fable 5.1](/models/anthropic/claude-fable-5.1): the previous Fable release, at $10 / $50 per million tokens instead of $8 / $40
- [Claude Opus 5.5](/models/anthropic/claude-opus-5.5): Anthropic's recommended default, about half the price, for most coding and knowledge work
- [Claude Sonnet 5.5](/models/anthropic/claude-sonnet-5.5): a faster, cheaper option for well-scoped everyday tasks

---
Machine-readable: [`catalog/models/anthropic/claude-fable-5.2.json`](../../../catalog/models/anthropic/claude-fable-5.2.json) · Store page: https://www.sandbase.ai/model/anthropic/claude-fable-5.2
