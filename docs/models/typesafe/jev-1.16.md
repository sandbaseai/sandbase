# TypeSafe: Jev 1.16 API: pricing, parameters and code examples

`typesafe/jev-1.16` · LLM · TypeSafe · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.042 input / $0 output per 1M tokens · **Modes:** sync

Jev 1.16 is the latest version of Jev, TypeSafe AI's flagship System One model, which makes structured decisions for software instead of generating text. Given a state and typed questions, it returns a chosen option, a rubric score, the probability that a statement is true or a bounding box, with confidence estimates that code can threshold. Compared with Jev 1.14 it is better at checking numbers, following the instruction hierarchy against injected text, tracking details in long context and reading images. It is TypeSafe's first long-term support model, with a guaranteed 24-month lifespan.

## Pricing

- Input **$0.042** / output **$0** per 1M tokens (USD)

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "typesafe/jev-1.16", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='typesafe/jev-1.16', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "typesafe/jev-1.16", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "typesafe/jev-1.16", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `decisions`
---
Machine-readable: [`catalog/models/typesafe/jev-1.16.json`](../../../catalog/models/typesafe/jev-1.16.json) · Store page: https://www.sandbase.ai/model/typesafe/jev-1.16
