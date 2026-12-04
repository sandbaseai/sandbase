# StepFun: Step 5 Preview API: pricing, parameters and code examples

`stepfun/step-5-preview` · LLM · Stepfun · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1 input / $2.7 output per 1M tokens · **Modes:** sync

Step 5 Preview is StepFun's flagship model for agentic work, built on a sparse Mixture-of-Experts architecture with 27B active and 600B total parameters. It accepts text, image, and video input with a 1M-token context window, and supports tool calling, structured outputs, and configurable reasoning.

It is designed for software engineering, long-horizon agent workflows, and professional knowledge tasks. As a preview release, its behavior may change before the stable version.

## Pricing

- Input **$1** / output **$2.7** per 1M tokens (USD)
- cache read multiplier: 0.05

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stepfun/step-5-preview", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='stepfun/step-5-preview', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "stepfun/step-5-preview", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "stepfun/step-5-preview", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Step 5 Preview is StepFun's open-weight flagship model for agentic work, released through StepFun's products and API on September 20, 2026, with weights published on October 15. StepFun says it "delivers frontier-level performance across software engineering and professional knowledge work, with particular strength in finance," and was "designed for long-horizon agentic tasks." It was followed by Step 5 on December 1, 2026.

### Model specs

| Spec | Value |
|---|---|
| Developer | StepFun |
| Released | September 20, 2026 (open weights October 15, 2026) |
| Status | Preview, superseded by Step 5 |
| Parameters / architecture | Sparse Mixture-of-Experts, 600B total and 27B active parameters; 92 transformer blocks with 3:1 interleaved sliding-window and sparse full attention |
| Input | Text, images, video |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 64,000 tokens per request (`max_tokens`) |
| Thinking | `reasoning_effort` levels `low`, `medium`, `high` (`output_config.effort` on Messages) |
| License | StepFun Model License 1.0 (open weights) |
| Vendor model ID | `step-5-preview` |

### Key capabilities

These points come from StepFun's Step 5 Preview announcement, its architecture blog post, the platform model docs and the Hugging Face model card.

- **Finance.** StepFun highlights finance as its standout area; the model card lists 58.9 overall on Vals Finance Agent, and StepFun says it ranks behind only GPT-6 Astra or Claude Opus 5 on its FrontierFinance research benchmark.
- **Cost per task.** StepFun reports 44 on the Artificial Analysis Intelligence Index at a per-task cost of 1/8 that of Claude Opus 5.
- **Software engineering.** 67.7 on DeepSWE (swe-agent harness) and 33.3 on Terminal-Bench 4. StepFun says it "can navigate large codebases, coordinate changes across files, run and verify code, and iterate on the results."
- **Deep, narrow design.** StepFun says "depth matters in multi-hop reasoning" and built the model from 92 blocks, with Sparse GQA attention for efficient 1M-token context.

### When to use it

- Financial research and analysis that mixes quantitative reasoning with data.
- Self-hosting a 1M-context agentic model from the open weights.
- Repository-level software engineering with repeated tool calls and verification.
- For new API work, StepFun's Step 5 costs the same and reports higher scores with about half the output tokens.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="stepfun/step-5-preview",
    messages=[{"role": "user", "content": "Compare the revenue growth and operating margin trends in these two quarterly reports."}],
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
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 1 reasoning tokens at `low` and 38 at `high`. |

### Example response

Real response to "A company has net income of $12M, depreciation of $3M, and a $2M increase in working capital. Estimate its operating cash flow and show the arithmetic in two lines." through Chat Completions, trimmed.

```json
{
  "id": "e1147dbf-d15a…",
  "object": "chat.completion",
  "model": "stepfun/step-5-preview",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Operating cash flow = $12M + $3M − $2M  \n= **$13M**"
      }
    }
  ],
  "usage": {
    "completion_tokens": 168,
    "completion_tokens_details": {
      "reasoning_tokens": 142
    },
    "prompt_tokens": 60,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 228
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $1.00 |
| Output | $2.70 |
| Cached input (read) | $0.05 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Step 5](/models/stepfun/step-5): the stable successor at the same price, with higher benchmark scores and 53% fewer output tokens per task
- [Qwen3.8 Max](/models/alibaba/qwen3.8-max): StepFun says Step 5 Preview has under a quarter of its total and a third of its active parameters
- [DeepSeek V4 Pro](/models/deepseek/deepseek-v4-pro): another large open-weight Chinese MoE model aimed at agentic coding

---
Machine-readable: [`catalog/models/stepfun/step-5-preview.json`](../../../catalog/models/stepfun/step-5-preview.json) · Store page: https://www.sandbase.ai/model/stepfun/step-5-preview
