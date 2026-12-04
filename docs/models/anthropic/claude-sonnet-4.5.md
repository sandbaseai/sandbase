# Anthropic: Claude Sonnet 4.5 API: pricing, parameters and code examples

`anthropic/claude-sonnet-4.5` · LLM · Anthropic · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $3 input / $15 output per 1M tokens · **Modes:** sync

Claude Sonnet 4.5 is Anthropic’s most advanced Sonnet model to date, optimized for real-world agents and coding workflows. It delivers state-of-the-art performance on coding benchmarks such as SWE-bench Verified, with improvements across system design, code security, and specification adherence. The model is designed for extended autonomous operation, maintaining task continuity across sessions and providing fact-based progress tracking.

Sonnet 4.5 also introduces stronger agentic capabilities, including improved tool orchestration, speculative parallel execution, and more efficient context and memory management. With enhanced context tracking and awareness of token usage across tool calls, it is particularly well-suited for multi-context and long-running workflows. Use cases span software engineering, cybersecurity, financial analysis, research agents, and other domains requiring sustained reasoning and tool use.

## Pricing

- Input **$3** / output **$15** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "anthropic/claude-sonnet-4.5", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='anthropic/claude-sonnet-4.5', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "anthropic/claude-sonnet-4.5", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "anthropic/claude-sonnet-4.5", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Claude Sonnet 4.5 is a Sonnet model in Anthropic's Claude 4 family, released on September 29, 2025. At launch Anthropic called it "the best coding model in the world" and "the strongest model for building complex agents." Anthropic retired it on its own platforms on November 30, 2026 and names Claude Sonnet 5.5 as the replacement; Amazon Bedrock's `bedrock-runtime` endpoint still serves it as a deprecated model.

### Model specs

| Spec | Value |
|---|---|
| Developer | Anthropic |
| Released | September 29, 2025 |
| Status | Retired on Anthropic-operated platforms (November 30, 2026); replacement Claude Sonnet 5.5 |
| Context window | 200,000 tokens |
| Max output | 64,000 tokens per request (`max_tokens`) |
| Thinking | Extended thinking with `budget_tokens` |
| Vendor model ID | `claude-sonnet-4-5-20250929` (alias `claude-sonnet-4-5`) |
| Retirement | November 30, 2026 |

### Key capabilities

These points come from Anthropic's announcement and the deprecations page.

- **Coding.** Anthropic reported 77.2% on SWE-bench Verified, averaged over 10 trials with a 200K thinking budget.
- **Long focus.** Anthropic said it observed the model staying on complex, multi-step tasks for more than 30 hours.
- **Computer use.** 61.4% on OSWorld at launch, up from 42.2% for Sonnet 4 four months earlier.
- **Alignment.** Anthropic called it its most aligned frontier model at the time, with less sycophancy and deception, released under ASL-3 protections.

### When to use it

- Only for workloads that must reproduce earlier Sonnet 4.5 behavior, where the provider still serves it.
- Anthropic recommends Claude Sonnet 5.5 as the replacement.

### Call it

The model works on Chat Completions (`/v1/chat/completions`) and on Anthropic's Messages API (`/v1/messages`). Use Messages for thinking and schema-constrained JSON.

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="anthropic/claude-sonnet-4.5",
    messages=[{"role": "user", "content": "Write a bash one-liner that finds the 5 largest files under the current directory."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `top_k` and `stop`.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Messages API | `output_config.format` with a JSON schema on `/v1/messages` returned valid JSON. `response_format` on Chat Completions is ignored and the model answers in prose. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Thinking | Messages API | Send `thinking: {"type": "adaptive"}` with `output_config: {"effort": "high"}` to `/v1/messages`. A short logic puzzle used 165 thinking tokens. The reply starts with a `thinking` block. `reasoning_effort` on Chat Completions is accepted. |

### Example response

Real response to "Give a single shell command that prints the 3 largest files under ./logs with their sizes in human-readable form. Reply with the command only." through Chat Completions, trimmed.

```json
{
  "id": "ead8b189-d9ad…",
  "object": "chat.completion",
  "model": "anthropic/claude-sonnet-4.5",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "```\nfind ./logs -type f -exec du -h {} + | sort -rh | head -3\n```"
      }
    }
  ],
  "usage": {
    "completion_tokens": 29,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 38,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 67
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $3.00 |
| Output | $15.00 |
| Cached input (read) | $0.30 |
| Cache write, 5-minute | $3.75 |

Thinking tokens are part of the output count and are billed at the output price.

### Related models

- [Claude Sonnet 5.5](/models/anthropic/claude-sonnet-5.5): Anthropic's named replacement
- [Claude Sonnet 4.6](/models/anthropic/claude-sonnet-4.6): the next Sonnet, with a 1M window and adaptive thinking

---
Machine-readable: [`catalog/models/anthropic/claude-sonnet-4.5.json`](../../../catalog/models/anthropic/claude-sonnet-4.5.json) · Store page: https://www.sandbase.ai/model/anthropic/claude-sonnet-4.5
