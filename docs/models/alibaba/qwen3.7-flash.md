# Qwen: Qwen3.7 Flash API: pricing, parameters and code examples

`alibaba/qwen3.7-flash` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 input / $0.13 output per 1M tokens · **Modes:** sync

Qwen3.7 Flash is the Flash tier of Alibaba's Qwen3.7 series, a native vision-language reasoning model that accepts text, images and video, released in July 2026. Alibaba describes it as an upgrade over Qwen3.6 Flash in multimodal understanding, object recognition, spatial perception and agent execution, with more stable search and multimodal coding agents. Choose it over Qwen3.7 Plus or Max when speed and high-volume throughput matter more than peak capability.

## Pricing

- Input **$0.03** / output **$0.13** per 1M tokens (USD)
- cache read multiplier: 0.2
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen3.7-flash", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen3.7-flash', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen3.7-flash", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen3.7-flash", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Qwen3.7-Flash is the Flash tier of Alibaba's Qwen3.7 native vision-language series, released on Model Studio on July 21, 2026. Model Studio says it "comprehensively enhance[s] multimodal understanding and Agent execution capabilities compared to 3.6-Flash", with better object recognition, real-world perception and spatial intelligence. Alibaba also reports more stable search and code-interpreter agents and "a smoother vibe coding experience."

### Model specs

| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Released | July 21, 2026 (snapshot `qwen3.7-flash-2026-07-15`) |
| Input | Text, images, video |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Thinking | Thinking mode; chain of thought up to 131,072 tokens |
| Vendor model ID | `qwen3.7-flash` |

### Key capabilities

These points come from the Model Studio model page and release notes.

- **Better multimodal foundations than Qwen3.6-Flash.** Alibaba cites "strengthened foundational multimodal abilities, enhanced object recognition, improved real-world perception and spatial intelligence."
- **More stable multimodal agents.** Model Studio says Search Agent and CI Agent scenarios "have seen significant upgrades, with more stable end-to-end task execution."
- **Multimodal coding.** Alibaba reports optimized multimodal coding for vibe-coding workflows.
- **Tools at Flash cost.** Function calling, structured output, web search, prefix completion and caching are supported; batch inference is listed in China (Beijing).

### When to use it

- High-volume image and video understanding where speed and cost matter more than peak quality.
- Search agents and code-interpreter agents that need steady multi-step execution.
- Quick visual coding iterations from screenshots or sketches.
- For harder tasks, Qwen3.7-Plus is the next tier up in the same series.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="alibaba/qwen3.7-flash",
    messages=[{"role": "user", "content": "Describe what is on the shelf in this photo and count the items of each type."}],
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
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 415 reasoning tokens at `low` and 1,823 at `high`. |

### Example response

Real response to "In 2 sentences, explain why a photo taken at night looks grainy and one camera setting that reduces it." through Chat Completions, trimmed.

```json
{
  "id": "3b0ae74d-e15f…",
  "object": "chat.completion",
  "model": "alibaba/qwen3.7-flash",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Night photographs appear grainy because dim lighting forces the camera to raise its ISO, which amplifies both the captured light and the sensor’s random…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 1288,
    "completion_tokens_details": {
      "reasoning_tokens": 1223
    },
    "prompt_tokens": 33,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 1321
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.03 |
| Output | $0.13 |
| Cached input (read) | $0.006 |
| Cache write, 5-minute | $0.0375 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Qwen3.7 Plus](/models/alibaba/qwen3.7-plus): the stronger Qwen3.7 tier with GUI and mobile agent focus
- [Qwen3.7 Max](/models/alibaba/qwen3.7-max): the largest Qwen3.7 model
- [Qwen3.8 Omni Flash](/models/alibaba/qwen3.8-omni-flash): a Flash-class model that also takes audio

---
Machine-readable: [`catalog/models/alibaba/qwen3.7-flash.json`](../../../catalog/models/alibaba/qwen3.7-flash.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen3.7-flash
