# OpenAI: GPT-5.4 API: pricing, parameters and code examples

`openai/gpt-5.4` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2.5 input / $15 output per 1M tokens · **Modes:** sync

GPT-5.4 is OpenAI's flagship GPT-5.4 reasoning model for complex professional work, released in March 2026 with text and image input, text output and a context window of about 1.05M tokens. OpenAI positions it for coding, professional knowledge work and multi-step agent workflows, with configurable reasoning effort and broad tool support including web search, code interpreter, computer use and MCP. Choose it over GPT-5.4 mini or nano when task depth matters more than speed.

## Pricing

- Input **$2.5** / output **$15** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-5.4", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-5.4', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-5.4", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-5.4", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-5.4 is OpenAI's GPT-5.4 flagship reasoning model, released on March 5, 2026 in the API and in ChatGPT, where GPT-5.4 Thinking replaced GPT-5.2 Thinking. OpenAI called it "our most capable and efficient frontier model for professional work" and "the first general-purpose model we've released with native, state-of-the-art computer-use capabilities." It was later followed by GPT-5.5, and OpenAI's model docs now describe it as "a more affordable model for coding and professional work."

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | March 5, 2026 |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | August 31, 2025 |
| Thinking | Reasoning effort `none` (default), `low`, `medium`, `high`, `xhigh` |
| Vendor model ID | `gpt-5.4` (snapshot `gpt-5.4-2026-03-05`) |

### Key capabilities

These points come from OpenAI's GPT-5.4 announcement and API model docs.

- **Native computer use.** Through the updated `computer` tool it can write Playwright code or issue mouse and keyboard commands from screenshots. OpenAI reports 75.0% on OSWorld-Verified (GPT-5.2: 47.3%), above the 72.4% human baseline it cites.
- **Knowledge work and spreadsheets.** OpenAI reports 83.0% on GDPval (GPT-5.2: 70.9%) and 87.3% on internal investment banking modeling tasks (GPT-5.2: 68.4%).
- **Fewer factual errors.** OpenAI calls it "our most factual model yet": compared with GPT-5.2, individual claims are 33% less likely to be false and full responses 18% less likely to contain an error.
- **Tool search.** The model receives a short tool list and loads full definitions only when needed. On MCP Atlas, OpenAI says this cut total tokens by 47% at the same accuracy.
- **Coding and research.** It reports 57.7% on SWE-Bench Pro (GPT-5.2: 55.6%) and 82.7% on BrowseComp (GPT-5.2: 65.8%).

### When to use it

- Building and editing spreadsheets, presentations and documents.
- Agents that complete real tasks across websites and software, using the `computer` tool.
- Complex frontend work and long-running coding tasks.
- Deep web research that needs many searches and sources.
- OpenAI's newer GPT-5.5 scores higher on most of the same benchmarks; choose it when quality matters more than per-token price.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-5.4",
    messages=[{"role": "user", "content": "Draft a one-page project status memo for leadership covering progress, risks and next steps for a website migration."}],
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
| Reasoning | By default | A short logic puzzle used 15 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "Write a three-sentence executive summary for a memo announcing that the company's office move is delayed from March to May because of a permit issue." through Chat Completions, trimmed.

```json
{
  "id": "7bc3da0d-7f61…",
  "object": "chat.completion",
  "model": "openai/gpt-5.4",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Our office relocation has been delayed from March to May due to an unexpected permit issue affecting the new site. We are actively working with the relevant…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 75,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 34,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 109
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $2.50 |
| Output | $15.00 |
| Cached input (read) | $0.25 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-5.5](/models/openai/gpt-5.5): the successor flagship, with higher scores on coding, long context and computer use
- [GPT-5.4 Mini](/models/openai/gpt-5.4-mini): the smaller GPT-5.4 tier, more than twice as fast as GPT-5 mini, for high-volume work
- [GPT-5.2](/models/openai/gpt-5.2): the previous flagship that GPT-5.4 replaced, with a 400K context window

---
Machine-readable: [`catalog/models/openai/gpt-5.4.json`](../../../catalog/models/openai/gpt-5.4.json) · Store page: https://www.sandbase.ai/model/openai/gpt-5.4
