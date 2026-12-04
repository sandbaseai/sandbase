# OpenAI: gpt-oss-120b API: pricing, parameters and code examples

`openai/gpt-oss-120b` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.039 input / $0.18 output per 1M tokens · **Modes:** sync

gpt-oss-120b is OpenAI's largest open-weight reasoning model, released in August 2025 under the Apache 2.0 license: a 117B-parameter mixture-of-experts model with 5.1B active parameters that fits on a single 80GB GPU. OpenAI positions it for production, general-purpose and high-reasoning use, with adjustable low, medium or high reasoning, full chain-of-thought access, and native function calling, browsing, Python execution and structured outputs. It is text-only and can be self-hosted or fine-tuned.

## Pricing

- Input **$0.039** / output **$0.18** per 1M tokens (USD)

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-oss-120b", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-oss-120b', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-oss-120b", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-oss-120b", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `reasoning`, `structured_output`, `function_calling`
## Details

gpt-oss-120b is the larger of OpenAI's two gpt-oss open-weight reasoning models, released on August 5, 2025 under the Apache 2.0 license. OpenAI calls the pair "our first open-weight language models since GPT-2" and says gpt-oss-120b "achieves near-parity with OpenAI o4-mini on core reasoning benchmarks." Its Hugging Face card positions it "for production, general purpose, high reasoning use cases that fit into a single 80GB GPU."

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | August 5, 2025 |
| Parameters / architecture | Mixture-of-experts Transformer, 117B total parameters, 5.1B active per token, 36 layers, 128 experts with 4 active per token; weights natively quantized in MXFP4 |
| Input | Text |
| Output | Text |
| Context window | 131,072 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |
| Knowledge cutoff | June 2024 |
| Thinking | Reasoning levels `low`, `medium`, `high`, set in the system prompt (for example `Reasoning: high`); full chain of thought is returned |
| License | Apache 2.0 (open weights) |
| Vendor model ID | `openai/gpt-oss-120b` (Hugging Face) |

### Key capabilities

These points come from OpenAI's gpt-oss announcement, the gpt-oss model card and the Hugging Face model card.

- **Reasoning close to o4-mini.** OpenAI says it beats o3-mini and matches or exceeds o4-mini on Codeforces, MMLU, HLE and TauBench. The model card reports 92.5% on AIME 2025 without tools (97.9% with tools) and 80.1% on GPQA Diamond at high reasoning.
- **Coding and agent tasks.** The model card reports 62.4% on SWE-bench Verified, a Codeforces Elo of 2622 with tools, and 67.8% on Tau-Bench Retail, which OpenAI says comes close to o4-mini.
- **Health questions.** 57.6% on HealthBench, which OpenAI says nearly matches o3 and beats o4-mini, o1 and GPT-4o. OpenAI states the model is not meant for medical diagnosis or treatment.
- **Native tool use.** OpenAI lists function calling, web browsing, Python code execution and Structured Outputs. It must be used with OpenAI's harmony response format, which the card says it "will not work correctly" without.
- **Runs on one GPU.** OpenAI says it fits on a single 80 GB GPU such as an H100, and the weights can be fine-tuned or hosted on premises.

### When to use it

- Self-hosted or on-premises deployments where data must stay in your own environment, which OpenAI names as a use case.
- Agent workflows that chain tool calls such as browsing and Python, with the reasoning level tuned per request.
- Fine-tuning on a specialized dataset, which the Apache 2.0 license allows.
- For image input or OpenAI's built-in hosted tools, OpenAI points to its API models instead, such as GPT-5 mini on SandBase.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": "A train leaves at 9:40 and arrives at 13:05. How long is the trip, and what is the average speed over 290 km?"}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `top_k`, `frequency_penalty`, `presence_penalty`, `seed` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | No | Text-only model. |
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 49 reasoning tokens at `low` and 308 at `high`. |

### Example response

Real response to "Three boxes are labeled apples, oranges and mixed, and every label is wrong. You may take one fruit from one box. Which box do you pick from, and how does that tell you all three contents? Answer in at most four sentences." through Chat Completions, trimmed.

```json
{
  "id": "0e946202-a836…",
  "object": "chat.completion",
  "model": "openai/gpt-oss-120b",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Pick a fruit from the box labeled “mixed”. Because every label is wrong, that box holds only apples or only oranges, so the fruit you draw tells which fruit it…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 369,
    "completion_tokens_details": {
      "reasoning_tokens": 253
    },
    "prompt_tokens": 116,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 48
    },
    "total_tokens": 485
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.039 |
| Output | $0.18 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-5 Mini](/models/openai/gpt-5-mini): a hosted OpenAI model released two days later that adds image input
- [GPT-6 Luna](/models/openai/gpt-6-luna): OpenAI's current efficient tier, with image input and a far larger context window
- [GPT-4.1 Mini](/models/openai/gpt-4.1-mini): a non-reasoning hosted model with image input and a 1M-token context

---
Machine-readable: [`catalog/models/openai/gpt-oss-120b.json`](../../../catalog/models/openai/gpt-oss-120b.json) · Store page: https://www.sandbase.ai/model/openai/gpt-oss-120b
