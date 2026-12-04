# OpenAI: GPT-5 Mini API: pricing, parameters and code examples

`openai/gpt-5-mini` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.25 input / $2 output per 1M tokens · **Modes:** sync

GPT-5 mini is the faster, more efficient tier of OpenAI's GPT-5 reasoning family, released in August 2025 with text and image input and text output. OpenAI recommends it for well-defined tasks and precise prompts in low-latency, high-volume workloads, keeping GPT-5's configurable reasoning. Choose it over full GPT-5 when speed and throughput matter more than maximum depth; OpenAI's later small models are its suggested successors.

## Pricing

- Input **$0.25** / output **$2** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-5-mini", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-5-mini', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-5-mini", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-5-mini", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-5 mini is the middle of the three API sizes of OpenAI's GPT-5 reasoning family, released on August 7, 2025 alongside `gpt-5` and `gpt-5-nano`. OpenAI's model page describes it as "strong intelligence for cost sensitive, low latency, high volume workloads." OpenAI now marks it deprecated and says that "for most new low-latency, high-volume workloads, we recommend starting with GPT-6.1 Terra."

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | August 7, 2025 |
| Status | Deprecated; OpenAI recommends GPT-6.1 Terra for new workloads |
| Input | Text, images |
| Output | Text |
| Context window | 400,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | May 31, 2024 |
| Thinking | `reasoning_effort`: `minimal`, `low`, `medium` (default), `high`; plus `verbosity`: `low`, `medium` (default), `high` |
| Vendor model ID | `gpt-5-mini` (snapshot `gpt-5-mini-2025-08-07`) |

### Key capabilities

These points come from OpenAI's GPT-5 developer announcement and the GPT-5 mini model docs.

- **Close to GPT-5 on reasoning.** At high effort OpenAI reports 91.1% on AIME 2025 (GPT-5: 94.6%) and 82.3% on GPQA Diamond (GPT-5: 85.7%), ahead of o4-mini on both GPQA (81.4%) and HLE (16.7% vs 14.7%).
- **Coding.** 71.0% on SWE-bench Verified, above o3 (69.1%) and below full GPT-5 (74.9%).
- **Instruction following.** On OpenAI's internal hard instruction-following eval it scored 65.8%, slightly above full GPT-5 (64.0%).
- **Same controls as GPT-5.** It shares GPT-5's `reasoning_effort` with the `minimal` level, `verbosity`, custom tools with plaintext inputs, parallel tool calls, Structured Outputs and prompt caching.

### When to use it

- Cost-sensitive, low-latency, high-volume workloads, the use OpenAI's model page names.
- Well-defined tasks with precise prompts where `minimal` or `low` effort keeps responses fast.
- Workloads already validated on GPT-5 mini that need a pinned, known model.
- For new low-latency, high-volume work, OpenAI recommends GPT-6.1 Terra instead.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-5-mini",
    messages=[{"role": "user", "content": "Classify this support ticket as billing, bug or feature request: \"I was charged twice for my October invoice.\""}],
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
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 64 reasoning tokens at `low` and 256 at `high`. |

### Example response

Real response to "Convert these dates to ISO 8601 format, one per line: 3 March 2025, 12/31/2024 (US format), July 4th 2026." through Chat Completions, trimmed.

```json
{
  "id": "4c2d122c-35cc…",
  "object": "chat.completion",
  "model": "openai/gpt-5-mini",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "2025-03-03\n2024-12-31\n2026-07-04"
      }
    }
  ],
  "usage": {
    "completion_tokens": 221,
    "completion_tokens_details": {
      "reasoning_tokens": 192
    },
    "prompt_tokens": 46,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 267
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.25 |
| Output | $2.00 |
| Cached input (read) | $0.025 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-5](/models/openai/gpt-5): the full-size GPT-5 model, stronger on coding and long-context retrieval
- [GPT-6.1 Terra](/models/openai/gpt-6.1-terra): the model OpenAI now recommends for new low-latency, high-volume workloads
- [GPT-5.4 Mini](/models/openai/gpt-5.4-mini): a later mini tier that OpenAI says runs more than twice as fast as GPT-5 mini

---
Machine-readable: [`catalog/models/openai/gpt-5-mini.json`](../../../catalog/models/openai/gpt-5-mini.json) · Store page: https://www.sandbase.ai/model/openai/gpt-5-mini
