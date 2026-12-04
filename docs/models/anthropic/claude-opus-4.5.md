# Anthropic: Claude Opus 4.5 API: pricing, parameters and code examples

`anthropic/claude-opus-4.5` · LLM · Anthropic · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $5 input / $25 output per 1M tokens · **Modes:** sync

Claude Opus 4.5 is Anthropic’s frontier reasoning model optimized for complex software engineering, agentic workflows, and long-horizon computer use. It offers strong multimodal capabilities, competitive performance across real-world coding and reasoning benchmarks, and improved robustness to prompt injection. The model is designed to operate efficiently across varied effort levels, enabling developers to trade off speed, depth, and token usage depending on task requirements. It comes with a new parameter to control token efficiency, which can be accessed using the verbosity parameter with low, medium, or high.

Opus 4.5 supports advanced tool use, extended context management, and coordinated multi-agent setups, making it well-suited for autonomous research, debugging, multi-step planning, and spreadsheet/browser manipulation. It delivers substantial gains in structured reasoning, execution reliability, and alignment compared to prior Opus generations, while reducing token overhead and improving performance on long-running tasks.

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
  -d '{"model": "anthropic/claude-opus-4.5", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='anthropic/claude-opus-4.5', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "anthropic/claude-opus-4.5", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "anthropic/claude-opus-4.5", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Claude Opus 4.5 is an Opus model in Anthropic's Claude 4 family, released on November 24, 2025. At launch Anthropic called it "the best model in the world for coding, agents, and computer use" and said it is "meaningfully better at everyday tasks like deep research and working with slides and spreadsheets." Anthropic deprecated it on November 23, 2026; it retires on January 22, 2027, with Claude Opus 5.5 as the recommended replacement.

### Model specs

| Spec | Value |
|---|---|
| Developer | Anthropic |
| Released | November 24, 2025 |
| Status | Deprecated; replacement Claude Opus 5.5 |
| Input | Text, images |
| Output | Text |
| Context window | 200,000 tokens |
| Max output | 64,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | May 2025 (reliable); training data through August 2025 |
| Thinking | Extended thinking with `budget_tokens`; `effort` levels `low`, `medium`, `high` (default `high`) |
| Vendor model ID | `claude-opus-4-5-20251101` (alias `claude-opus-4-5`) |
| Retirement | January 22, 2027 |

### Key capabilities

These points come from Anthropic's announcement, the Claude Opus 4.5 model docs and the deprecations page.

- **Token efficiency.** At `medium` effort Anthropic says it matches Sonnet 4.5's best SWE-bench Verified score with 76% fewer output tokens; at its highest effort it beats Sonnet 4.5 by 4.3 points with 48% fewer tokens.
- **Effort parameter.** Opus 4.5 introduced `effort` on the Claude API so developers can trade speed and spend against capability.
- **Prompt injection resistance.** Anthropic says it is "harder to trick with prompt injection than any other frontier model in the industry" on a Gray Swan benchmark.
- **Coding breadth.** Anthropic reports it leads in 7 of 8 languages on SWE-bench Multilingual and gains 10.6% over Sonnet 4.5 on Aider Polyglot.

### When to use it

- Existing integrations pinned to Opus 4.5 until the January 22, 2027 retirement.
- Agentic coding and computer-use tasks that fit in a 200K context.
- Anthropic recommends migrating to Claude Opus 5.5 before retirement.

### Call it

The model works on Chat Completions (`/v1/chat/completions`) and on Anthropic's Messages API (`/v1/messages`). Use Messages for thinking and schema-constrained JSON.

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="anthropic/claude-opus-4.5",
    messages=[{"role": "user", "content": "Refactor this function to remove the duplicated validation logic and keep the behavior the same."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_k` and `stop`.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Messages API | `output_config.format` with a JSON schema on `/v1/messages` returned valid JSON. `response_format` on Chat Completions is ignored and the model answers in prose. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Thinking | Messages API | Send `thinking: {"type": "adaptive"}` with `output_config: {"effort": "high"}` to `/v1/messages`. A short logic puzzle used 210 thinking tokens. The reply starts with a `thinking` block. `reasoning_effort` on Chat Completions is accepted. |

### Example response

Real response to "Two functions both check that an email contains '@' and a dot after it before saving. In at most five lines of Python, show one shared helper and how both functions call it." through Chat Completions, trimmed.

```json
{
  "id": "bb8b4a5a-ef83…",
  "object": "chat.completion",
  "model": "anthropic/claude-opus-4.5",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "```python\ndef valid_email(email):\n    at = email.find('@')\n    return at > 0 and '.' in email[at:]\n\ndef save_user(email, name):\n    if valid_email(email):…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 100,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 44,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 144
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

- [Claude Opus 5.5](/models/anthropic/claude-opus-5.5): Anthropic's named replacement, with a 1M window at $4 / $20
- [Claude Opus 4.6](/models/anthropic/claude-opus-4.6): the next Opus, which added adaptive thinking and a 1M window
- [Claude Sonnet 4.5](/models/anthropic/claude-sonnet-4.5): the Sonnet it was compared against at launch

---
Machine-readable: [`catalog/models/anthropic/claude-opus-4.5.json`](../../../catalog/models/anthropic/claude-opus-4.5.json) · Store page: https://www.sandbase.ai/model/anthropic/claude-opus-4.5
