# Z.ai: GLM 5.3 API: pricing, parameters and code examples

`z-ai/glm-5.3` · LLM · Z-Ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.4 input / $4.4 output per 1M tokens · **Modes:** sync

GLM-5.3 is Z.ai's flagship text model for complex software engineering and long-horizon agent work, built on the same base model as GLM-5.2 with all gains coming from expanded post-training. Z.ai highlights stronger agentic coding, terminal operation, and vulnerability discovery and exploitation analysis for security work. It always runs with reasoning enabled at selectable effort levels and accepts text only; choose GLM-5.3-Flash for image input or lighter, faster serving.

## Pricing

- Input **$1.4** / output **$4.4** per 1M tokens (USD)
- cache read multiplier: 0.1857

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "z-ai/glm-5.3", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='z-ai/glm-5.3', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "z-ai/glm-5.3", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "z-ai/glm-5.3", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `reasoning`, `structured_output`, `function_calling`
## Details

GLM-5.3 is Z.ai's text-only flagship for coding and long-horizon agent work, announced on August 14, 2026 and listed in Z.ai's API release notes on August 18, 2026. It uses the same base model as GLM-5.2, and Z.ai says "every gain comes from post-training." Z.ai calls it "the most capable open-weights model for coding" and highlights cyber capability that emerged as post-training scaled.

### Model specs

| Spec | Value |
|---|---|
| Developer | Z.ai |
| Released | August 18, 2026 (API); announced August 14, 2026 |
| Parameters / architecture | Same base model as GLM-5.2 (mixture of experts with DeepSeek Sparse Attention); changes come from post-training only |
| Input | Text |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |
| Thinking | Always on; `reasoning_effort` `low`, `high` or `max` (default `max`). `thinking.type: disabled` is no longer supported |
| License | Open weights under a custom GLM-5.3 license |
| Vendor model ID | `glm-5.3` |

### Key capabilities

These points come from Z.ai's GLM-5.3 announcement, API docs and Hugging Face model card.

- **Coding.** Z.ai reports a 50% improvement over GLM-5.2 on its in-house Z.ai Code Bench, 28.3 on Terminal Bench 3.0 (GLM-5.2: 4.6) and 66.9 on DeepSWE v1.1 (GLM-5.2: 46.2).
- **Emergent cyber capability.** Z.ai says cyber skill "developed faster than we expected." It reports 84.5 on CyberGym for vulnerability discovery (GLM-5.2: 77.2) and 54.4 on ExploitBench (GLM-5.2: 24.4), with the largest gains further up the exploitation chain.
- **Agent and knowledge work.** Z.ai reports 48.2 on AutomationBench v1.0.6 (GLM-5.2: 26.2) and 1769 on GDPval-AA v2 (GLM-5.2: 1508).
- **Reasoning cannot be turned off.** Unlike GLM-5.2, requests with `thinking.type: disabled` fail; Z.ai says to switch to `enabled` with `reasoning_effort: low` before changing the model ID.

### When to use it

- Complex software engineering and long-horizon coding agents, with `reasoning_effort: max` as Z.ai recommends for coding.
- Terminal operation tasks in agent harnesses such as Claude Code or OpenCode.
- Vulnerability discovery and exploitation analysis in authorized security work.
- For image or video input, or lower cost and faster serving, Z.ai points to GLM-5.3-Flash; GLM-5.4 is the newer flagship.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="z-ai/glm-5.3",
    messages=[{"role": "user", "content": "This shell script fails with 'unbound variable' under set -u when no argument is passed: NAME=$1; echo \"Hello $NAME\". Fix it."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p` and `top_k`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | No | `response_format` with a JSON schema was accepted but ignored; the model answered in prose. Describe the JSON in the prompt instead. |
| Image input | No | Text-only model. |
| Reasoning | By default | A short logic puzzle used 0 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "A C function copies user input with strcpy(buf, input) into char buf[16]. Name the vulnerability class and give a one-line safe replacement." through Chat Completions, trimmed.

```json
{
  "id": "6dfa333e-b6ff…",
  "object": "chat.completion",
  "model": "z-ai/glm-5.3",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "**Vulnerability class:** Stack-based buffer overflow (CWE-120/121) — `strcpy` performs no bounds checking, so input longer than 15 characters overwrites…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 699,
    "completion_tokens_details": {
      "reasoning_tokens": 583
    },
    "prompt_tokens": 42,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 741
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $1.40 |
| Output | $4.40 |
| Cached input (read) | $0.25998 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GLM 5.2](/models/z-ai/glm-5.2): same base model before GLM-5.3's expanded post-training; can disable thinking
- [GLM 5.4](/models/z-ai/glm-5.4): newer flagship with a Loop Transformer and image, video and file input
- [GLM 5.3 Flash](/models/z-ai/glm-5.3-flash): smaller multimodal sibling at a fraction of the price

---
Machine-readable: [`catalog/models/z-ai/glm-5.3.json`](../../../catalog/models/z-ai/glm-5.3.json) · Store page: https://www.sandbase.ai/model/z-ai/glm-5.3
