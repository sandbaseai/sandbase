# Qwen: Qwen3.6 27B API: pricing, parameters and code examples

`alibaba/qwen3.6-27b` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.45 input / $2.7 output per 1M tokens · **Modes:** sync

Qwen3.6 27B is an open-weight dense 27-billion-parameter vision-language model in Alibaba's Qwen3.6 family, released in April 2026 with thinking and non-thinking modes. Qwen positions it for agentic coding, including front-end workflows and repository-level reasoning, plus STEM reasoning, spatial understanding, object localization, document OCR and video understanding. Its dense design is simple to deploy, and it can retain reasoning context across turns for iterative development.

## Pricing

- Input **$0.45** / output **$2.7** per 1M tokens (USD)

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen3.6-27b", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen3.6-27b', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen3.6-27b", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen3.6-27b", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Qwen3.6-27B is a 27-billion-parameter dense vision-language model in Alibaba's Qwen3.6 open-weight family, released in April 2026 under Apache 2.0. Qwen says Qwen3.6 "prioritizes stability and real-world utility" for "a more intuitive, responsive, and genuinely productive coding experience", with gains in agentic coding for front-end workflows and repository-level reasoning. It added an option to keep reasoning context from earlier turns.

### Model specs

| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Released | April 22, 2026 (Model Studio) |
| Status | Superseded by Qwen3.8-27B on Hugging Face |
| Parameters / architecture | 27B dense; 64 layers mixing Gated DeltaNet linear attention and Gated Attention, with a vision encoder |
| Input | Text, images, video |
| Output | Text |
| Context window | 262,144 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |
| Thinking | Thinking by default; non-thinking mode available; thinking preservation across turns |
| License | Apache 2.0 (open weights) |
| Vendor model ID | `qwen3.6-27b` |

### Key capabilities

These points come from the Qwen3.6-27B Hugging Face model card and its Model Studio page.

- **Agentic coding.** The card reports 77.2 on SWE-bench Verified (Qwen3.5-27B: 75.0) and 59.3 on Terminal-Bench 2.0, equal to Claude 4.5 Opus.
- **Skills and front-end work.** 48.2 on SkillsBench, above Claude 4.5 Opus (45.3), and 1487 on Qwen's internal QwenWebBench front-end benchmark.
- **STEM reasoning.** 87.8 on GPQA Diamond and 94.1 on AIME26.
- **Vision.** Model Studio cites advances in spatial intelligence, object localization and detection; the card lists 70.3 on AndroidWorld and 87.7 on VideoMME with subtitles.
- **Thinking preservation.** Qwen says retaining reasoning from earlier messages streamlines iterative development.

### When to use it

- Self-hosted coding agents that need a simple dense model.
- Repository-level code changes and front-end work over several turns.
- Document OCR, object localization and video understanding in a mid-size open model.
- For newer results at the same size, Qwen points to Qwen3.8-27B as the new version.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="alibaba/qwen3.6-27b",
    messages=[{"role": "user", "content": "This React component re-renders on every keystroke. Find the cause and fix it."}],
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
| Structured output | No | `response_format` with a JSON schema was accepted but ignored; the model answered in prose. Describe the JSON in the prompt instead. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 866 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "A function returns the second-largest number in a list but fails on [5, 5, 3]. In 2 sentences, name the bug and the one-line fix." through Chat Completions, trimmed.

```json
{
  "id": "dc26eb5f-4b4a…",
  "object": "chat.completion",
  "model": "alibaba/qwen3.6-27b",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "The bug is that the function likely filters out duplicates (e.g., using `set()` or a strict inequality check like `x < max(arr)`), causing it to return `3`…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 1923,
    "completion_tokens_details": {
      "reasoning_tokens": 1860
    },
    "prompt_tokens": 46,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 1969
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.45 |
| Output | $2.70 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Qwen3.8 27B](/models/alibaba/qwen3.8-27b): the newer 27B dense model with higher coding and office scores
- [Qwen3.6 Plus](/models/alibaba/qwen3.6-plus): the hosted Plus model of the same generation with a 1M context
- [Qwen3.5-35B-A3B](/models/alibaba/qwen3.5-35b-a3b): a Qwen3.5 MoE open model with 3B active parameters

---
Machine-readable: [`catalog/models/alibaba/qwen3.6-27b.json`](../../../catalog/models/alibaba/qwen3.6-27b.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen3.6-27b
