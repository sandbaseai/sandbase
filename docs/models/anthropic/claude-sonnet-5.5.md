# Anthropic: Claude Sonnet 5.5 API: pricing, parameters and code examples

`anthropic/claude-sonnet-5.5` · LLM · Anthropic · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $10 output per 1M tokens · **Modes:** sync

Claude Sonnet 5.5 is Anthropic's Sonnet-class model for well-scoped everyday work, succeeding Claude Sonnet 5 as a direct upgrade. It is especially strong at building features and fixing bugs, with a 1M-token context window and text, image, and file input.

## Pricing

- Input **$2** / output **$10** per 1M tokens (USD)
- cache read multiplier: 0.05
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "anthropic/claude-sonnet-5.5", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='anthropic/claude-sonnet-5.5', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "anthropic/claude-sonnet-5.5", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "anthropic/claude-sonnet-5.5", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Claude Sonnet 5.5 is Anthropic's Sonnet model in the Claude 5.5 family, released on September 28, 2026 as the successor to Claude Sonnet 5. Anthropic describes it as "the best combination of speed and intelligence" and as "a faster, lower-cost complement to Claude Opus 5.5", strongest at "well-scoped everyday tasks, fixing bugs, and creating polished documents, slides, and spreadsheets."

### Model specs

| Spec | Value |
|---|---|
| Developer | Anthropic |
| Released | September 28, 2026 |
| Input | Text, images |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 128,000 tokens |
| Knowledge cutoff | June 2026 (reliable knowledge and training data) |
| Thinking | Adaptive thinking, default effort `high`; levels `low`, `medium`, `high`, `xhigh`, `max` |
| Anthropic model ID | `claude-sonnet-5-5` |
| Retirement | Not sooner than September 28, 2027 |

### Key capabilities

These points come from Anthropic's announcement and Sonnet product page.

- **Faster and leaner than Sonnet 5.** Anthropic says it generates output more than 30% faster than Sonnet 5, "typically needs far fewer tokens to do the same work", and costs up to 30% less per task.
- **Coding.** Built for "building features, fixing bugs, and reviewing code"; Anthropic says it scopes changes before it starts and keeps edits small enough to review. It reports 70.6% on Terminal-Bench 4.0 (Sonnet 5: 10.3%) and 55.5% on CursorBench 4.0 (Sonnet 5: 34.1%).
- **Computer use and vision.** 80.1% on OSWorld 2.1 (Sonnet 5: 57.0%). Anthropic calls it the first Sonnet model to beat *Pokémon Red* working only from screenshots.
- **Writing.** Anthropic says it "writes more clearly than our previous generation of models", so drafts need less cleanup.
- **Cyber safeguards.** It is the first Sonnet model to launch with cyber safeguards: higher-risk cyber tasks visibly fall back to Sonnet 5.

### When to use it

- Everyday development: features, bug fixes and code review.
- Agent tasks with a clear scope, such as investigation, triage, review and drafting.
- Documents, slides and spreadsheets from a template, and UI polish.
- For complex, open-ended work that needs sustained judgment, Anthropic says Claude Opus 5.5 "remains clearly stronger."

### Call it

The model works on Chat Completions (`/v1/chat/completions`) and on Anthropic's Messages API (`/v1/messages`). Use Messages for adaptive thinking and schema-constrained JSON.

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="anthropic/claude-sonnet-5.5",
    messages=[{"role": "user", "content": "Review this function and suggest a fix: def mean(xs): return sum(xs) / len(xs)"}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

Chat Completions accepts `temperature`, `top_p`, `top_k` and `stop`; Messages accepts `stop_sequences`.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Adaptive thinking | Messages API | Send `thinking: {"type": "adaptive"}` with `output_config: {"effort": "high"}` to `/v1/messages`. A short logic puzzle used 119 thinking tokens; the `thinking` block comes back with empty text and a signature. `reasoning_effort` on Chat Completions returns a 400 error. |
| Structured output | Messages API | `output_config.format` with a JSON schema on `/v1/messages` returned valid JSON. `response_format` on Chat Completions is ignored and the model answers in prose. |

### Example response

Real response to "This Python function should return the average of a list but crashes on an empty list: def mean(xs): return sum(xs) / len(xs). Fix it in one line and say why in one sentence." through Chat Completions, trimmed.

```json
{
  "id": "29b2433b-58c5…",
  "object": "chat.completion",
  "model": "anthropic/claude-sonnet-5.5",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "```python\ndef mean(xs): return sum(xs) / len(xs) if xs else 0.0\n```\n\nThe guard is needed because `len(xs)` is 0 for an empty list, and Python raises…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 524,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 65,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 589
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $2.00 |
| Output | $10.00 |
| Cached input (read) | $0.10 |
| Cache write, 5-minute | $2.50 |

Thinking tokens count as output tokens and are billed at the output price.

### Related models

- [Claude Opus 5.5](/models/anthropic/claude-opus-5): Anthropic's model for long-running agentic coding and knowledge work.
- [Claude Sonnet 5](/models/anthropic/claude-sonnet-5): the previous Sonnet model, at the same input and output price.
- [Claude Haiku 5.5](/models/anthropic/claude-haiku-5.5): Anthropic's fastest tier, for classification, extraction and routing.

---
Machine-readable: [`catalog/models/anthropic/claude-sonnet-5.5.json`](../../../catalog/models/anthropic/claude-sonnet-5.5.json) · Store page: https://www.sandbase.ai/model/anthropic/claude-sonnet-5.5
