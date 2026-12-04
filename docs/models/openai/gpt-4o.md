# OpenAI: GPT-4o API: pricing, parameters and code examples

`openai/gpt-4o` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2.5 input / $10 output per 1M tokens · **Modes:** sync

GPT-4o ("o" for "omni") is OpenAI's versatile, high-intelligence GPT model released in May 2024, accepting text and image input and producing text output, including Structured Outputs. OpenAI describes it as fast and flexible, suited to general-purpose chat, image understanding, function calling and non-English language tasks. This entry tracks OpenAI's default GPT-4o alias; use one of the dated GPT-4o snapshots when a workload needs fixed behavior.

## Pricing

- Input **$2.5** / output **$10** per 1M tokens (USD)
- cache read multiplier: 0.5

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-4o", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-4o', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-4o", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-4o", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `structured_output`, `function_calling`
## Details

GPT-4o ("o" for "omni") was announced on May 13, 2024 as OpenAI's "new flagship model that can reason across audio, vision, and text in real time." In the API, the `gpt-4o` alias is a text and image model that OpenAI's docs describe as "our versatile, high-intelligence flagship model" at the time. This entry follows the alias, which OpenAI's docs list as pointing to `gpt-4o-2024-08-06`, and OpenAI now marks GPT-4o as deprecated.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | May 13, 2024 |
| Status | Deprecated; the snapshots behind the alias shut down on January 14, 2027, with `gpt-6-luna` as OpenAI's recommended replacement |
| Input | Text, images |
| Output | Text |
| Context window | 128,000 tokens |
| Max output | 16,384 tokens per request (`max_tokens`) |
| Knowledge cutoff | October 1, 2023 |
| Thinking | None; it is a non-reasoning model |
| Vendor model ID | `gpt-4o` (alias, currently `gpt-4o-2024-08-06`) |

### Key capabilities

These points come from OpenAI's GPT-4o announcement, the GPT-4o model page and the API changelog.

- **General-purpose at launch.** OpenAI's model page says it "is the best model for most tasks, and is our most capable model outside of our o-series models," a description written before the GPT-4.1 and GPT-5 releases.
- **Non-English text.** OpenAI says GPT-4o brought "significant improvement on text in non-English languages" and a new tokenizer with better compression across 20 representative languages.
- **Full API feature set for its era.** Streaming, function calling, Structured Outputs, fine-tuning and predicted outputs are all supported.
- **A moving alias.** `gpt-4o` resolves to a dated snapshot that OpenAI can change; OpenAI says snapshots "let you lock in a specific version of the model."

### When to use it

- General chat and question answering over text and images.
- Non-English writing and translation.
- Existing integrations built on GPT-4o that are not ready to migrate.
- OpenAI has deprecated GPT-4o and names GPT-6 Luna as the replacement; GPT-4.1 is the closer non-reasoning successor with a longer context. Pin a dated snapshot if you need fixed behavior.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-4o",
    messages=[{"role": "user", "content": "Translate 'Where is the nearest pharmacy?' into Japanese, Spanish and Hindi."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `frequency_penalty`, `presence_penalty`, `seed` and `stop`.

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

Real response to "In two sentences, explain why the sky looks red at sunset." through Chat Completions, trimmed.

```json
{
  "id": "e4e2cbd6-6e01…",
  "object": "chat.completion",
  "model": "openai/gpt-4o",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "The sky looks red at sunset because sunlight passes through more atmosphere, scattering shorter blue wavelengths and allowing longer red and orange wavelengths…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 47,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 20,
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
| Input | $2.50 |
| Output | $10.00 |
| Cached input (read) | $1.25 |

### Related models

- [GPT-4o (2024-11-20)](/models/openai/gpt-4o-2024-11-20): the latest dated GPT-4o snapshot, for pinned behavior.
- [GPT-4o-mini](/models/openai/gpt-4o-mini): the small, cheaper GPT-4o model for high-volume tasks.
- [GPT-4.1](/models/openai/gpt-4.1): the next non-reasoning generation with a 1M-token context.

---
Machine-readable: [`catalog/models/openai/gpt-4o.json`](../../../catalog/models/openai/gpt-4o.json) · Store page: https://www.sandbase.ai/model/openai/gpt-4o
