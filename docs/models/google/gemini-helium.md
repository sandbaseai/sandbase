# Google: Gemini Helium API: pricing, parameters and code examples

`google/gemini-helium` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.5 input / $7.5 output per 1M tokens · **Modes:** sync

Gemini Helium is Google's high-efficiency Gemini model and the successor to Gemini 4 Hydrogen, released on December 18, 2026. It accepts text, image, video, audio and PDF input with a 1M-token context window and generates text. It supports adjustable reasoning effort, function calling, structured output and Google Search grounding, for high-throughput agentic workflows, coding and routing at low cost and latency.

## Pricing

- Input **$1.5** / output **$7.5** per 1M tokens (USD)
- cache read multiplier: 0.05

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-helium", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-helium', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-helium", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-helium", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `audio_input`, `reasoning`, `structured_output`, `function_calling`
---
Machine-readable: [`catalog/models/google/gemini-helium.json`](../../../catalog/models/google/gemini-helium.json) · Store page: https://www.sandbase.ai/model/google/gemini-helium
