# Google: Gemini Decision 2 API: pricing, parameters and code examples

`google/gemini-decision-2` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.1 input / $0 output per 1M tokens · **Modes:** sync

Gemini Decision 2 is Google's latest decision model for the Gemini Decisions API, with higher accuracy and lower latency than Gemini Decision 1 at the same price. It evaluates up to 1,000 typed questions against one shared input of text, images, audio, video or PDFs (up to 262,144 tokens) in a single pass and returns calibrated yes/no probabilities across the full 0 to 1 range, single choices with per-option probabilities, and rubric scores with spread-aware confidence, with zero output tokens.

## Pricing

- Input **$0.1** / output **$0** per 1M tokens (USD)

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-decision-2", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-decision-2', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-decision-2", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-decision-2", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `decisions`
---
Machine-readable: [`catalog/models/google/gemini-decision-2.json`](../../../catalog/models/google/gemini-decision-2.json) · Store page: https://www.sandbase.ai/model/google/gemini-decision-2
