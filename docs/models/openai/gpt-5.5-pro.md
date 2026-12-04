# OpenAI: GPT-5.5 Pro API: pricing, parameters and code examples

`openai/gpt-5.5-pro` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $30 input / $180 output per 1M tokens · **Modes:** sync

GPT-5.5 Pro is a separate OpenAI model in the GPT-5.5 family that uses more compute to think harder and give consistently better answers, according to OpenAI. It is intended for tough, high-stakes problems where answer quality matters more than speed, and some requests can take several minutes to finish. Choose it over standard GPT-5.5 when reliability on difficult reasoning, coding or analysis justifies the extra latency; OpenAI serves it for multi-turn and batch API requests.

## Pricing

- Input **$30** / output **$180** per 1M tokens (USD)

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-5.5-pro", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-5.5-pro', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-5.5-pro", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-5.5-pro", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-5.5 Pro is a separate model ID in OpenAI's GPT-5.5 family, released in ChatGPT on April 23, 2026 and in the API on April 24, 2026. OpenAI says it "uses more compute to think harder and provide consistently better answers." Unlike the later pro-mode setups on GPT-5.6 and GPT-6 models, it has its own model ID and pricing, and OpenAI says "Existing Pro model IDs keep their current behavior and pricing."

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | April 24, 2026 (API) |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | December 1, 2025 |
| Thinking | `reasoning.effort`: `medium`, `high` (default), `xhigh` |
| Vendor model ID | `gpt-5.5-pro` (snapshot `gpt-5.5-pro-2026-04-23`) |

### Key capabilities

These points come from OpenAI's GPT-5.5 announcement, the GPT-5.5 Pro model page and the reasoning guide.

- **Slow by design.** OpenAI says "some requests may take several minutes to finish" and suggests background mode to avoid timeouts. It runs on the Responses API, including Batch, and does not support streaming.
- **Gains over GPT-5.5.** OpenAI reports 90.1% on BrowseComp (GPT-5.5: 84.4%), 39.6% on FrontierMath Tier 4 (35.4%) and 57.2% on Humanity's Last Exam with tools (52.2%).
- **Research partner use.** Early testers found its answers more comprehensive, well-structured and accurate than GPT-5.4 Pro, with OpenAI naming business, legal, education and data science as strong areas.
- **Tool support.** Web search, file search, image generation, code interpreter, hosted shell and MCP work in the Responses API; apply patch, skills, computer use and tool search do not.

### When to use it

- Research questions that need a thorough, well-sourced answer, such as reviewing a manuscript.
- Hard math and science problems.
- Business or legal analysis where accuracy matters more than speed.
- Batch jobs of difficult prompts that can wait for results.
- OpenAI now steers pro-level work to `reasoning.mode: "pro"` on newer models; for example, its deprecations page names GPT-6.2 Sol in pro mode as the replacement for `gpt-5-pro`.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-5.5-pro",
    messages=[{"role": "user", "content": "Critique this study design and list the three biggest threats to validity: 40 volunteers, no control group, self-reported sleep quality before and after using a new app."}],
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
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 36 reasoning tokens at `low` and 79 at `high`. |

### Example response

Real response to "Find all real x with x^4 - 5x^2 + 4 = 0. List the solutions and give a one-line justification." through Chat Completions, trimmed.

```json
{
  "id": "8db3653d-9833…",
  "object": "chat.completion",
  "model": "openai/gpt-5.5-pro",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "\\[\nx^4-5x^2+4=(x^2-1)(x^2-4)=0\n\\]\n\nSo the real solutions are:\n\n\\[\n\\boxed{x=-2,-1,1,2}\n\\]"
      }
    }
  ],
  "usage": {
    "completion_tokens": 120,
    "completion_tokens_details": {
      "reasoning_tokens": 63
    },
    "prompt_tokens": 37,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 157
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $30.00 |
| Output | $180.00 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-5.5](/models/openai/gpt-5.5): the standard GPT-5.5 model, faster and much cheaper per token.
- [GPT-6.2 Sol Pro](/models/openai/gpt-6.2-sol-pro): a newer pro-level option that uses pro mode on GPT-6.2 Sol.
- [GPT-5.6 Sol Pro](/models/openai/gpt-5.6-sol-pro): the next generation's flagship in pro mode.

---
Machine-readable: [`catalog/models/openai/gpt-5.5-pro.json`](../../../catalog/models/openai/gpt-5.5-pro.json) · Store page: https://www.sandbase.ai/model/openai/gpt-5.5-pro
