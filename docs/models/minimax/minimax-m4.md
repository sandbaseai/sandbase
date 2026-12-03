# MiniMax: MiniMax M4 API: pricing, parameters and code examples

`minimax/minimax-m4` · LLM · Minimax · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.8 input / $3.1 output per 1M tokens · **Modes:** sync

MiniMax M4 is the latest generation of MiniMax models. It accepts text, image and video input, always reasons before answering with adjustable reasoning depth, supports function calling and JSON output, and handles up to a 1M-token context.

## Pricing

- Input **$0.8** / output **$3.1** per 1M tokens (USD)
- cache read multiplier: 0.0625

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "minimax/minimax-m4", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='minimax/minimax-m4', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "minimax/minimax-m4", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "minimax/minimax-m4", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
---
Machine-readable: [`catalog/models/minimax/minimax-m4.json`](../../../catalog/models/minimax/minimax-m4.json) · Store page: https://www.sandbase.ai/model/minimax/minimax-m4
