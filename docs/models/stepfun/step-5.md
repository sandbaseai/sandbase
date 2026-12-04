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
## Details

Step 5 is StepFun's flagship model for agentic work, released on December 1, 2026 as "an upgraded version" of Step 5 Preview and built on the Preview's architecture. StepFun says it "completes complex tasks with fewer tokens and at lower cost" and "also advances scientific reasoning, cybersecurity, and AI research tasks."

### Model specs

| Spec | Value |
|---|---|
| Developer | StepFun |
| Released | December 1, 2026 |
| Parameters / architecture | Built on the Step 5 Preview architecture (sparse Mixture-of-Experts) |
| Input | Text, images, video |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 64,000 tokens per request (`max_tokens`) |
| Thinking | `reasoning_effort` levels `low`, `medium`, `high`, `xhigh`, `max` (`output_config.effort` on Messages, `reasoning.effort` on Responses) |
| License | API only; StepFun has not announced open weights for this release |
| Vendor model ID | `step-5` |

### Key capabilities

These points come from StepFun's Step 5 announcement and its platform model docs.

- **Fewer tokens per task.** StepFun reports 40 on the Artificial Analysis Intelligence Index (Step 5 Preview: 29) while using 53% fewer output tokens per task and cutting weighted average API cost per task by 36%.
- **Coding.** 44.4% on Terminal-Bench 4.1 (Preview: 33.8%) with 63% fewer output tokens, and 74.8% on DeepSWE (Preview: 62.0%). StepFun says it improved on all 12 coding harnesses it tested, raising the average pass rate from 59.8% to 69.2%.
- **Knowledge work.** 65.5% on AutomationBench-AA (Preview: 51.0%) and 65.8 out of 100 on StepFun's internal Office Core benchmark (Preview: 55.9).
- **Design.** StepFun says it put "greater emphasis on refining the model's aesthetics" for landing pages, data visualizations, 3D scenes and interactive prototypes.
- **Science.** 22.9% pass@1 on Terminal-Bench-Science 0.1, up from 2.4% for the Preview.

### When to use it

- Coding and software engineering, where StepFun scores changes on clean, minimal diffs.
- Web design and interactive apps built in a requested visual style.
- Long agent tasks such as research, document processing and report writing.
- Long-context and multimodal analysis: cross-document questions, charts and video summaries.
- Use it in place of Step 5 Preview: StepFun prices both the same and reports higher scores for Step 5.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="stepfun/step-5",
    messages=[{"role": "user", "content": "Build a single-file HTML landing page for a coffee subscription service with a pricing section."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `frequency_penalty` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 13 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "Write one SQL query that returns the three customers with the highest total order value in 2026 from tables customers(id, name) and orders(customer_id, amount, created_at). Return only the query." through Chat Completions, trimmed.

```json
{
  "id": "6f0f49d2-ab17…",
  "object": "chat.completion",
  "model": "stepfun/step-5",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "SELECT c.id, c.name, SUM(o.amount) AS total_order_value\nFROM customers AS c\nJOIN orders AS o ON o.customer_id = c.id\nWHERE o.created_at >= '2026-01-01'\n  AND…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 308,
    "completion_tokens_details": {
      "reasoning_tokens": 217
    },
    "prompt_tokens": 63,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 371
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $1.00 |
| Output | $2.70 |
| Cached input (read) | $0.10 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Step 5 Preview](/models/stepfun/step-5-preview): the earlier preview at the same price, with open weights but lower scores and longer outputs
- [Kimi K3](/models/moonshotai/kimi-k3): a larger open-weight agentic model that StepFun uses as a size reference for the Step 5 line
- [MiMo-V2.6-Flash](/models/xiaomi/mimo-v2.6-flash): a cheaper model with a 1M-token context that also takes audio input

---
Machine-readable: [`catalog/models/stepfun/step-5.json`](../../../catalog/models/stepfun/step-5.json) · Store page: https://www.sandbase.ai/model/stepfun/step-5
