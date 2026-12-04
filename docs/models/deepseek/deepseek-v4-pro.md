# DeepSeek: DeepSeek V4 Pro API: pricing, parameters and code examples

`deepseek/deepseek-v4-pro` · LLM · DeepSeek · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.32 input / $3.96 output per 1M tokens · **Modes:** sync

DeepSeek V4 Pro is the large tier of DeepSeek's V4 family, a 1.6T-parameter mixture-of-experts model with 49B active parameters, introduced as an open-weight preview in April 2026 with a 1M-token context. It combines token-wise compression with DeepSeek Sparse Attention and supports thinking and non-thinking modes, aimed at agentic coding, advanced reasoning and knowledge-heavy work. On DeepSeek's API this name now serves the August 2026 GA revision; use the 0813 entry to pin that version.

## Pricing

- Input **$1.32** / output **$3.96** per 1M tokens (USD)
- cache read multiplier: 0.0333

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deepseek/deepseek-v4-pro", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='deepseek/deepseek-v4-pro', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "deepseek/deepseek-v4-pro", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "deepseek/deepseek-v4-pro", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `reasoning`, `structured_output`, `function_calling`
## Details

DeepSeek V4 Pro is the large model in DeepSeek's V4 family, a 1.6T-parameter mixture-of-experts model with 49B active parameters, first released as an open-weight preview on April 24, 2026 alongside V4 Flash. DeepSeek positioned the preview with "Performance rivaling the world's top closed-source models" and opened the launch with "Welcome to the era of cost-effective 1M context length." On DeepSeek's API the `deepseek-v4-pro` ID now serves the August 13, 2026 GA revision, DeepSeek-V4-Pro-0813.

### Model specs

| Spec | Value |
|---|---|
| Developer | DeepSeek |
| Released | April 24, 2026 (preview); GA revision August 13, 2026 |
| Parameters / architecture | Mixture-of-experts, 1.6T total, 49B active; hybrid Compressed Sparse Attention and Heavily Compressed Attention, Manifold-Constrained Hyper-Connections |
| Input | Text |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 384,000 tokens per request (`max_tokens`) |
| Thinking | Thinking and non-thinking modes, thinking on by default; the preview offered Non-think, Think High and Think Max, and the GA revision uses `reasoning_effort` `low`, `high` and `max` |
| License | MIT (code and weights) |
| Vendor model ID | `deepseek-v4-pro` |

### Key capabilities

These points come from DeepSeek's V4 preview announcement, the DeepSeek-V4-Pro model card, the V4-Pro GA announcement and DeepSeek's change log.

- **Cheaper long context.** DeepSeek says that at 1M tokens V4 Pro needs "only 27% of single-token inference FLOPs and 10% of KV cache" compared with DeepSeek-V3.2, thanks to its hybrid compressed and sparse attention.
- **Coding and competitive programming.** The preview model card reports 93.5 on LiveCodeBench, a 3206 Codeforces rating and 80.6 on SWE Verified in Think Max mode (Opus-4.6: 80.8).
- **Knowledge.** DeepSeek says the preview "Leads all current open models, trailing only Gemini-3.1-Pro" on world knowledge; it scores 57.9 on SimpleQA-Verified (Gemini-3.1-Pro: 75.6).
- **Agent upgrade in the GA revision.** The August 2026 GA release brought "Major Agent upgrades with strong production gains", with Terminal Bench 2.1 rising from 72.1 in the preview to 87.9 and DeepSWE from 12.8 to 62.7.
- **API formats.** It is served on OpenAI Chat Completions and Anthropic-format endpoints, and since the GA release also natively on the OpenAI Responses API, with a setup script for Codex.

### When to use it

- Agentic coding and software engineering tasks where DeepSeek reports its strongest results.
- Reasoning-heavy math, STEM and programming problems, using `max` effort for the hardest cases.
- Knowledge-heavy questions where the larger model clearly beats V4 Flash, for example SimpleQA-Verified 57.9 versus 34.1.
- Use `low` effort for simple tasks and `high` for everyday agent workflows, as DeepSeek recommends.
- To keep requests fixed to the August 2026 GA weights, use the DeepSeek V4 Pro 0813 entry instead.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="deepseek/deepseek-v4-pro",
    messages=[{"role": "user", "content": "Plan the refactor of a 2,000-line Python module into three smaller modules and list the steps."}],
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
| Reasoning | By default | A short logic puzzle used 215 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "A Git repository's CI fails with 'ModuleNotFoundError: No module named app' only when tests run from the repo root. Give the two most likely causes in two sentences." through Chat Completions, trimmed.

```json
{
  "id": "645167b9-344c…",
  "object": "chat.completion",
  "model": "deepseek/deepseek-v4-pro",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "1. The `app` package is located inside a subdirectory (e.g., `src/`) that is not added to `sys.path` when tests run from the repo root, so `import app` fails…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 1195,
    "completion_tokens_details": {
      "reasoning_tokens": 1082
    },
    "prompt_tokens": 40,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 1235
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

- [DeepSeek V4 Pro 0813](/models/deepseek/deepseek-v4-pro-0813): the pinned August 2026 GA weights that this name currently serves
- [DeepSeek V4 Flash](/models/deepseek/deepseek-v4-flash): the smaller V4 sibling, 284B total and 13B active, cheaper and faster
- [DeepSeek V4.1 Flash](/models/deepseek/deepseek-v4.1-flash): DeepSeek's newer architecture, which DeepSeek says beats V4 Pro on its benchmarks and adds image input

---
Machine-readable: [`catalog/models/deepseek/deepseek-v4-pro.json`](../../../catalog/models/deepseek/deepseek-v4-pro.json) · Store page: https://www.sandbase.ai/model/deepseek/deepseek-v4-pro
