# Tencent: Hy4 preview API: pricing, parameters and code examples

`tencent/hy4-preview` · LLM · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.834 input / $2.501 output per 1M tokens · **Modes:** sync

Hy4 preview is Tencent Hunyuan's open-source preview of its Hy4 generation, a mixture-of-experts language model with 770B total and 49B active parameters and a context window exceeding 1M tokens. Tencent built it for real-world productivity: long-context software development and front-end work, office and financial analysis, game prototyping and scientific research. Tencent follows a preview-first approach, with official Hy4 releases to come after this model.

## Pricing

- Input **$0.834** / output **$2.501** per 1M tokens (USD)
- cache read multiplier: 0.0504

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hy4-preview", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='tencent/hy4-preview', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "tencent/hy4-preview", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "tencent/hy4-preview", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `reasoning`, `structured_output`, `function_calling`
## Details

Hy4 preview is the first, open-weight release of Tencent's Hy4 generation, open-sourced on August 28, 2026 under Apache 2.0. Tencent describes it as "a new-generation Mixture-of-Experts (MoE) flagship model" with 770B total and 49B active parameters and a 1M-token context, and says plainly "This is an early version of Hy4." It is text-only, was co-designed with Tencent's CodeBuddy and WorkBuddy products, and has since been followed by the official Hy4.

### Model specs

| Spec | Value |
|---|---|
| Developer | Tencent (Hy team) |
| Released | August 28, 2026 |
| Status | Preview; superseded by Hy4. Tencent Cloud lists `hy4-preview` for shutdown on December 7, 2026 |
| Parameters / architecture | MoE with 770B total and 49B active parameters per token, 78 layers (1 dense, 77 MoE with 256 routed experts plus 1 shared, top-8 routing), Gated DeepSeek Sparse Attention with IndexCache, 1 built-in MTP layer for speculative decoding |
| Input | Text |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 64,000 tokens per request (`max_tokens`) |
| Thinking | `reasoning_effort` `high` (default, deep chain-of-thought) or `no_think` (direct answers) |
| License | Open weights under Apache 2.0 (`tencent/Hy4-preview`, `tencent/Hy4-preview-FP8`) |
| Vendor model ID | `hy4-preview` |
| Retirement | December 7, 2026 on Tencent Cloud TokenHub |

### Key capabilities

These points come from Tencent's Hy4 preview model card and Tencent Cloud's model list.

- **Coding and agent benchmarks.** The model card lists 85.4 on Terminal-Bench 2.1, 65.7 on SWE-Bench Pro, 64.3 on Deep SWE and 37.1 on Apex Agents.
- **Reasoning.** It scores 92.3 on GPQA Diamond, with deep chain-of-thought on by default.
- **Engineering tasks in a blind test.** Across 203 engineering tasks rated by 163 Tencent experts, it averaged 2.99 against 2.92 for GLM 5.3 and 2.94 for Kimi K3.
- **Known issues.** Tencent says "we are shipping with known issues": the model can spend longer than necessary reasoning and tends to over-verify its own work.

### When to use it

- Long-context software development and front-end work on text-only inputs.
- Office and analysis work such as documents, spreadsheets and financial models.
- Game prototyping and scientific research tasks.
- Self-hosting under the Apache 2.0 license, which is more permissive than the Tencent Hy License of later Hy4 models.
- For new API work, use Hy4, which adds image input, lowers the hallucination rate and replaces this preview on Tencent Cloud.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="tencent/hy4-preview",
    messages=[{"role": "user", "content": "Write a single-file HTML and JavaScript page with a counter button and a reset button."}],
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
| Image input | No | Text-only model. |
| Reasoning | By default | A short logic puzzle used 147 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "Write a Python one-liner that returns the 10 most common words in a string s, ignoring case, and explain in one sentence how it works." through Chat Completions, trimmed.

```json
{
  "id": "c8b29d0f-e712…",
  "object": "chat.completion",
  "model": "tencent/hy4-preview",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "```python\n[w for w, _ in __import__(\"collections\").Counter(__import__(\"re\").findall(r\"\\b\\w+\\b\", s.casefold())).most_common(10)]\n```\n\nIt casefolds `s` to…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 3399,
    "completion_tokens_details": {
      "reasoning_tokens": 3311
    },
    "prompt_tokens": 52,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 3451
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.834 |
| Output | $2.501 |
| Cached input (read) | $0.0420336 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Hy4](/models/tencent/hy4): The official Hy4 release on the same 770B backbone, adding image input and fewer hallucinations.
- [Hy4 flash](/models/tencent/hy4-flash): Tencent's cheaper Hy4 tier, which Tencent says slightly beats this preview on office tasks at about 1/13 the cost per task.
- [Hy3](/models/tencent/hy3): The previous Hy generation, with a smaller 256K context.

---
Machine-readable: [`catalog/models/tencent/hy4-preview.json`](../../../catalog/models/tencent/hy4-preview.json) · Store page: https://www.sandbase.ai/model/tencent/hy4-preview
