# DeepSeek: DeepSeek V4 Pro 0813 API: pricing, parameters and code examples

`deepseek/deepseek-v4-pro-0813` · LLM · DeepSeek · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.32 input / $3.96 output per 1M tokens · **Modes:** sync

DeepSeek V4 Pro 0813 is the pinned GA release of DeepSeek V4 Pro from August 2026, for workloads that need a fixed version. It keeps V4 Pro's 1.6T-parameter mixture-of-experts design and 1M-token context, with thinking and non-thinking modes, tool calls and JSON output, and DeepSeek reports much stronger agent performance than the April preview, especially in production. DeepSeek has said it will keep serving V4 Pro alongside V4.1 Flash.

## Pricing

- Input **$1.32** / output **$3.96** per 1M tokens (USD)
- cache read multiplier: 0.0333

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deepseek/deepseek-v4-pro-0813", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='deepseek/deepseek-v4-pro-0813', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "deepseek/deepseek-v4-pro-0813", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "deepseek/deepseek-v4-pro-0813", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `reasoning`, `structured_output`, `function_calling`
## Details

DeepSeek V4 Pro 0813 is the general-availability release of DeepSeek V4 Pro, published on August 13, 2026 as open weights and on DeepSeek's app, web and API. DeepSeek says it is the official V4-Pro release "superseding the preview version, with greatly enhanced agentic capabilities", and calls it "broadly competitive with the strongest proprietary models available." It keeps the preview's architecture and adds a built-in DSpark speculative decoding module.

### Model specs

| Spec | Value |
|---|---|
| Developer | DeepSeek |
| Released | August 13, 2026 |
| Parameters / architecture | Same mixture-of-experts architecture as the V4 Pro preview (1.6T total, 49B active), with a DSpark speculative decoding module in the same checkpoint |
| Input | Text |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 384,000 tokens per request (`max_tokens`) |
| Thinking | `reasoning_effort` `low`, `high` and `max`; thinking on by default on DeepSeek's API |
| License | MIT (code and weights) |
| Vendor model ID | `deepseek-v4-pro` on DeepSeek's API (version DeepSeek-V4-Pro-0813); open weights `deepseek-ai/DeepSeek-V4-Pro-0813` |

### Key capabilities

These points come from the DeepSeek-V4-Pro-0813 model card, the V4-Pro GA announcement and DeepSeek's change log.

- **Agent work over the preview.** DeepSeek reports gains on every listed benchmark against the April preview: Terminal Bench 2.1 87.9 (preview 72.1), NL2Repo 61.5 (38.5) and Toolathlon-Verified 74.1 (55.9).
- **Security and automation.** It scores 83.3 on Cybergym (Fable-5: 83.1) and 31.8 on AutomationBench (Kimi K3: 30.8), the two benchmarks in DeepSeek's table where it ranks first.
- **Reasoning with tools.** HLE rises to 42.7 without tools and 60.0 with tools, from 37.7 and 48.2 in the preview.
- **Effort control.** DeepSeek describes the levels as "low for simple tasks", "high for daily Agent workflows" and "max for complex tasks".
- **Responses API.** The GA release added native OpenAI Responses API support, "optimized for Codex with one-click setup."

### When to use it

- Production coding agents and terminal workflows that need a fixed model version.
- Security analysis tasks of the kind measured by Cybergym.
- Long agent runs at `high` or `max` effort, where DeepSeek recommends allowing up to 384K output tokens.
- Codex or other Responses API clients pointed at DeepSeek V4 Pro.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="deepseek/deepseek-v4-pro-0813",
    messages=[{"role": "user", "content": "Write a bash script that finds the 10 largest files under the current directory and prints their sizes in MB."}],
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
| Structured output | Yes | `response_format: {"type": "json_schema", …}` returned valid JSON, but only when the prompt contains the word "json"; without it the request returns a 400 error. |
| Image input | No | Text-only model. |
| Reasoning | By default | A short logic puzzle used 604 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "In one sentence each, explain what an SQL injection is and the single most effective way to prevent it in application code." through Chat Completions, trimmed.

```json
{
  "id": "07506efa-fedc…",
  "object": "chat.completion",
  "model": "deepseek/deepseek-v4-pro-0813",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "SQL injection is a vulnerability that allows attackers to manipulate database queries by injecting malicious SQL code through unsanitized user input.  \nThe…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 290,
    "completion_tokens_details": {
      "reasoning_tokens": 227
    },
    "prompt_tokens": 28,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 318
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $1.32 |
| Output | $3.96 |
| Cached input (read) | $0.043956 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [DeepSeek V4 Pro](/models/deepseek/deepseek-v4-pro): the floating V4 Pro name, which currently serves these same weights
- [DeepSeek V4 Flash 0731](/models/deepseek/deepseek-v4-flash-0731): the matching GA release of the smaller V4 Flash
- [DeepSeek V4.1 Flash](/models/deepseek/deepseek-v4.1-flash): DeepSeek's newer architecture with image input and lower prices

---
Machine-readable: [`catalog/models/deepseek/deepseek-v4-pro-0813.json`](../../../catalog/models/deepseek/deepseek-v4-pro-0813.json) · Store page: https://www.sandbase.ai/model/deepseek/deepseek-v4-pro-0813
