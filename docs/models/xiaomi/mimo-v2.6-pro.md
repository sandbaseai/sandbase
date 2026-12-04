# Xiaomi: MiMo-V2.6-Pro API: pricing, parameters and code examples

`xiaomi/mimo-v2.6-pro` · LLM · Xiaomi · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.435 input / $0.87 output per 1M tokens · **Modes:** sync

MiMo-V2.6-Pro is the flagship of Xiaomi's open-source MiMo-V2.6 series, a trillion-parameter, natively omni-modal reasoning model released in September 2026 that takes text, image, video and audio input. Xiaomi built it for complex projects, long-horizon agents, coding, office and design work, cybersecurity, computer operation and research, with a 1M-token context. Pick it over MiMo-V2.6-Flash when task difficulty matters more than speed and volume.

## Pricing

- Input **$0.435** / output **$0.87** per 1M tokens (USD)
- cache read multiplier: 0.0083

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xiaomi/mimo-v2.6-pro", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='xiaomi/mimo-v2.6-pro', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "xiaomi/mimo-v2.6-pro", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "xiaomi/mimo-v2.6-pro", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `audio_input`, `reasoning`, `structured_output`, `function_calling`
## Details

MiMo-V2.6-Pro is the flagship of Xiaomi's open-weight MiMo-V2.6 series, released and open-sourced on September 22, 2026 alongside MiMo-V2.6-Flash. Xiaomi calls it "our most capable model to date" and "Xiaomi MiMo's most powerful flagship reasoning model", a trillion-parameter omni-modal model "built for complex projects, long-horizon tasks, high-stakes work, cybersecurity, and research."

### Model specs

| Spec | Value |
|---|---|
| Developer | Xiaomi MiMo |
| Released | September 22, 2026 |
| Parameters / architecture | Sparse Mixture-of-Experts, 1.02T total and 42B active parameters; 384 routed experts with 8 active per token; 70 layers (60 sliding-window, 10 global attention) |
| Input | Text, images, video, audio |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |
| Thinking | Deep thinking; can be turned off with `thinking: {"type": "disabled"}` |
| License | MIT (open weights) |
| Vendor model ID | `mimo-v2.6-pro` (a faster `mimo-v2.6-pro-ultraspeed` mode is sold separately) |

### Key capabilities

These points come from Xiaomi's MiMo-V2.6 announcement, the MiMo-V2.6-Pro model page and the Hugging Face model card.

- **Top open-weight score at launch.** Xiaomi reports 46.32 on the Artificial Analysis Intelligence Index and calls it "the world's strongest open-source model today", ahead of Kimi K3 and Qwen3.8 Max.
- **Agentic coding.** The model card lists 71.9 on DeepSWE v1.1 (Claude Opus 5: 74.0) and 89.9 on Terminal Bench 2.1 (Claude Opus 5: 89.1).
- **Computer use and office automation.** 82.0 on OSWorld-Verified (Claude Opus 5: 83.4) and 53.1 on AutomationBench v1.0.6 (Claude Opus 5: 50.3).
- **Cybersecurity.** 94.0 on CyberGym and 66.3 on SEC Bench Pro, where MiMo-V2.6-Flash scores 47.5.
- **Omni-modal input.** Xiaomi describes "joint input and understanding of images, video, audio, and text", tuned "for multimodal, multi-agent, and multi-harness collaboration."

### When to use it

- Long-horizon coding agents and repository-scale engineering work.
- Computer operation and office workflows that span several tools.
- Security work such as vulnerability analysis and reproduction, where Xiaomi reports the largest lead over Flash.
- Research and design tasks that mix video, images, audio and text.
- For high-volume calls where cost matters more than peak quality, Xiaomi positions MiMo-V2.6-Flash as the better balance.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="xiaomi/mimo-v2.6-pro",
    messages=[{"role": "user", "content": "Plan the steps to add rate limiting to an Express API, then write the middleware."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `frequency_penalty`, `presence_penalty` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 57 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "A web server logs 'too many open files' after a few hours under steady load. Name the two most likely causes and the one command you would run first to confirm, in three short lines." through Chat Completions, trimmed.

```json
{
  "id": "e25272ef-648f…",
  "object": "chat.completion",
  "model": "xiaomi/mimo-v2.6-pro",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Cause 1 (limit): the process's nofile ceiling (`ulimit -n` / systemd `LimitNOFILE`, often inherited too low or set in the wrong unit) is below peak demand —…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 1491,
    "completion_tokens_details": {
      "reasoning_tokens": 1310
    },
    "prompt_tokens": 47,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 1538
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.435 |
| Output | $0.87 |
| Cached input (read) | $0.0036105 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [MiMo-V2.6-Flash](/models/xiaomi/mimo-v2.6-flash): the efficiency tier of the same series: 309B total and 15B active parameters, at a lower price
- [Kimi K3](/models/moonshotai/kimi-k3): the open-weight model Xiaomi names as the one MiMo-V2.6-Pro overtakes on the Artificial Analysis index
- [Qwen3.8 Max](/models/alibaba/qwen3.8-max): the other model Xiaomi compares against in its launch post

---
Machine-readable: [`catalog/models/xiaomi/mimo-v2.6-pro.json`](../../../catalog/models/xiaomi/mimo-v2.6-pro.json) · Store page: https://www.sandbase.ai/model/xiaomi/mimo-v2.6-pro
