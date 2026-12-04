# OpenAI: GPT-6.1 Terra API: pricing, parameters and code examples

`openai/gpt-6.1-terra` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1 input / $5 output per 1M tokens · **Modes:** sync

GPT-6.1 Terra is the middle tier of OpenAI's GPT-6.1 family and the replacement for GPT-5.6 Terra, with text and image input. OpenAI positions it for everyday agentic, coding and writing work, with particular gains in visual reasoning over screenshots and documents and in computer use, at half the price of GPT-6.1 Sol. Reasoning effort ranges from none to max with medium as the default; choose GPT-6.1 Sol for harder work or GPT-6 Luna for the highest-volume tasks.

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
  -d '{"model": "openai/gpt-6.1-terra", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-6.1-terra', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-6.1-terra", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-6.1-terra", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-6.1 Terra is the middle, lower-cost tier of OpenAI's GPT-6.1 models, released on October 26, 2026 as the successor to GPT-5.6 Terra. OpenAI describes it as "a fast, efficient model that combines detailed visual reasoning and precise computer use", aimed at high-volume professional work, at half the standard API price of GPT-6.1 Sol.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | October 26, 2026 |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | June 1, 2026 |
| Thinking | `reasoning_effort` `none`, `low`, `medium` (default), `high`, `xhigh`, `max` |
| Vendor model ID | `gpt-6.1-terra` |

### Key capabilities

These points come from OpenAI's GPT-6.1 Terra announcement, its system card addendum and the model docs page.

- **Computer use.** On Agents' Last Exam at `medium` effort, OpenAI says it scores 15 points above GPT-5.6 Terra at roughly a third of the cost, and is comparable to GPT-6 Astra at a tenth of the per-token price. On OSWorld 2.1 at `medium` it exceeds GPT-5.6 Terra's top score.
- **Visual reasoning.** OpenAI says it beats GPT-5.6 Terra on MMMU-Pro at every reasoning setting and comes close to GPT-6 Astra and GPT-6.1 Sol, with examples such as reading technical drawings and filling out forms.
- **Command-line coding.** At `max` effort it scores 50.3% on Terminal-Bench 4.0, compared with 21.5% for GPT-5.6 Terra.
- **Fewer factual errors.** On OpenAI's internal error-inducing prompts, the error rate at `low` effort fell from 53.6% for GPT-5.6 Terra to 16.7%.
- **Writing.** The docs describe "clear, natural writing" as one of its strengths.

### When to use it

- High-volume computer-use agents that operate desktop apps, browsers and forms.
- Visual reasoning over documents, charts and technical drawings.
- Everyday drafting, such as proposals and customer-facing text.
- For the most complex coding tasks, OpenAI says "GPT-6.1 Sol and GPT-6 Astra remain the better choice."

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-6.1-terra",
    messages=[{"role": "user", "content": "Draft a short project proposal outline for migrating a team's issue tracker to a new tool, with goals, timeline and risks."}],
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
| Reasoning | Yes | Off at `reasoning_effort: "low"`; at `high` a short logic puzzle used 8 reasoning tokens. |

### Example response

Real response to "Rewrite this form error message so a non-technical user understands it, in one sentence: 'ERR_422: field dob failed ISO-8601 validation'." through Chat Completions, trimmed.

```json
{
  "id": "35cbe69f-7379…",
  "object": "chat.completion",
  "model": "openai/gpt-6.1-terra",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Please enter your date of birth in the format YYYY-MM-DD, for example, 1990-05-17."
      }
    }
  ],
  "usage": {
    "completion_tokens": 27,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 38,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 65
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

- [GPT-6.1 Sol](/models/openai/gpt-6.1-sol): the stronger GPT-6.1 model OpenAI recommends for complex coding, at twice Terra's price
- [GPT-5.6 Terra](/models/openai/gpt-5.6-terra): the previous Terra model that 6.1 Terra replaces
- [GPT-6.1 Terra Pro](/models/openai/gpt-6.1-terra-pro): the same Terra model in pro mode, for hard single requests

---
Machine-readable: [`catalog/models/openai/gpt-6.1-terra.json`](../../../catalog/models/openai/gpt-6.1-terra.json) · Store page: https://www.sandbase.ai/model/openai/gpt-6.1-terra
