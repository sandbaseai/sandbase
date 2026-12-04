# DeepSeek: DeepSeek V4 Flash Vision Exp (Experimental) API: pricing, parameters and code examples

`deepseek/deepseek-v4-flash-vision-exp` · LLM · DeepSeek · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.3 input / $1.2 output per 1M tokens · **Modes:** sync

DeepSeek V4 Flash Vision Exp is an experimental multimodal understanding model that accepts mixed text and image input and produces text output. It supports OpenAI-compatible image URL and base64 data URL content parts while retaining the text, reasoning, tool-calling, and JSON-output capabilities of DeepSeek V4 Flash.

## Pricing

- Input **$0.3** / output **$1.2** per 1M tokens (USD)
- cache read multiplier: 0.02

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deepseek/deepseek-v4-flash-vision-exp", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='deepseek/deepseek-v4-flash-vision-exp', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "deepseek/deepseek-v4-flash-vision-exp", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "deepseek/deepseek-v4-flash-vision-exp", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

DeepSeek V4 Flash Vision Exp is DeepSeek's "first experimental multimodal model in the DeepSeek-V4 family", released on August 21, 2026. It is V4 Flash with added visual modules and continued training, and DeepSeek says it "matches DeepSeek-V4-Flash on text capabilities" while its multimodal agent results are "close to Opus-4.8." DeepSeek retired it on its own API on September 10, 2026, when V4.1 Flash arrived with native visual understanding.

### Model specs

| Spec | Value |
|---|---|
| Developer | DeepSeek |
| Released | August 21, 2026 |
| Status | Experimental; retired on DeepSeek's API on September 10, 2026, and `deepseek-v4-flash-vision-exp` temporarily routes to V4.1 Flash |
| Parameters / architecture | V4 Flash mixture-of-experts with a vision encoder and aligner added; DSpark speculative decoding |
| Input | Text, images |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 384,000 tokens per request (`max_tokens`) |
| Thinking | Inherits V4 Flash reasoning; benchmarks were run at `max` effort |
| License | MIT |
| Vendor model ID | `deepseek-v4-flash-vision-exp` |

### Key capabilities

These points come from DeepSeek's V4-Flash-Vision-Exp announcement, its model card and DeepSeek's change log.

- **Images in agent loops.** DeepSeek says it "works smoothly across agent frameworks", combining visual understanding with tool use, and reports 27.3 on Agents' Last Exam (V4 Flash 0731: 25.2, Opus-4.8: 25.7).
- **Charts and visual reasoning.** It scores 64.3 on Chartography (Opus-4.8: 65.0) and 35.0 on ZeroBench Pass@5 (Opus-4.8: 34.0).
- **Text kept at V4 Flash level.** Text agent scores stay close to V4 Flash 0731, for example Terminal Bench 2.1 83.9 versus 82.7 and DeepSWE 59.3 versus 54.4.
- **Image input options.** Images can be sent as base64, as external URLs, or by `file_id` through DeepSeek's free Files API, on Chat Completions, Messages and Responses. Each image costs at most 384 tokens at V4 Flash rates.

### When to use it

- Agents that need to read screenshots, charts or other images alongside text instructions.
- Chart and document-image questions where a text-only V4 model cannot see the input.
- Experiments with DeepSeek multimodal input, given its experimental label.
- For production image work, DeepSeek's replacement is V4.1 Flash, which has native visual understanding.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="deepseek/deepseek-v4-flash-vision-exp",
    messages=[{"role": "user", "content": "Describe what this chart shows and name the month with the highest value."}],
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
| Reasoning | By default | A short logic puzzle used 62 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "Look at this image and state in one sentence what object is in the center and what color it is. (with an image attached)" through Chat Completions, trimmed.

```json
{
  "id": "dd3ee0e1-d7d6…",
  "object": "chat.completion",
  "model": "deepseek/deepseek-v4-flash-vision-exp",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "The object in the center is a black silhouette of a person running."
      }
    }
  ],
  "usage": {
    "completion_tokens": 487,
    "completion_tokens_details": {
      "reasoning_tokens": 472
    },
    "prompt_tokens": 284,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 771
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

- [DeepSeek V4 Flash 0731](/models/deepseek/deepseek-v4-flash-0731): the text-only V4 Flash release this model is built on
- [DeepSeek V4.1 Flash](/models/deepseek/deepseek-v4.1-flash): DeepSeek's successor with vision trained in from the start of pre-training
- [DeepSeek V4 Pro 0813](/models/deepseek/deepseek-v4-pro-0813): the larger V4 model, text only, for harder text agent tasks

---
Machine-readable: [`catalog/models/deepseek/deepseek-v4-flash-vision-exp.json`](../../../catalog/models/deepseek/deepseek-v4-flash-vision-exp.json) · Store page: https://www.sandbase.ai/model/deepseek/deepseek-v4-flash-vision-exp
