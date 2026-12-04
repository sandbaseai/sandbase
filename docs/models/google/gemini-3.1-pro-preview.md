# Google: Gemini 3.1 Pro Preview API: pricing, parameters and code examples

`google/gemini-3.1-pro-preview` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $12 output per 1M tokens · **Modes:** sync

Gemini 3.1 Pro Preview is the Pro-tier reasoning model of Google's Gemini 3 series, released in February 2026 to refine Gemini 3 Pro with better thinking, improved token efficiency and more grounded, factually consistent answers. Google optimizes it for software engineering and for agentic workflows that need precise tool use and reliable multi-step execution across real-world domains. It accepts text, image, video, audio and PDF input, remains a preview model, and is Google's recommended replacement for the retired Gemini 3 Pro Preview.

## Pricing

- Input **$2** / output **$12** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-3.1-pro-preview", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-3.1-pro-preview', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-3.1-pro-preview", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-3.1-pro-preview", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `audio_input`, `reasoning`, `structured_output`, `function_calling`
## Details

Gemini 3.1 Pro Preview is the Pro-tier reasoning model of Google's Gemini 3 series, released on February 19, 2026 as a refinement of Gemini 3 Pro. Google says "3.1 Pro is designed for tasks where a simple answer isn't enough" and that it "represents a step forward in core reasoning", with better thinking, improved token efficiency and more grounded answers. It remains a preview model with no shutdown date, and Google names it the replacement for the retired Gemini 3 Pro Preview.

### Model specs

| Spec | Value |
|---|---|
| Developer | Google DeepMind |
| Released | February 19, 2026 |
| Status | Preview; no shutdown date announced |
| Based on | Gemini 3 Pro |
| Input | Text, images, audio, video, PDF |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Thinking | Always on; levels `low`, `medium` and `high`, default `high` |
| Vendor model ID | `gemini-3.1-pro-preview` |

### Key capabilities

These points come from Google's announcement, the Gemini 3.1 Pro model card and the Gemini API model page.

- **Abstract reasoning.** 77.1% on ARC-AGI-2 (ARC Prize Verified), which Google calls "more than double the reasoning performance of 3 Pro" (31.1%).
- **Science and knowledge.** 94.3% on GPQA Diamond and 44.4% on Humanity's Last Exam without tools (Gemini 3 Pro: 37.5%).
- **Coding.** 80.6% on SWE-Bench Verified, 68.5% on Terminal-Bench 2.0 and a LiveCodeBench Pro Elo of 2887.
- **Agentic tool use.** 69.2% on MCP Atlas and 85.9% on BrowseComp, up from 54.1% and 59.2% for Gemini 3 Pro.
- **New `medium` thinking level.** Google Cloud's docs note 3.1 Pro adds `MEDIUM` for finer cost and speed trade-offs.

### When to use it

- Software engineering and agentic workflows that need precise tool use and reliable multi-step execution.
- Hard reasoning, algorithm design and long-context or multimodal analysis.
- Code-generated visuals such as animated SVGs and interactive dashboards, which Google showcases.
- If your agent mixes bash with custom tools, Google offers the separate customtools endpoint; for newer, cheaper reasoning, consider Gemini 4 Neon.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="google/gemini-3.1-pro-preview",
    messages=[{"role": "user", "content": "Design an algorithm to find the k most frequent words in a 50 GB log file on a machine with 8 GB of RAM, and explain its complexity."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `seed` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 340 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "In two sentences, explain why a count-min sketch can overestimate but never underestimate a word's frequency." through Chat Completions, trimmed.

```json
{
  "id": "b92ccd58-5be1…",
  "object": "chat.completion",
  "model": "google/gemini-3.1-pro-preview",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "A count-min sketch never underestimates a word's frequency because every occurrence of the word guarantees an increment to all of its assigned hash counters.…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 843,
    "completion_tokens_details": {
      "reasoning_tokens": 786
    },
    "prompt_tokens": 22,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 865
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $2.00 |
| Output | $12.00 |
| Cached input (read) | $0.20 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Gemini 3.1 Pro Preview Custom Tools](/models/google/gemini-3.1-pro-preview-customtools): the same model on an endpoint tuned to prefer custom tools over bash
- [Gemini 2.5 Pro](/models/google/gemini-2.5-pro): the previous-generation Pro model
- [Gemini 4 Neon](/models/google/gemini-4-neon): a newer Gemini 4 model for complex coding and reasoning

---
Machine-readable: [`catalog/models/google/gemini-3.1-pro-preview.json`](../../../catalog/models/google/gemini-3.1-pro-preview.json) · Store page: https://www.sandbase.ai/model/google/gemini-3.1-pro-preview
