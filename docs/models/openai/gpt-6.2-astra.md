# OpenAI: GPT-6.2 Astra API: pricing, parameters and code examples

`openai/gpt-6.2-astra` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $8 input / $40 output per 1M tokens · **Modes:** sync

GPT-6.2 Astra is the flagship model of OpenAI's GPT-6.2 series, built for the hardest projects, with text, image and file input and a context window of about 1M tokens. It suits real-world engineering, professional work and scientific research that need deep multi-step reasoning, coding and tool use. It sits above GPT-6.2 Sol; choose the Astra Pro variant for the most demanding single requests.

## Pricing

- Input **$8** / output **$40** per 1M tokens (USD)
- cache read multiplier: 0.05
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-6.2-astra", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-6.2-astra', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-6.2-astra", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-6.2-astra", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-6.2 Astra is the frontier model of OpenAI's GPT-6.2 series, released on November 17, 2026 alongside GPT-6.2 Sol as the successor to GPT-6 Astra. OpenAI describes it as "our new frontier model for your hardest projects" and says it "sets a new quality bar for AI in complex professional work." Its token prices are 20% lower than GPT-6 Astra's.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | November 17, 2026 |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | May 18, 2026 |
| Thinking | Reasoning model; the API rejects `reasoning_effort` set to `none`. OpenAI's benchmarks are reported up to `max` effort. |
| Vendor model ID | `gpt-6.2-astra` |

### Key capabilities

These points come from OpenAI's GPT-6.2 announcement, the API release notes and the model docs page.

- **Agentic work and terminal tasks.** OpenAI reports a score 5.2 points above GPT-6 Astra on Agents' Last Exam at under one-third of the cost, and a new high on Terminal-Bench-Science 0.1, 9 percentage points above GPT-6 Astra.
- **Science.** OpenAI calls it the "best model in the world for scientists" and reports a new top score on the Vals Science Index v1, where models interpret biological data and run experiments on a simulated system.
- **Professional and legal work.** On OpenAI's internal GDPval v2 it leads the tested models, 6.2 points above GPT-6 Astra with 22% fewer output tokens. On Harvey LAB-AA v1.1 OpenAI says it more than doubles Claude Fable 5.2's pass rate.
- **Software, computers and documents.** The docs say it "can build and revise software, use a computer, and work with documents", with computer use, hosted shell, code interpreter and MCP available as Responses API tools.
- **Preparedness level.** OpenAI says it is its first externally released model to meet the High threshold for AI self-improvement, and it is treated as Critical for cybersecurity.

### When to use it

- Long, multi-step engineering projects where quality matters more than cost.
- Scientific analysis and research tasks, which OpenAI singles out for this model.
- Complex professional work such as legal, financial and accounting analysis.
- For everyday work at a quarter of the price, OpenAI recommends GPT-6.2 Sol; GPT-6.2 Astra Pro runs Astra in pro mode for the most demanding single requests.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-6.2-astra",
    messages=[{"role": "user", "content": "Plan a step-by-step approach to profile and fix a memory leak in a long-running Python service that grows by 200 MB per hour."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `seed`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | Not visible | `reasoning_effort` is accepted, but `reasoning_tokens` was 0 on every call, including a harder math question at `high`, and no reasoning text is returned. |

### Example response

Real response to "A 2 kg ball is dropped from 20 m. Ignoring air resistance and using g = 9.8 m/s^2, what is its speed just before it hits the ground? Show the one-line calculation." through Chat Completions, trimmed.

```json
{
  "id": "e011d742-e0f4…",
  "object": "chat.completion",
  "model": "openai/gpt-6.2-astra",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "\\(v=\\sqrt{2gh}=\\sqrt{2(9.8\\,\\mathrm{m/s^2})(20\\,\\mathrm{m})}\\approx \\boxed{19.8\\,\\mathrm{m/s}}\\)."
      }
    }
  ],
  "usage": {
    "completion_tokens": 52,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 52,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 104
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $8.00 |
| Output | $40.00 |
| Cached input (read) | $0.40 |
| Cache write, 5-minute | $10.00 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-6.2 Sol](/models/openai/gpt-6.2-sol): the faster model of the same series at one-quarter of Astra's token price
- [GPT-6 Astra](/models/openai/gpt-6-astra): the previous Astra model, with 25% higher input and output prices than 6.2 Astra
- [GPT-6.2 Astra Pro](/models/openai/gpt-6.2-astra-pro): the same Astra model in pro mode, for the hardest single requests

---
Machine-readable: [`catalog/models/openai/gpt-6.2-astra.json`](../../../catalog/models/openai/gpt-6.2-astra.json) · Store page: https://www.sandbase.ai/model/openai/gpt-6.2-astra
