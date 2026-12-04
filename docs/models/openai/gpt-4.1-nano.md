# OpenAI: GPT-4.1 Nano API: pricing, parameters and code examples

`openai/gpt-4.1-nano` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.1 input / $0.4 output per 1M tokens · **Modes:** sync

GPT-4.1 nano is the fastest and smallest tier of OpenAI's GPT-4.1 series, released in April 2025 as a non-reasoning model with text and image input and text output. It keeps the 1M-token context window and the instruction-following and tool-calling focus of its siblings, and OpenAI points to low-latency tasks such as classification and autocompletion. Choose it for high-volume, simple workloads; GPT-4.1 mini or GPT-4.1 handle harder prompts better.

## Pricing

- Input **$0.1** / output **$0.4** per 1M tokens (USD)
- cache read multiplier: 0.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-4.1-nano", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-4.1-nano', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-4.1-nano", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-4.1-nano", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `structured_output`, `function_calling`
## Details

GPT-4.1 nano is the smallest model in OpenAI's GPT-4.1 series, released on April 14, 2025 as OpenAI's first nano model. OpenAI's docs call it the "Fastest, most cost-efficient version of GPT-4.1," and the launch post says "It's ideal for tasks like classification or autocompletion." OpenAI lists it as shut down in its own API since October 23, 2026.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | April 14, 2025 |
| Status | Shut down in OpenAI's API on October 23, 2026; OpenAI recommends `gpt-5.6-luna` |
| Input | Text, images |
| Output | Text |
| Context window | 1,047,576 tokens |
| Max output | 32,768 tokens per request (`max_tokens`) |
| Knowledge cutoff | June 1, 2024 |
| Thinking | None; it is a non-reasoning model |
| Vendor model ID | `gpt-4.1-nano` (snapshot `gpt-4.1-nano-2025-04-14`) |

### Key capabilities

These points come from OpenAI's GPT-4.1 announcement and the GPT-4.1 nano model page.

- **Lowest latency in the GPT-4.1 series.** OpenAI says it "most often returns the first token in less than five seconds for queries with 128,000 input tokens."
- **Small-model scores.** OpenAI reports 80.1% on MMLU, 50.3% on GPQA Diamond (GPT-4o mini: 40.2%) and 9.8% on Aider polyglot.
- **Full 1M-token context.** It keeps the series' 1M-token window, and in OpenAI's needle-in-a-haystack eval it retrieved the needle at every position up to 1M tokens.
- **Same API features as its siblings.** Function calling, Structured Outputs, fine-tuning and predicted outputs are supported.

### When to use it

- Classification and tagging where latency and cost matter most.
- Autocompletion and short suggestions in an editor or form.
- Simple lookups or extraction over long inputs that need the 1M window but little reasoning.
- OpenAI's page says "we recommend starting with GPT-5 nano for more complex tasks"; for harder prompts in this series, GPT-4.1 mini or GPT-4.1 do better. OpenAI names GPT-5.6 Luna as the replacement.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-4.1-nano",
    messages=[{"role": "user", "content": "Complete this sentence in under ten words: 'The quickest way to reset your router is'"}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p` and `seed`.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | No | It is not a reasoning model; `reasoning_tokens` is always 0. |

### Example response

Real response to "Label the sentiment of this review as positive, negative or neutral, one word only: 'Battery life is fine, but the screen scratches too easily.'" through Chat Completions, trimmed.

```json
{
  "id": "8fdec614-20c0…",
  "object": "chat.completion",
  "model": "openai/gpt-4.1-nano",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Negative"
      }
    }
  ],
  "usage": {
    "completion_tokens": 2,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 37,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 39
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.10 |
| Output | $0.40 |
| Cached input (read) | $0.025 |

### Related models

- [GPT-4.1 Mini](/models/openai/gpt-4.1-mini): the next GPT-4.1 tier, for prompts that nano gets wrong.
- [GPT-4.1](/models/openai/gpt-4.1): the full GPT-4.1 model with the best quality in the series.
- [GPT-5.6 Luna](/models/openai/gpt-5.6-luna): OpenAI's named replacement after the shutdown.

---
Machine-readable: [`catalog/models/openai/gpt-4.1-nano.json`](../../../catalog/models/openai/gpt-4.1-nano.json) · Store page: https://www.sandbase.ai/model/openai/gpt-4.1-nano
