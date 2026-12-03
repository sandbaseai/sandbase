# Meta: Llama Guard 4 12B API: pricing, parameters and code examples

`meta/llama-guard-4-12b` · LLM · Meta · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.18 input / $0.18 output per 1M tokens · **Modes:** sync

Llama Guard 4 is a Llama 4 Scout-derived multimodal pretrained model, fine-tuned for content safety classification. Similar to previous versions, it can be used to classify content in both LLM...

## Pricing

- Input **$0.18** / output **$0.18** per 1M tokens (USD)

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meta/llama-guard-4-12b", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='meta/llama-guard-4-12b', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "meta/llama-guard-4-12b", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "meta/llama-guard-4-12b", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`
---
Machine-readable: [`catalog/models/meta/llama-guard-4-12b.json`](../../../catalog/models/meta/llama-guard-4-12b.json) · Store page: https://www.sandbase.ai/model/meta/llama-guard-4-12b
