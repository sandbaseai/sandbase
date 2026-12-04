# OpenAI: GPT-5.6 Sol API: pricing, parameters and code examples

`openai/gpt-5.6-sol` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $4 input / $20 output per 1M tokens · **Modes:** sync

GPT-5.6 Sol is the flagship tier of OpenAI's GPT-5.6 reasoning family, accepting text and image input; OpenAI says it roughly corresponds to the unsuffixed tier of earlier GPT-5 families, and the plain GPT-5.6 name routes to it. OpenAI positions it for complex professional work, including coding, knowledge work, cybersecurity and science. Pick it over GPT-5.6 Terra or Luna when tasks need the most capability in this family, or the Sol Pro variant for the hardest requests.

## Pricing

- Input **$4** / output **$20** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-5.6-sol", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-5.6-sol', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-5.6-sol", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-5.6-sol", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-5.6 Sol is the flagship tier of OpenAI's GPT-5.6 family, generally available from July 9, 2026 after a limited preview, alongside the lower-cost GPT-5.6 Terra and Luna. OpenAI calls it "our new flagship" and its model docs describe a "GPT-5.6 flagship model for complex professional work" that "roughly corresponds to the unsuffixed model tier used in earlier GPT-5 families." The `gpt-5.6` alias routes to this model.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | July 9, 2026 (general availability; limited preview from June 2026) |
| Status | Superseded by the GPT-6 family (GPT-6 Astra, GPT-6.1 Sol) |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | February 16, 2026 |
| Thinking | `reasoning.effort`: `none`, `low`, `medium` (default), `high`, `xhigh`, `max`; `standard` and `pro` reasoning modes in the Responses API |
| Vendor model ID | `gpt-5.6-sol` (alias `gpt-5.6`) |

### Key capabilities

These points come from OpenAI's GPT-5.6 announcement and the GPT-5.6 Sol model page.

- **Coding.** OpenAI calls it "our best coding model yet" at launch and reports 64.6% on SWE-Bench Pro (GPT-5.5: 59.4%) and 88.8% on Terminal-Bench 2.1 (GPT-5.5: 85.6%).
- **Professional knowledge work.** OpenAI reports a GDPval-AA v2 Elo of 1747.8 (GPT-5.5: 1493.7) and 43.2% on its internal management consulting eval (GPT-5.5: 31.3%).
- **Computer use.** OpenAI reports 62.6% on OSWorld 2.0 (GPT-5.5: 47.5%) and 90.4% on BrowseComp.
- **Science and math.** OpenAI reports 83% on FrontierMath Tier 4 (GPT-5.5: 72.5%) and 28.7% on GeneBench Pro (GPT-5.5: 12%).
- **Defensive cybersecurity.** OpenAI lists "secure code review, patching, threat modeling, and blue teaming" as uses, and launched Sol with added protections for sensitive cyber requests.

### When to use it

- Complex professional work in the GPT-5.6 family: coding, documents and analysis.
- Science and research tasks that need the most capability GPT-5.6 offers.
- Defensive security work such as code review and threat modeling.
- Existing workloads validated on GPT-5.6; for new work, OpenAI's later GPT-6 Astra and GPT-6.1 Sol score higher on its published benchmarks.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-5.6-sol",
    messages=[{"role": "user", "content": "Draft a short threat model for a web app that lets users upload profile photos."}],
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
| Reasoning | By default | A short logic puzzle used 0 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "A tank fills at 12 litres per minute and leaks at 3 litres per minute. It starts with 40 litres and holds 400 litres. How many minutes until it is full? Show the calculation in two lines." through Chat Completions, trimmed.

```json
{
  "id": "1a51c36f-2985…",
  "object": "chat.completion",
  "model": "openai/gpt-5.6-sol",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Net fill rate: \\(12-3=9\\) litres/minute; volume needed: \\(400-40=360\\) litres.  \nTime: \\(360\\div9=\\boxed{40\\text{ minutes}}\\)."
      }
    }
  ],
  "usage": {
    "completion_tokens": 78,
    "completion_tokens_details": {
      "reasoning_tokens": 25
    },
    "prompt_tokens": 51,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 129
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $4.00 |
| Output | $20.00 |
| Cached input (read) | $0.40 |
| Cache write, 5-minute | $5.00 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-5.6 Terra](/models/openai/gpt-5.6-terra): the balanced GPT-5.6 tier at a lower price
- [GPT-5.6 Sol Pro](/models/openai/gpt-5.6-sol-pro): the same Sol model in pro reasoning mode for hard requests
- [GPT-6 Astra](/models/openai/gpt-6-astra): the GPT-6 flagship that followed, ahead of GPT-5.6 Sol on OpenAI's benchmarks

---
Machine-readable: [`catalog/models/openai/gpt-5.6-sol.json`](../../../catalog/models/openai/gpt-5.6-sol.json) · Store page: https://www.sandbase.ai/model/openai/gpt-5.6-sol
