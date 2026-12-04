# OpenAI: GPT-5.6 Terra Pro API: pricing, parameters and code examples

`openai/gpt-5.6-terra-pro` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $12 output per 1M tokens · **Modes:** sync

GPT-5.6 Terra Pro is the same GPT-5.6 Terra model, the balanced middle tier of OpenAI's GPT-5.6 family, served in OpenAI's pro reasoning mode instead of standard mode. Pro mode applies more model work to each request and returns a single final answer, which OpenAI says can improve reliability on difficult problems while increasing latency and token usage. It fits harder coding, review or analysis tasks where Terra's tier is preferred but extra quality on a single answer matters.

## Pricing

- Input **$2** / output **$12** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-5.6-terra-pro", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-5.6-terra-pro', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-5.6-terra-pro", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-5.6-terra-pro", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-5.6 Terra Pro is GPT-5.6 Terra run in OpenAI's pro reasoning mode via `reasoning.mode: "pro"` in the Responses API. GPT-5.6 Terra, released on July 9, 2026, is the "GPT-5.6 model that balances intelligence and cost" and, per OpenAI, "roughly corresponds to the mini model tier used in earlier GPT-5 families." OpenAI's launch post describes it as a lower-cost model "with performance competitive with GPT-5.5."

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | July 9, 2026 (GPT-5.6 Terra) |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | February 16, 2026 |
| Thinking | Pro reasoning mode (`reasoning.mode: "pro"`, Responses API); `reasoning.effort` `none`, `low`, `medium` (default), `high`, `xhigh`, `max` |
| Vendor model ID | `gpt-5.6-terra` with `reasoning.mode: "pro"` |

### Key capabilities

These points come from OpenAI's model docs, reasoning-mode guide and the GPT-5.6 announcement.

- **Pro mode on a mini-class tier.** Pro-mode tokens bill at Terra's rates, which OpenAI cut by 20% on July 30, 2026.
- **GPT-5.5-level results.** In OpenAI's launch table, Terra scores 50.4% on Agents' Last Exam (GPT-5.5: 46.9%) and 63.4% on SWE-Bench Pro (GPT-5.5: 59.4%).
- **Coding and science.** OpenAI reports 87.4% on Terminal-Bench 2.1 and 92.9% on GPQA Diamond for Terra.
- **Superseded by GPT-6.1 Terra.** OpenAI says GPT-6.1 Terra's standard prices are 50% lower than GPT-5.6 Terra's and that it more than doubles GPT-5.6 Terra's published Terminal-Bench 4.0 score.

### When to use it

- Hard problems on an existing GPT-5.6 Terra integration where one more reliable answer is worth the latency.
- Code review or debugging at a budget below GPT-5.6 Sol.
- Analysis tasks that previously ran on GPT-5.5 and now need more careful answers.
- OpenAI recommends standard mode for routine work, so use GPT-5.6 Terra there; GPT-6.1 Terra Pro is the newer, cheaper Terra option.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-5.6-terra-pro",
    messages=[{"role": "user", "content": "Find the bug in this SQL query and return the corrected version: SELECT name, COUNT(*) FROM orders GROUP BY customer_id;"}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature` and `seed`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 16 reasoning tokens at `low` and 24 at `high`. |

### Example response

Real response to "Three friends split a $96 bill. Ana pays twice what Ben pays, and Cara pays $16 more than Ben. How much does each pay? One line per person." through Chat Completions, trimmed.

```json
{
  "id": "b0966b98-bbc5…",
  "object": "chat.completion",
  "model": "openai/gpt-5.6-terra-pro",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Ana: $40  \nBen: $20  \nCara: $36"
      }
    }
  ],
  "usage": {
    "completion_tokens": 221,
    "completion_tokens_details": {
      "reasoning_tokens": 144
    },
    "prompt_tokens": 1789,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 2010
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $2.00 |
| Output | $12.00 |
| Cached input (read) | $0.20 |
| Cache write, 5-minute | $2.50 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-5.6 Terra](/models/openai/gpt-5.6-terra): the same model in standard mode.
- [GPT-5.6 Sol Pro](/models/openai/gpt-5.6-sol-pro): the GPT-5.6 flagship tier in pro mode.
- [GPT-6.1 Terra Pro](/models/openai/gpt-6.1-terra-pro): the newer Terra in pro mode at lower prices.

---
Machine-readable: [`catalog/models/openai/gpt-5.6-terra-pro.json`](../../../catalog/models/openai/gpt-5.6-terra-pro.json) · Store page: https://www.sandbase.ai/model/openai/gpt-5.6-terra-pro
