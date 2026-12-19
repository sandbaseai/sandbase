# Google: Gemini Decision 1 API: pricing, parameters and code examples

`google/gemini-decision-1` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.1 input / $0 output per 1M tokens · **Modes:** sync

Gemini Decision 1 is Google's decision model behind the Gemini Decisions API, released on November 11, 2026. Instead of generating text, it evaluates up to 1,000 typed questions against one shared input of text, images, audio, video or PDFs and returns calibrated yes/no probabilities, single choices and rubric scores in one pass, with zero output tokens. It suits classification, routing, policy checks and grading.

## Pricing

- Input **$0.1** / output **$0** per 1M tokens (USD)

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-decision-1", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-decision-1', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-decision-1", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-decision-1", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `decisions`
---
Machine-readable: [`catalog/models/google/gemini-decision-1.json`](../../../catalog/models/google/gemini-decision-1.json) · Store page: https://www.sandbase.ai/model/google/gemini-decision-1
