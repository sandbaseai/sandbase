# DeepSeek: DeepSeek V4.1 Flash 1017 API: pricing, parameters and code examples

`deepseek/deepseek-v4.1-flash-1017` · LLM · DeepSeek · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/deepseek.md) · [Browse by type](../../../docs/INDEX.md#llm) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=deepseek%2Fdeepseek-v4.1-flash-1017#inspect)

**Price:** $0.3 input / $1.2 output per 1M tokens · **Modes:** sync

DeepSeek V4.1 Flash 1017 is the October 17, 2026 snapshot of DeepSeek V4.1 Flash, keeping the same 552B-parameter mixture-of-experts Causal Encoder-Decoder architecture and native visual understanding. It is served by DeepSeek under the deepseek-flash API model name. DeepSeek positions V4.1 Flash for agentic coding and long-context work. Use this model to pin the October 1017 version.

## Pricing

[Estimate text cost](https://sandbaseai.github.io/cli/text-cost/?model=deepseek%2Fdeepseek-v4.1-flash-1017&input=1000&output=200) · [估算文本费用](https://sandbaseai.github.io/cli/zh/text-cost/?model=deepseek%2Fdeepseek-v4.1-flash-1017&input=1000&output=200)

- Input **$0.3** / output **$1.2** per 1M tokens (USD)
- cache read multiplier: 0.02

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=deepseek%2Fdeepseek-v4.1-flash-1017#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=deepseek%2Fdeepseek-v4.1-flash-1017#sdk) first. Choose one example. Live calls may use quota or credits.

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deepseek/deepseek-v4.1-flash-1017", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python** · Install with `python3 -m pip install openai`.

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='deepseek/deepseek-v4.1-flash-1017', messages=[{"role": "user", "content": "Hello"}])
print(resp.choices[0].message.content)
```

**TypeScript / JavaScript** · Install with `npm install openai` and save as `example.mjs`.

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "deepseek/deepseek-v4.1-flash-1017", messages: [{ role: "user", content: "Hello" }] });
console.log(resp.choices[0].message.content);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Chat(ctx, "deepseek/deepseek-v4.1-flash-1017", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
---
Machine-readable: [`catalog/models/deepseek/deepseek-v4.1-flash-1017.json`](../../../catalog/models/deepseek/deepseek-v4.1-flash-1017.json) · Store page: https://www.sandbase.ai/model/deepseek/deepseek-v4.1-flash-1017
