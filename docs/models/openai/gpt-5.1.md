# OpenAI: GPT-5.1 API: pricing, parameters and code examples

`openai/gpt-5.1` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.25 input / $10 output per 1M tokens · **Modes:** sync

GPT-5.1 is OpenAI's GPT-5 series flagship released in November 2025 for coding and agentic tasks, with text and image input and text output. It adapts how long it thinks to task complexity, spending fewer tokens on simple requests and staying persistent on hard ones, and adds a no-reasoning mode that behaves like a low-latency non-reasoning model with strong tool calling. It succeeds GPT-5 as the full-size general-purpose option in that line.

## Pricing

- Input **$1.25** / output **$10** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-5.1", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-5.1', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-5.1", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-5.1", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-5.1 is a model in OpenAI's GPT-5 series, released to the API on November 13, 2025 as the successor to GPT-5. OpenAI describes it as "the next model in the GPT-5 series that balances intelligence and speed for a wide range of agentic and coding tasks", and its model page calls it "our flagship model for coding and agentic tasks with configurable reasoning and non-reasoning effort." OpenAI now lists the model as deprecated.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | November 13, 2025 |
| Status | Deprecated (OpenAI's model page gives no shutdown date or named replacement) |
| Input | Text, images |
| Output | Text |
| Context window | 400,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | September 30, 2024 |
| Thinking | `reasoning_effort`: `none` (default), `low`, `medium`, `high` |
| Vendor model ID | `gpt-5.1` (snapshot `gpt-5.1-2025-11-13`) |

### Key capabilities

These points come from OpenAI's GPT-5.1 developer announcement and model docs.

- **Adaptive thinking time.** OpenAI says it "dynamically adapts how much time it spends thinking based on the complexity of the task". In OpenAI's example, an npm question took about 2 seconds and 50 tokens on GPT-5.1 versus about 10 seconds and 250 tokens on GPT-5.
- **No-reasoning mode by default.** With `reasoning_effort` set to `none`, the default, it behaves like a non-reasoning model. OpenAI says this mode does better than GPT-5 at `minimal` on parallel tool calls, coding, instruction following and search.
- **Coding.** OpenAI reports 76.3% on SWE-bench Verified at high effort, up from 72.8% for GPT-5, and says it "feels more intuitive to use for coding and more communicative with user-facing updates."
- **Reasoning and tool use.** 88.1% on GPQA Diamond without tools (GPT-5: 85.7%) and 67.0% on Tau2-bench Airline (GPT-5: 62.6%). It scored slightly lower than GPT-5 on AIME 2025 (94.0% vs 94.6%) and Tau2-bench Retail (77.9% vs 81.1%).
- **Agent tools and longer caching.** OpenAI added the `apply_patch` and `shell` tools in the Responses API with this release, and extended prompt cache retention to 24 hours with `prompt_cache_retention='24h'`.

### When to use it

- Latency-sensitive chat and tool calling in `none` mode, which OpenAI recommends for these workloads.
- Harder coding and agent tasks at `low` or `medium` effort, or `high` when OpenAI says reliability matters more than speed.
- Multi-turn chat, coding sessions and retrieval flows that reuse a long prompt prefix, where OpenAI points to 24-hour caching.
- For long-running agentic coding in Codex-style harnesses, OpenAI recommends GPT-5.1 Codex instead.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-5.1",
    messages=[{"role": "user", "content": "Write a Python function that removes duplicate emails from a list, case-insensitively, keeping the first occurrence."}],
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
| Reasoning | Yes | Off at `reasoning_effort: "low"`; at `high` a short logic puzzle used 21 reasoning tokens. |

### Example response

Real response to "What single npm command lists the packages I have installed globally, without their dependencies? Give the command and one sentence of explanation." through Chat Completions, trimmed.

```json
{
  "id": "db55eb20-4edd…",
  "object": "chat.completion",
  "model": "openai/gpt-5.1",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "```bash\nnpm ls -g --depth=0\n```\n\nThis lists only the top-level globally installed packages (no nested dependencies) in your npm environment."
      }
    }
  ],
  "usage": {
    "completion_tokens": 42,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 31,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 73
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $1.25 |
| Output | $10.00 |
| Cached input (read) | $0.125 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-5](/models/openai/gpt-5): the GPT-5 model it succeeds, which has no `none` reasoning default
- [GPT-5.2](/models/openai/gpt-5.2): the next GPT-5 series flagship, aimed at professional work and long-running agents
- [GPT-5.1-Codex](/models/openai/gpt-5.1-codex): GPT-5.1 tuned for long-running agentic coding in Codex-style harnesses

---
Machine-readable: [`catalog/models/openai/gpt-5.1.json`](../../../catalog/models/openai/gpt-5.1.json) · Store page: https://www.sandbase.ai/model/openai/gpt-5.1
