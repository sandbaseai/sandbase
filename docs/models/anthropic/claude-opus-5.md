# Anthropic: Claude Opus 5 API: pricing, parameters and code examples

`anthropic/claude-opus-5` · LLM · Anthropic · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $5 input / $25 output per 1M tokens · **Modes:** sync

Claude Opus 5 is the most powerful model in the Claude 5 family from Anthropic. It excels at complex reasoning, analysis, and creative tasks with superior accuracy and nuance. It supports text, image, and file inputs with text output, reasoning support and a 1M-token context window.

## Pricing

- Input **$5** / output **$25** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "anthropic/claude-opus-5", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='anthropic/claude-opus-5', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "anthropic/claude-opus-5", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "anthropic/claude-opus-5", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Claude Opus 5 is the first Opus model of the Claude 5 generation, released on July 24, 2026 as the successor to Claude Opus 4.8 and now a legacy model replaced by Claude Opus 5.5. Anthropic describes it as "a thoughtful and proactive model that comes close to the frontier intelligence of Claude Fable 5 at half the price" and says it "is designed to be used every day."

### Model specs

| Spec | Value |
|---|---|
| Developer | Anthropic |
| Released | July 24, 2026 |
| Status | Legacy; Anthropic suggests migrating to Claude Opus 5.5 |
| Input | Text, images |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | May 2026 (reliable knowledge and training data) |
| Thinking | Adaptive thinking, on by default; can be disabled only at effort `high` or below; default effort `high`; levels `low` through `max` |
| Vendor model ID | `claude-opus-5` |
| Retirement | Not sooner than July 24, 2027 |

### Key capabilities

These points come from Anthropic's announcement and the Claude Opus 5 model docs.

- **Coding at lower cost than Fable 5.** Anthropic says Opus 5 more than doubles Opus 4.8 on Frontier-Bench v0.1 at a lower cost per task, and on CursorBench 3.2 at `max` effort comes within 0.5% of Fable 5's peak at half the cost.
- **Novel problems and business tasks.** Anthropic reports an ARC-AGI 3 score three times the next-best model, and an AutomationBench pass rate about 1.5 times the next-best model at the same cost.
- **Self-verification.** Anthropic says it is "much stronger at verifying its work and iterating carefully until it succeeds", for example building its own test harness when no live data feed was available.
- **Scientific research.** Better than Opus 4.8 on all of Anthropic's life sciences evaluations, including 10.2 points higher on inferring molecular structures from spectroscopy data.
- **Narrower cyber safeguards than Fable 5.** It may find vulnerabilities in source code, but binary vulnerability scanning, penetration testing and exploit generation are blocked; Anthropic expects classifiers to intervene about 85% less often than on Fable 5.

### When to use it

- Daily agentic coding and debugging where root-cause fixes matter.
- Knowledge work such as financial modeling, document analysis and end-to-end business automations.
- Life sciences analysis that does not need Mythos-level access.
- For new work, Anthropic recommends Claude Opus 5.5, its successor at a lower price.

### Call it

The model works on Chat Completions (`/v1/chat/completions`) and on Anthropic's Messages API (`/v1/messages`). Use Messages for thinking and schema-constrained JSON.

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="anthropic/claude-opus-5",
    messages=[{"role": "user", "content": "This test fails only on CI, never locally. List the three most likely causes and how to confirm each."}],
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
| Thinking | Messages API | Send `thinking: {"type": "adaptive"}` with `output_config: {"effort": "high"}` to `/v1/messages`. A short logic puzzle used 34 thinking tokens. The reply starts with a `thinking` block. `reasoning_effort` on Chat Completions returns a 400 error. |

### Example response

Real response to "A unit test passes locally but fails on CI about 20% of the time with a timeout. In three short bullet points, give the most likely causes in order of probability." through Chat Completions, trimmed.

```json
{
  "id": "3c76dcc5-0739…",
  "object": "chat.completion",
  "model": "anthropic/claude-opus-5",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "- **Fixed sleeps / tight timeouts** — the test waits a hardcoded amount (`Thread.sleep(500)`, 2s socket timeout) tuned to your laptop. CI boxes are slower,…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 679,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 54,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 733
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $5.00 |
| Output | $25.00 |
| Cached input (read) | $0.50 |
| Cache write, 5-minute | $6.25 |

Thinking tokens are part of the output count and are billed at the output price.

### Related models

- [Claude Opus 5.5](/models/anthropic/claude-opus-5.5): the successor Opus at $4 / $20, where thinking can no longer be disabled
- [Claude Opus 4.8](/models/anthropic/claude-opus-4.8): the previous Opus at the same $5 / $25 price, with a January 2026 cutoff
- [Claude Fable 5](/models/anthropic/claude-fable-5): the higher tier it approaches, at twice the price

---
Machine-readable: [`catalog/models/anthropic/claude-opus-5.json`](../../../catalog/models/anthropic/claude-opus-5.json) · Store page: https://www.sandbase.ai/model/anthropic/claude-opus-5
