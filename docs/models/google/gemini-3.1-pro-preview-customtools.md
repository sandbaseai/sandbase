# Google: Gemini 3.1 Pro Preview Custom Tools API: pricing, parameters and code examples

`google/gemini-3.1-pro-preview-customtools` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $12 output per 1M tokens · **Modes:** sync

Gemini 3.1 Pro Preview Custom Tools is a separate endpoint of Google's Gemini 3.1 Pro Preview, the Pro-tier reasoning model of the Gemini 3 series, tuned for agentic workflows that mix bash with custom tools. Google says it is better at prioritizing user-defined functions, such as file viewing or code search tools, over a general bash tool. Pick it for coding agents built on custom tools; Google notes quality may fluctuate in use cases that do not benefit from such tools, where the standard 3.1 Pro Preview fits better.

## Pricing

- Input **$2** / output **$12** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-3.1-pro-preview-customtools", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-3.1-pro-preview-customtools', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-3.1-pro-preview-customtools", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-3.1-pro-preview-customtools", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `audio_input`, `reasoning`, `structured_output`, `function_calling`
## Details

Gemini 3.1 Pro Preview Custom Tools is a separate Gemini API endpoint for Google's Gemini 3.1 Pro Preview, released alongside it in February 2026. Google built it for agentic workflows that mix bash with custom tools and says it is "better at prioritizing your custom tools (for example `view_file` or `search_code`)." Google also warns of "quality fluctuations in some use cases which don't benefit from such tools."

### Model specs

| Spec | Value |
|---|---|
| Developer | Google DeepMind |
| Released | February 2026, with Gemini 3.1 Pro Preview |
| Status | Preview |
| Based on | Gemini 3.1 Pro Preview (separate endpoint) |
| Input | Text, images, audio, video, PDF |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Thinking | Always on, as Gemini 3.1 Pro Preview |
| Vendor model ID | `gemini-3.1-pro-preview-customtools` |

### Key capabilities

These points come from the Gemini API model page for Gemini 3.1 Pro Preview and Google Cloud's Gemini 3.1 Pro model page.

- **Prefers your own tools.** Google says the endpoint picks user-defined functions such as `view_file` or `search_code` over a general bash tool more reliably than the standard endpoint.
- **Same model family and price.** Google Cloud lists it at the same price as `gemini-3.1-pro-preview`.
- **Some limits differ.** Google Cloud says the endpoint does not support Provisioned Throughput and uses the older multimodal input limits.

### When to use it

- Coding agents that expose file viewing, code search or editing tools alongside a shell.
- Agent harnesses where the standard endpoint falls back to bash commands instead of your structured tools.
- For chat, analysis or agents without custom tools, use the standard Gemini 3.1 Pro Preview, as Google advises.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="google/gemini-3.1-pro-preview-customtools",
    messages=[{"role": "user", "content": "Use the search_code and view_file tools to find where the session timeout is configured in this repository, then propose a change to 30 minutes."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `seed` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 303 reasoning tokens at `low` and 502 at `high`. |

### Example response

Real response to "You have tools view_file(path) and search_code(query). In one sentence, say which you would call first to find where SESSION_TIMEOUT is defined, and why." through Chat Completions, trimmed.

```json
{
  "id": "114b0bd7-b94f…",
  "object": "chat.completion",
  "model": "google/gemini-3.1-pro-preview-customtools",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "I would call `search_code(\"SESSION_TIMEOUT\")` first because it allows me to search the entire codebase to locate where the variable is defined, whereas…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 532,
    "completion_tokens_details": {
      "reasoning_tokens": 487
    },
    "prompt_tokens": 39,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 571
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $2.00 |
| Output | $12.00 |
| Cached input (read) | $0.20 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Gemini 3.1 Pro Preview](/models/google/gemini-3.1-pro-preview): the standard endpoint, better when no custom tools are involved
- [Gemini 4 Neon](/models/google/gemini-4-neon): a newer Gemini 4 model built for tool-heavy agent sessions
- [Gemini 3.6 Flash](/models/google/gemini-3.6-flash): a cheaper Flash model with built-in computer use

---
Machine-readable: [`catalog/models/google/gemini-3.1-pro-preview-customtools.json`](../../../catalog/models/google/gemini-3.1-pro-preview-customtools.json) · Store page: https://www.sandbase.ai/model/google/gemini-3.1-pro-preview-customtools
