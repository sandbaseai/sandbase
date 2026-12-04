# OpenAI: GPT-5 API: pricing, parameters and code examples

`openai/gpt-5` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.25 input / $10 output per 1M tokens · **Modes:** sync

GPT-5 is OpenAI's reasoning model released in August 2025 for coding, reasoning and agentic tasks across domains, accepting text and image input and producing text. OpenAI describes it as a coding collaborator for fixing bugs, editing code and answering questions about complex codebases, with configurable reasoning effort that includes a minimal setting for quicker replies. OpenAI now labels it a previous model, and later GPT-5.x releases are its recommended successors for fresh work.

## Pricing

- Input **$1.25** / output **$10** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-5", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-5', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-5", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-5", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-5 is the reasoning model OpenAI released to the API on August 7, 2025 in three sizes, `gpt-5`, `gpt-5-mini` and `gpt-5-nano`, calling it "our best model yet for coding and agentic tasks." OpenAI said that in the API it is "the reasoning model that powers maximum performance in ChatGPT." OpenAI's docs now describe it as "our previous model for coding, reasoning, and agentic tasks across domains," and it shuts down on December 11, 2026.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | August 7, 2025 |
| Status | Deprecated; OpenAI shuts it down on December 11, 2026 and recommends `gpt-6.2-sol` |
| Input | Text, images |
| Output | Text |
| Context window | 400,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | September 30, 2024 |
| Thinking | `reasoning.effort`: `minimal`, `low`, `medium`, `high` |
| Vendor model ID | `gpt-5` (snapshot `gpt-5-2025-08-07`) |

### Key capabilities

These points come from OpenAI's GPT-5 for developers announcement and the GPT-5 model page.

- **Coding.** 74.9% on SWE-bench Verified, up from 69.1% for o3, while using 22% fewer output tokens and 45% fewer tool calls than o3 at high effort. It also set 88% on Aider polyglot.
- **Agentic tool use.** 96.7% on tau2-bench telecom. OpenAI says it can chain dozens of tool calls in sequence and in parallel, and can write preamble messages between calls to report progress.
- **New controls at launch.** A `verbosity` parameter (`low`, `medium`, `high`), the `minimal` reasoning effort for faster answers, and custom tools that take plaintext input constrained by context-free grammars.
- **Instruction following.** 69.6% on Scale MultiChallenge, graded by o3-mini.

### When to use it

- Existing GPT-5 integrations until the December 11, 2026 shutdown.
- Bug fixes, code edits and questions about complex codebases.
- Agent loops with many tool calls.
- OpenAI's deprecations page names GPT-6.2 Sol as the replacement, and the GPT-5 model page recommends GPT-6.2 Astra.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-5",
    messages=[{"role": "user", "content": "Explain what this regex matches and give two example strings: ^[A-Z]{3}-\\d{4}$"}],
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
| Reasoning | Yes | Off at `reasoning_effort: "low"`; at `high` a short logic puzzle used 192 reasoning tokens. |

### Example response

Real response to "What does the Python expression sorted({3, 1, 2}, reverse=True)[0] evaluate to? Answer with the value and one sentence." through Chat Completions, trimmed.

```json
{
  "id": "2df55945-ff3c…",
  "object": "chat.completion",
  "model": "openai/gpt-5",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "3, because sorting the set in reverse order yields [3, 2, 1] and the first element is 3."
      }
    }
  ],
  "usage": {
    "completion_tokens": 228,
    "completion_tokens_details": {
      "reasoning_tokens": 192
    },
    "prompt_tokens": 37,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 265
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

- [GPT-5 Mini](/models/openai/gpt-5-mini): the smaller GPT-5 size for lower cost and latency.
- [GPT-5.1](/models/openai/gpt-5.1): the next GPT-5 release, which added a `none` reasoning default.
- [GPT-6.2 Sol](/models/openai/gpt-6.2-sol): OpenAI's recommended replacement after shutdown.

---
Machine-readable: [`catalog/models/openai/gpt-5.json`](../../../catalog/models/openai/gpt-5.json) · Store page: https://www.sandbase.ai/model/openai/gpt-5
