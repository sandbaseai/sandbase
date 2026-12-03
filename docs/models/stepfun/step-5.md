# StepFun: Step 5 API: pricing, parameters and code examples

`stepfun/step-5` · LLM · Stepfun · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1 input / $2.7 output per 1M tokens · **Modes:** sync

Step 5 is StepFun's flagship model for agentic work, built on a sparse Mixture-of-Experts architecture with 27B active and 600B total parameters. It accepts text, image, and video input with a 1M-token context window, and supports tool calling, structured outputs, and configurable reasoning effort.

It is the stable release that succeeds Step 5 Preview, designed for software engineering, long-horizon agent workflows, and professional knowledge tasks. StepFun reports higher benchmark scores than the preview with fewer output tokens per task.

## Pricing

- Input **$1** / output **$2.7** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stepfun/step-5", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='stepfun/step-5', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "stepfun/step-5", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "stepfun/step-5", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
---
Machine-readable: [`catalog/models/stepfun/step-5.json`](../../../catalog/models/stepfun/step-5.json) · Store page: https://www.sandbase.ai/model/stepfun/step-5
