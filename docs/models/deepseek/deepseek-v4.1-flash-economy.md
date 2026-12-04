# DeepSeek: DeepSeek V4.1 Flash Economy API: pricing, parameters and code examples

`deepseek/deepseek-v4.1-flash-economy` · LLM · DeepSeek · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.3 input / $1.2 output per 1M tokens · **Modes:** sync

DeepSeek V4.1 Flash Economy is a lower-cost service tier of the October 17, 2026 snapshot of DeepSeek V4.1 Flash, served through Volcengine Ark. It keeps the 1M-token context window, image input and reasoning of the standard model, and suits cost-sensitive batch and agent workloads that can accept higher latency.

## Pricing

- Input **$0.3** / output **$1.2** per 1M tokens (USD)
- cache read multiplier: 0.02

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deepseek/deepseek-v4.1-flash-economy", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='deepseek/deepseek-v4.1-flash-economy', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "deepseek/deepseek-v4.1-flash-economy", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "deepseek/deepseek-v4.1-flash-economy", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

DeepSeek V4.1 Flash Economy is a lower-cost service tier for the October 17, 2026 snapshot of DeepSeek V4.1 Flash. The underlying model, DeepSeek-V4.1-Flash-1017, is a minor update to V4.1 Flash, which DeepSeek calls "the smallest model in our new architecture family" and ships "with native visual understanding." DeepSeek says the 1017 update "reduces task execution time and output length"; the economy tier itself is a serving option and has no DeepSeek announcement.

### Model specs

| Spec | Value |
|---|---|
| Developer | DeepSeek |
| Released | Model snapshot October 17, 2026 |
| Parameters / architecture | 552B-parameter mixture-of-experts backbone with a causal encoder-decoder design, 8B active parameters for input and 16B for output |
| Input | Text, images |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 384,000 tokens per request (`max_tokens`) |
| Thinking | Thinking and non-thinking modes; reasoning effort is a continuous integer setting from 1 to 100 |
| License | MIT (code and weights) |

### Key capabilities

These points come from DeepSeek's V4.1-Flash announcement, the DeepSeek-V4.1-Flash and V4.1-Flash-1017 model cards and DeepSeek's change log. They describe the underlying model, not the economy tier.

- **Gains over the first V4.1 Flash.** DeepSeek reports 42.6 on HLE without tools (V4.1 Flash: 36.8) and 42.3 on Terminal-Bench 4.0 (31.2).
- **Agent and automation tasks.** It scores 77.0 on DeepSWE v1.1 (Opus 5: 74.0) and 60.5 on Automation-Bench (Opus 5: 50.3).
- **Vision.** Images are part of training from the start of pre-training; the snapshot scores 92.5 on BabyVision (Opus 5: 94.1) and 83.0 on Chartography (Opus 5: 84.0).
- **Shorter runs.** DeepSeek calls the update a "new performance-cost Pareto optimum", with shorter runtimes and outputs than the previous V4.1 Flash.

### When to use it

- Batch jobs and background agents where lower cost matters more than response latency.
- Large volumes of coding, reasoning or image-understanding tasks on the 1017 snapshot.
- Long inputs up to the 1M-token context, where DeepSeek recommends allowing at least 256K `max_tokens` for long reasoning.
- For interactive, latency-sensitive use, the standard DeepSeek V4.1 Flash tier is the better fit.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="deepseek/deepseek-v4.1-flash-economy",
    messages=[{"role": "user", "content": "Classify each of these 20 customer support tickets as billing, bug, or feature request and return JSON."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `top_k`, `frequency_penalty`, `presence_penalty`, `seed` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 22 reasoning tokens at `low` and 46 at `high`. |

### Example response

Real response to "Classify this support ticket as billing, bug or feature request and give a one-sentence reason: 'I was charged twice for my November subscription.'" through Chat Completions, trimmed.

```json
{
  "id": "75ef26aa-b86f…",
  "object": "chat.completion",
  "model": "deepseek/deepseek-v4.1-flash-economy",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Billing — It reports a duplicate charge for a November subscription, which is a billing issue."
      }
    }
  ],
  "usage": {
    "completion_tokens": 75,
    "completion_tokens_details": {
      "reasoning_tokens": 55
    },
    "prompt_tokens": 60,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 135
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.30 |
| Output | $1.20 |
| Cached input (read) | $0.006 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [DeepSeek V4.1 Flash](/models/deepseek/deepseek-v4.1-flash): the standard tier of the same model, for lower latency
- [DeepSeek V4.1 Flash (free)](/models/deepseek/deepseek-v4.1-flash:free): a free tier of V4.1 Flash, for trying the model
- [DeepSeek V4 Pro 0813](/models/deepseek/deepseek-v4-pro-0813): DeepSeek's larger V4 model, text only, which DeepSeek still serves

---
Machine-readable: [`catalog/models/deepseek/deepseek-v4.1-flash-economy.json`](../../../catalog/models/deepseek/deepseek-v4.1-flash-economy.json) · Store page: https://www.sandbase.ai/model/deepseek/deepseek-v4.1-flash-economy
