# DeepSeek: DeepSeek Chat API: pricing, parameters and code examples

`deepseek/deepseek-chat` · LLM · DeepSeek · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.3 input / $1.2 output per 1M tokens · **Modes:** sync

DeepSeek Chat is the non-thinking mode of DeepSeek's current Flash model, matching DeepSeek's own `deepseek-chat` API alias. On SandBase it is served by DeepSeek V4.1 Flash with reasoning turned off, so it answers directly without reasoning tokens. It reads text and images, supports tool calling and structured output, and has a 1M-token context window.

## Pricing

- Input **$0.3** / output **$1.2** per 1M tokens (USD)
- cache read multiplier: 0.02

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deepseek/deepseek-chat", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='deepseek/deepseek-chat', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "deepseek/deepseek-chat", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "deepseek/deepseek-chat", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `structured_output`, `function_calling`
## Details

DeepSeek Chat is the non-thinking mode of DeepSeek's current Flash model, the same thing DeepSeek's own API serves under `deepseek-chat`. On SandBase this ID runs DeepSeek V4.1 Flash with reasoning turned off: it answers directly, without reasoning tokens. It reads text and images and has a 1M-token context window.

Until December 2026 this ID served DeepSeek V3 (December 2024). For V4.1 Flash with reasoning on by default, use [DeepSeek V4.1 Flash](/models/deepseek/deepseek-v4.1-flash).

### When to use it

- Chat and writing assistants that need fast, direct answers.
- Code generation and explanation where reasoning traces are not needed.
- Tool-calling and JSON-output steps in a pipeline.
- Screenshots and diagrams combined with text in one request.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="deepseek/deepseek-chat",
    messages=[{"role": "user", "content": "Explain what an API gateway does."}],
    max_tokens=512,
)
print(resp.choices[0].message.content)
```

### What works on SandBase

Checked with real calls through SandBase on December 22, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | Off | `reasoning_tokens` is 0. Sending `thinking: {"type": "enabled"}` turns it on for that request. |

### Limits and parameters

- Context window: 1,048,576 tokens.
- Maximum output: 384,000 tokens per request (`max_tokens`).
- The request schema accepts `temperature`, `top_p`, `top_k`, `frequency_penalty`, `presence_penalty`, `seed` and `stop`.

### Example response

Real response to "In two sentences, explain what an API gateway does." through Chat Completions, trimmed.

```json
{
  "id": "43a3377b-96…",
  "object": "chat.completion",
  "model": "deepseek/deepseek-chat",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "An API gateway is a server that acts as the single entry point for all client requests to a backend system, routing each request to the appropriate mi…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 58,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 15,
    "total_tokens": 73
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.30 |
| Cached input | $0.006 |
| Output | $1.20 |

### Related models

- [DeepSeek V4.1 Flash](/models/deepseek/deepseek-v4.1-flash): the same model with reasoning on by default.
- [DeepSeek V4 Pro](/models/deepseek/deepseek-v4-pro): DeepSeek's larger V4 model.
- [DeepSeek V3.2](/models/deepseek/deepseek-v3.2): an earlier V3 release.

---
Machine-readable: [`catalog/models/deepseek/deepseek-chat.json`](../../../catalog/models/deepseek/deepseek-chat.json) · Store page: https://www.sandbase.ai/model/deepseek/deepseek-chat
