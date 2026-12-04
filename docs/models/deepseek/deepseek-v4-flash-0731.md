# DeepSeek: DeepSeek V4 Flash 0731 API: pricing, parameters and code examples

`deepseek/deepseek-v4-flash-0731` · LLM · DeepSeek · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.3 input / $1.2 output per 1M tokens · **Modes:** sync

DeepSeek V4 Flash 0731 is a sparse mixture-of-experts model from DeepSeek, with 13B active parameters out of 284B total. This re-post-trained revision is suited for coding, reasoning, and agent workflows.

## Pricing

- Input **$0.3** / output **$1.2** per 1M tokens (USD)
- cache read multiplier: 0.02

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deepseek/deepseek-v4-flash-0731", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='deepseek/deepseek-v4-flash-0731', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "deepseek/deepseek-v4-flash-0731", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "deepseek/deepseek-v4-flash-0731", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `reasoning`, `structured_output`, `function_calling`
## Details

DeepSeek V4 Flash 0731 is the official release of DeepSeek V4 Flash, published on July 31, 2026 with the same architecture and size as the April preview, which DeepSeek says "was only re-post-trained." DeepSeek reports that it "outperforms DeepSeek-V4-Pro (Preview) on benchmarks listed below despite its far smaller activated parameter count." The open-weight checkpoint also carries a DSpark speculative decoding module.

### Model specs

| Spec | Value |
|---|---|
| Developer | DeepSeek |
| Released | July 31, 2026 |
| Status | Retired on DeepSeek's API on September 10, 2026; `deepseek-v4-flash` temporarily routes to V4.1 Flash |
| Parameters / architecture | Same mixture-of-experts architecture as the V4 Flash preview (284B total, 13B active), re-post-trained, with a DSpark speculative decoding module in the checkpoint |
| Input | Text |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 384,000 tokens per request (`max_tokens`) |
| Thinking | `reasoning_effort` `low`, `high` and `max` |
| License | MIT (code and weights) |
| Vendor model ID | `deepseek-v4-flash` on DeepSeek's API; open weights `deepseek-ai/DeepSeek-V4-Flash-0731` |

### Key capabilities

These points come from the DeepSeek-V4-Flash-0731 model card and DeepSeek's change log.

- **Agentic coding.** DeepSWE rises to 54.4 from 7.3 in the Flash preview, and Terminal Bench 2.1 reaches 82.7 (Flash preview: 61.8, Opus-4.8: 85.0).
- **Beats the Pro preview.** It scores above V4 Pro Preview on every listed benchmark, for example NL2Repo 54.2 versus 38.5 and Cybergym 76.7 versus 52.7.
- **Tool use.** Toolathlon-Verified reaches 70.3 (GLM-5.2: 59.9, Opus-4.8: 76.2).
- **Responses API.** DeepSeek added Responses API and Codex support with this release.

### When to use it

- Coding agents and tool-calling workflows that should stay on the July 2026 V4 Flash weights.
- Cost-sensitive agent work where V4 Pro Preview would otherwise be the choice.
- For new work, DeepSeek's current Flash model is V4.1 Flash.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="deepseek/deepseek-v4-flash-0731",
    messages=[{"role": "user", "content": "Write a Python function that retries an HTTP GET up to three times with exponential backoff."}],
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
| Image input | No | Text-only model. |
| Reasoning | By default | A short logic puzzle used 101 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "Name the Git command that undoes the last commit but keeps its changes staged, and explain it in one sentence." through Chat Completions, trimmed.

```json
{
  "id": "8e4558d3-c2f9…",
  "object": "chat.completion",
  "model": "deepseek/deepseek-v4-flash-0731",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "The command is `git reset --soft HEAD~1`, which moves the HEAD back one commit while keeping that commit's changes staged in the index."
      }
    }
  ],
  "usage": {
    "completion_tokens": 183,
    "completion_tokens_details": {
      "reasoning_tokens": 151
    },
    "prompt_tokens": 57,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 240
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

- [DeepSeek V4 Flash](/models/deepseek/deepseek-v4-flash): the April 2026 preview with the same architecture before re-post-training
- [DeepSeek V4 Pro 0813](/models/deepseek/deepseek-v4-pro-0813): the matching GA release of the larger V4 Pro
- [DeepSeek V4 Flash Vision Exp (Experimental)](/models/deepseek/deepseek-v4-flash-vision-exp): built on V4 Flash with image input added

---
Machine-readable: [`catalog/models/deepseek/deepseek-v4-flash-0731.json`](../../../catalog/models/deepseek/deepseek-v4-flash-0731.json) · Store page: https://www.sandbase.ai/model/deepseek/deepseek-v4-flash-0731
