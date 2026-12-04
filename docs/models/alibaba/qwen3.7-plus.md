# Qwen: Qwen3.7 Plus API: pricing, parameters and code examples

`alibaba/qwen3.7-plus` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.4 input / $1.6 output per 1M tokens · **Modes:** sync

Qwen3.7 Plus is the balanced Plus tier of Alibaba's Qwen3.7 series, a reasoning model with text and image input released in June 2026. Alibaba highlights its multimodal hybrid agent abilities: perceiving real-world scenes, reading screens and operating GUIs, generating code from visual references and navigating mobile apps end to end, alongside coding, tool use and productivity work. Model Studio recommends it as its default for general and coding workloads, with Qwen3.8 Max for harder reasoning.

## Pricing

- Input **$0.4** / output **$1.6** per 1M tokens (USD)
- cache read multiplier: 0.2
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen3.7-plus", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen3.7-plus', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen3.7-plus", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen3.7-plus", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Qwen3.7-Plus is the cost-effective Plus tier of Alibaba's Qwen3.7 series, released on Model Studio on June 1, 2026. Model Studio says it keeps its strong text skills while "delivering a comprehensive upgrade to its vision-language abilities", and highlights "multi-modal interactive hybrid agent capabilities": perceiving real scenes, reading screens and operating GUIs, generating code from visual references and navigating mobile apps. Model Studio names it the place to start when balancing capability and cost.

### Model specs

| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Released | June 1, 2026 (snapshot `qwen3.7-plus-2026-05-26`) |
| Input | Text, images, video |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Thinking | Thinking mode; chain of thought up to 262,144 tokens |
| Vendor model ID | `qwen3.7-plus` (equivalent to `qwen3.7-plus-2026-05-26`) |

### Key capabilities

These points come from the Model Studio model page, release notes and model guide, and the Qwen3.8-27B card's comparison table.

- **GUI and mobile agents.** Alibaba says it can "read screens and interact with GUIs" and "perform end-to-end navigation within mobile apps." The Qwen3.8-27B card lists it at 73.3 on OSWorld-Verified and 81.0 on AndroidWorld.
- **Code from visual references.** Model Studio highlights generating code from screenshots or designs alongside regular coding and tool use.
- **Coding.** The same comparison table reports 57.6 on SWE-bench Pro and 89.6 on LiveCodeBench v6.
- **Documents and real-world images.** 91.4 on OmniDocBench 1.5 and 86.9 on RealWorldQA, per the Qwen3.8-27B card.
- **Full tool support.** Function calling, structured output, web search, prefix completion, caching and batch inference are listed.

### When to use it

- General and coding workloads where Model Studio recommends `qwen3.7-plus` as the starting point for capability versus cost.
- Agents that operate desktop GUIs or mobile apps from screenshots.
- Turning UI mockups or screenshots into front-end code.
- For harder reasoning, Model Studio points to `qwen4-max`.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="alibaba/qwen3.7-plus",
    messages=[{"role": "user", "content": "Here is a screenshot of a login form. Write the HTML and CSS to reproduce it."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `presence_penalty` and `seed`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 507 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "A mobile app's checkout has 5 screens and users drop off at 10% per screen. In 2 sentences, give the share of users who finish and the screen count needed to keep it above 70%." through Chat Completions, trimmed.

```json
{
  "id": "1da1b98b-7758…",
  "object": "chat.completion",
  "model": "alibaba/qwen3.7-plus",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "With a compounding 10% drop-off per screen, only 59.05% of users currently finish the 5-screen checkout. To keep the completion rate above 70%, the checkout…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 2327,
    "completion_tokens_details": {
      "reasoning_tokens": 2270
    },
    "prompt_tokens": 56,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 2383
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.40 |
| Output | $1.60 |
| Cached input (read) | $0.08 |
| Cache write, 5-minute | $0.50 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Qwen3.7 Max](/models/alibaba/qwen3.7-max): the larger Qwen3.7 model, text-only on this ID
- [Qwen3.7 Flash](/models/alibaba/qwen3.7-flash): the faster, cheaper Qwen3.7 tier
- [Qwen3.6 Plus](/models/alibaba/qwen3.6-plus): the previous Plus model

---
Machine-readable: [`catalog/models/alibaba/qwen3.7-plus.json`](../../../catalog/models/alibaba/qwen3.7-plus.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen3.7-plus
