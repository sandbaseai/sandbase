# OpenAI: GPT-6.1 Terra Pro API: pricing, parameters and code examples

`openai/gpt-6.1-terra-pro` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1 input / $5 output per 1M tokens · **Modes:** sync

GPT-6.1 Terra Pro is the same GPT-6.1 Terra model, the balanced middle tier of OpenAI's GPT-6.1 family, served in OpenAI's pro reasoning mode instead of standard mode. Pro mode applies more model work to each request and returns a single final answer, which OpenAI says can improve reliability on difficult problems while increasing latency and token usage. It fits harder coding, review or analysis tasks where Terra's tier is preferred but extra quality on a single answer matters.

## Pricing

- Input **$1** / output **$5** per 1M tokens (USD)
- cache read multiplier: 0.05
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-6.1-terra-pro", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-6.1-terra-pro', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-6.1-terra-pro", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-6.1-terra-pro", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-6.1 Terra Pro is GPT-6.1 Terra run in OpenAI's pro reasoning mode via `reasoning.mode: "pro"` in the Responses API. GPT-6.1 Terra, released on October 26, 2026, is "a fast, efficient model for visual reasoning, precise computer use, and clear, natural writing," priced 50% below GPT-6.1 Sol. OpenAI calls it "a significant step up from GPT-5.6 Terra."

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | October 26, 2026 (GPT-6.1 Terra) |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | June 1, 2026 |
| Thinking | Pro reasoning mode (`reasoning.mode: "pro"`, Responses API); `reasoning.effort` `none`, `low`, `medium` (default), `high`, `xhigh`, `max` |
| Vendor model ID | `gpt-6.1-terra` with `reasoning.mode: "pro"` |

### Key capabilities

These points come from OpenAI's model docs, reasoning-mode guide and the GPT-6.1 Terra announcement.

- **Pro mode at the lowest GPT-6.1 price.** Pro-mode tokens are billed at Terra's standard rates, which OpenAI set 50% below GPT-6.1 Sol and GPT-5.6 Terra.
- **Visual reasoning.** On MMMU-Pro, OpenAI says it beats GPT-5.6 Terra at every reasoning setting and nearly matches GPT-6 Astra and GPT-6.1 Sol.
- **Computer use.** At medium effort it scores 15 points above GPT-5.6 Terra on Agents' Last Exam at about one-third of the cost, and OpenAI says it performs on par with GPT-6 Astra there.
- **Fewer factual errors.** On OpenAI's error-inducing prompts, its error rate at max effort fell to 4.3%, close to GPT-6 Astra and GPT-6.1 Sol.

### When to use it

- Hard visual tasks such as interpreting technical drawings or matching product photos to catalog entries, where one careful answer is needed.
- Precise computer-use steps on application screens and forms.
- Drafting and revising text that must be clear for its audience.
- OpenAI says "For the most complex coding tasks, GPT-6.1 Sol and GPT-6 Astra remain the better choice," so use GPT-6.1 Sol Pro there; for routine Terra work use standard GPT-6.1 Terra.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-6.1-terra-pro",
    messages=[{"role": "user", "content": "Rewrite this project update for a non-technical client in under 80 words: 'We refactored the auth middleware, cut p95 latency 30%, and moved session storage to Redis.'"}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `seed`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | Yes | Off at `reasoning_effort: "low"`; at `high` a short logic puzzle used 37 reasoning tokens. |

### Example response

Real response to "A rectangular room measures 4.2 m by 3.5 m and has a 1.2 m by 0.8 m built-in closet in one corner. What is the usable floor area? Show the calculation in one line." through Chat Completions, trimmed.

```json
{
  "id": "eff5a122-fd7b…",
  "object": "chat.completion",
  "model": "openai/gpt-6.1-terra-pro",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Usable floor area = (4.2 × 3.5) − (1.2 × 0.8) = **13.74 m²**."
      }
    }
  ],
  "usage": {
    "completion_tokens": 120,
    "completion_tokens_details": {
      "reasoning_tokens": 25
    },
    "prompt_tokens": 1597,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 1717
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $1.00 |
| Output | $5.00 |
| Cached input (read) | $0.05 |
| Cache write, 5-minute | $1.25 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-6.1 Terra](/models/openai/gpt-6.1-terra): the same model in standard mode, faster and cheaper per request.
- [GPT-6.1 Sol Pro](/models/openai/gpt-6.1-sol-pro): the GPT-6.1 Sol tier in pro mode, which OpenAI prefers for complex coding.
- [GPT-5.6 Terra Pro](/models/openai/gpt-5.6-terra-pro): the previous Terra generation in pro mode.

---
Machine-readable: [`catalog/models/openai/gpt-6.1-terra-pro.json`](../../../catalog/models/openai/gpt-6.1-terra-pro.json) · Store page: https://www.sandbase.ai/model/openai/gpt-6.1-terra-pro
