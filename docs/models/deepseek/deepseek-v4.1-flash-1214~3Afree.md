# DeepSeek: DeepSeek V4.1 Flash 1214 (free) API: pricing, parameters and code examples

`deepseek/deepseek-v4.1-flash-1214:free` · LLM · DeepSeek · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0 input / $0 output per 1M tokens · **Modes:** sync

DeepSeek V4.1 Flash 1214 is the December 14, 2026 checkpoint of DeepSeek V4.1 Flash, keeping the same 552B-parameter mixture-of-experts Causal Encoder-Decoder architecture and native visual understanding. It is tuned for coding agents and computer use: it can call independent tools in parallel within one turn, and DeepSeek reports large gains over the October 1017 checkpoint on agentic benchmarks such as Terminal-Bench. Use this model to pin the 1214 version.

## Pricing

- Input **$0** / output **$0** per 1M tokens (USD)

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deepseek/deepseek-v4.1-flash-1214:free", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='deepseek/deepseek-v4.1-flash-1214:free', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "deepseek/deepseek-v4.1-flash-1214:free", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "deepseek/deepseek-v4.1-flash-1214:free", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
---
Machine-readable: [`catalog/models/deepseek/deepseek-v4.1-flash-1214~3Afree.json`](../../../catalog/models/deepseek/deepseek-v4.1-flash-1214~3Afree.json) · Store page: https://www.sandbase.ai/models/deepseek/deepseek-v4.1-flash-1214-free
