# Z.ai: GLM 5.3 FlashX API: pricing, parameters and code examples

`z-ai/glm-5.3-flashx` · LLM · Z-Ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.37 input / $1.25 output per 1M tokens · **Modes:** sync

GLM-5.3-FlashX is the high-speed tier of Z.ai's GLM-5.3-Flash, documented together with Flash and delivering inference speeds of up to 200 tokens per second. It shares Flash's native multimodal design and hybrid sparse-plus-linear attention, with image, video and file input, always-on reasoning, tool calling and structured output. Pick it over standard Flash for latency-sensitive coding agents, GUI and browser tasks, and interactive chat.

## Pricing

- Input **$0.37** / output **$1.25** per 1M tokens (USD)
- cache read multiplier: 0.2432

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "z-ai/glm-5.3-flashx", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='z-ai/glm-5.3-flashx', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "z-ai/glm-5.3-flashx", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "z-ai/glm-5.3-flashx", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GLM-5.3-FlashX is the high-speed serving tier of Z.ai's GLM-5.3-Flash, documented on the same API page as Flash. Z.ai describes it as delivering "inference speeds of 200 tokens/s" while keeping Flash's native multimodal input, always-on reasoning and 1M-token context. It runs the same 320B-parameter, 18B-active mixture-of-experts model as Flash, so capability claims for Flash apply to it.

### Model specs

| Spec | Value |
|---|---|
| Developer | Z.ai |
| Parameters / architecture | Same model as GLM-5.3-Flash: 320B total, 18B active mixture of experts with hybrid linear plus sparse attention |
| Input | Text, images, video, files |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |
| Thinking | Always on (`thinking.type` accepts only `enabled`); Z.ai recommends `reasoning_effort: max` |
| Vendor model ID | `glm-5.3-flashx` |

### Key capabilities

These points come from Z.ai's GLM-5.3-Flash and FlashX API docs, pricing page and the GLM-5.3-Flash announcement.

- **Speed is the difference.** Z.ai lists FlashX at up to 200 tokens per second. It gives no separate speed figure for standard Flash.
- **Higher price than Flash.** Z.ai's pricing page lists FlashX at a higher per-token rate than Flash for input, cached input and output.
- **Same multimodal model.** Image, video and file input, function calling, context caching and JSON output are documented the same way as for Flash, including `image_url` parts with a URL or Base64 data URL.
- **Not on the Coding Plan yet.** Z.ai's docs say FlashX "is not yet available on the plan", while Flash is included.

### When to use it

- Latency-sensitive coding agents where token throughput matters more than per-token cost.
- Interactive GUI and browser tasks that iterate on screenshots in a loop.
- Interactive chat over images and documents.
- For batch or cost-sensitive work, standard GLM-5.3-Flash runs the same model at a lower price.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="z-ai/glm-5.3-flashx",
    messages=[{"role": "user", "content": "Write a short JavaScript function that debounces a search box input by 300 ms."}],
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
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | Yes | Off at `reasoning_effort: "low"`; at `high` a short logic puzzle used 4 reasoning tokens. |

### Example response

Real response to "Give a one-line JavaScript expression that returns the number of words in a string s." through Chat Completions, trimmed.

```json
{
  "id": "5461ffd4-e537…",
  "object": "chat.completion",
  "model": "z-ai/glm-5.3-flashx",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "```javascript\ns.split(/\\s+/).filter(Boolean).length\n```\n\nThis splits the string on any run of whitespace (spaces, tabs, newlines) and filters out empty strings…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 387,
    "completion_tokens_details": {
      "reasoning_tokens": 293
    },
    "prompt_tokens": 29,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 416
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.37 |
| Output | $1.25 |
| Cached input (read) | $0.089984 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GLM 5.3 Flash](/models/z-ai/glm-5.3-flash): same model at a lower price without the 200 tokens per second speed tier
- [GLM 5.3](/models/z-ai/glm-5.3): text-only flagship for harder coding and security tasks

---
Machine-readable: [`catalog/models/z-ai/glm-5.3-flashx.json`](../../../catalog/models/z-ai/glm-5.3-flashx.json) · Store page: https://www.sandbase.ai/model/z-ai/glm-5.3-flashx
