# Tencent: Hy4 flash API: pricing, parameters and code examples

`tencent/hy4-flash` · LLM · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.07 input / $0.281 output per 1M tokens · **Modes:** sync

Hy4 flash is the cost-efficient tier of Tencent Hunyuan's Hy4 family, with roughly a quarter of the flagship's parameters for lower latency and cost. It accepts text and image input, has a context window of about 1M tokens, and supports reasoning, tool calling and structured output. It targets code assistance, agent workflows and high-volume tasks where Hy4's full depth is not needed.

## Pricing

- Input **$0.07** / output **$0.281** per 1M tokens (USD)
- cache read multiplier: 0.0429

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hy4-flash", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='tencent/hy4-flash', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "tencent/hy4-flash", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "tencent/hy4-flash", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Hy4 flash is the cost-efficient tier of Tencent's Hy4 family, released after the flagship Hy4, which Tencent's Hy4 launch article had said was "coming soon". Tencent calls it "our most cost-effective Hy model to date": a multimodal MoE model with 220B total parameters and about 12B active per token that accepts text and images with a context window of up to 1M tokens. Tencent aims it at everyday productivity and agent tasks and keeps the full Hy4 for harder, longer work.

### Model specs

| Spec | Value |
|---|---|
| Developer | Tencent (Hy team) |
| Parameters / architecture | MoE with 220B total parameters including 63.5B Engram parameters, 11.3B active text parameters per token plus 0.43B vision; 42 layers (1 dense, 41 LatentMoE with 512 routed experts plus 1 shared, 16 active); hybrid sparse and sliding-window attention at 1:3; built-in 0.85B DFly2 drafter |
| Input | Text, images |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 64,000 tokens per request (`max_tokens`) |
| Thinking | `reasoning_effort` `high` (default, thinking on) or `no_think` (direct answers); Tencent Cloud lists preserved deep thinking |
| License | Open weights under the Tencent Hy License (`tencent/Hy4-flash`, `tencent/Hy4-flash-FP8`, `tencent/Hy4-flash-base`) |
| Vendor model ID | `hy4-flash` |

### Key capabilities

These points come from Tencent's Hy4 flash model card and Tencent Cloud's model list.

- **Preview-level quality at a fraction of the cost.** On Tencent's internal WorkIndex (8 office-task sets), Hy4 flash scores 42.1 against 39.7 for Hy4 preview and 51.4 for Hy4. Tencent says its cost per task is 1/13 of Hy4 preview, 1/20 of Hy4 and 1/8 of DeepSeek-V4.1-Flash.
- **Close to Claude Haiku 5.5 in a blind user test.** In a test with 85 internal WorkBuddy users on 259 tasks, Tencent reports satisfaction of 2.79/4 against 2.81/4 for Claude Haiku 5.5, with "the lowest cost per task and shortest median end-to-end completion time among the evaluated models."
- **Smaller memory footprint and fast decoding.** Tencent says its KV cache is 1/6 the size of Hy4's and 1/24 of Hy3's, RL training halved average output length, and decoding passes 150 tokens per second with 4-bit quantization and the DFly2 drafter.
- **Lower ceiling than Hy4.** The model card lists 11.8 on Terminal-Bench 4.1 and 17.2 on Physical Engineering's Last Exam, below the flagship Hy4 (37.9 and 34.9).

### When to use it

- Deep search and document processing at high volume.
- Slide creation and simple front-end demos.
- Computer-use and agent tasks where cost and latency matter more than peak capability.
- For long-horizon software engineering and other complex work, Tencent recommends Hy4 for its "higher intelligence ceiling."

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="tencent/hy4-flash",
    messages=[{"role": "user", "content": "Turn these meeting notes into a five-slide outline with a title and three bullets per slide."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 162 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "Extract the sender, due date and total amount from this invoice text and return them as three lines: 'From: Lakeside Printing Co. Invoice date: March 3, 2026. Payment due: April 2, 2026. Total due: 1,840.50 USD.'" through Chat Completions, trimmed.

```json
{
  "id": "d5cae9c9-13f7…",
  "object": "chat.completion",
  "model": "tencent/hy4-flash",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "From: Lakeside Printing Co.\nPayment due: April 2, 2026\nTotal due: 1,840.50 USD"
      }
    }
  ],
  "usage": {
    "completion_tokens": 468,
    "completion_tokens_details": {
      "reasoning_tokens": 415
    },
    "prompt_tokens": 83,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 551
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.07 |
| Output | $0.281 |
| Cached input (read) | $0.003003 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Hy4](/models/tencent/hy4): The flagship Hy4 with 49B active parameters, for complex long-horizon work at a higher cost per task.
- [Hy4 preview](/models/tencent/hy4-preview): The text-only preview of the larger Hy4 backbone, which Tencent says Hy4 flash slightly outperforms on office tasks.
- [Claude Haiku 5.5](/models/anthropic/claude-haiku-5.5): The small proprietary model Tencent compared Hy4 flash against in its blind user test.

---
Machine-readable: [`catalog/models/tencent/hy4-flash.json`](../../../catalog/models/tencent/hy4-flash.json) · Store page: https://www.sandbase.ai/model/tencent/hy4-flash
