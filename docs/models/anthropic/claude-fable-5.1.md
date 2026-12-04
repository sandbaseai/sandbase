# Anthropic: Claude Fable 5.1 API: pricing, parameters and code examples

`anthropic/claude-fable-5.1` · LLM · Anthropic · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $10 input / $50 output per 1M tokens · **Modes:** sync

Claude Fable 5.1 improves on Claude Fable 5 across the board, with the biggest gains in agentic coding, long-running agentic workflows, and knowledge work: long code refactors, front-end and visual...

## Pricing

- Input **$10** / output **$50** per 1M tokens (USD)
- cache read multiplier: 0.025
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "anthropic/claude-fable-5.1", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='anthropic/claude-fable-5.1', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "anthropic/claude-fable-5.1", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "anthropic/claude-fable-5.1", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Claude Fable 5.1 is the second Fable release from Anthropic, launched on September 1, 2026 as the successor to Claude Fable 5 and now a legacy model replaced by Claude Fable 5.2. Anthropic introduced Fable 5.1 and Mythos 5.1 as "the world's most advanced models for coding and knowledge work" and said Fable 5.1 "sets a new standard for coding, knowledge work, and long-running problem-solving tasks." It shares its weights with Claude Mythos 5.1, which has different safeguards.

### Model specs

| Spec | Value |
|---|---|
| Developer | Anthropic |
| Released | September 1, 2026 |
| Status | Legacy; Anthropic suggests migrating to Claude Fable 5.2 |
| Input | Text, images |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | June 2026 (reliable knowledge and training data) |
| Thinking | Adaptive thinking, always on; default effort `high`; levels `low` through `max` |
| Vendor model ID | `claude-fable-5-1` |
| Retirement | Not sooner than September 1, 2027 |

### Key capabilities

These points come from Anthropic's announcement and the Claude Fable 5.1 model docs.

- **Scientific and terminal work.** Anthropic reports 52.6% on Terminal-Bench-Science 0.1 (Fable 5: 24.7%, Opus 5: 29.0%) and 55.8% on Terminal-Bench 4.0 (Fable 5: 42.0%).
- **Business workflows.** 31.4% on AutomationBench, against 17.1% for Fable 5 and 26.9% for Opus 5.
- **Root-cause debugging.** Anthropic says it "avoids shortcuts that result in poorer-quality work" and cites a rare crash at Millennium that it traced to a bug in a vendor library.
- **Cheaper cache reads.** Cache reads dropped 75% to $0.25 per million tokens, which Anthropic estimates makes typical workloads about 25% cheaper than Fable 5.
- **Fewer false-positive blocks.** Anthropic says its newer cyber safeguards produce 60% fewer false positives, and Fable 5.1 can be used to find software vulnerabilities but not to develop exploits.

### When to use it

- Existing Fable 5.1 integrations that are not yet tested on Fable 5.2.
- Long-running agentic coding and multistep research where you want Fable-class results.
- Knowledge work with documents, spreadsheets and slides.
- For new work, Anthropic recommends Claude Fable 5.2, which is faster and cheaper per token.

### Call it

The model works on Chat Completions (`/v1/chat/completions`) and on Anthropic's Messages API (`/v1/messages`). Use Messages for thinking and schema-constrained JSON.

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="anthropic/claude-fable-5.1",
    messages=[{"role": "user", "content": "Find the most likely root cause of a crash that happens once in a million runs, given this core dump summary."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature` and `stop`.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Messages API | `output_config.format` with a JSON schema on `/v1/messages` returned valid JSON. `response_format` on Chat Completions is ignored and the model answers in prose. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Thinking | Messages API | Send `thinking: {"type": "adaptive"}` with `output_config: {"effort": "high"}` to `/v1/messages`. A short logic puzzle used 7 thinking tokens. The reply starts with a `thinking` block. `reasoning_effort` on Chat Completions returns a 400 error. |

### Example response

Real response to "A C++ service crashes about once per million requests, always inside a third-party JSON library while another thread reloads config. In two sentences, name the most likely cause and the first check you would run." through Chat Completions, trimmed.

```json
{
  "id": "d7191242-554a…",
  "object": "chat.completion",
  "model": "anthropic/claude-fable-5.1",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "The crash is a data race: the reload thread mutates or frees the shared JSON document in place while request threads still hold references into it, so a reader…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 311,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 64,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 375
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $10.00 |
| Output | $50.00 |
| Cached input (read) | $0.25 |
| Cache write, 5-minute | $12.50 |

Thinking tokens are part of the output count and are billed at the output price.

### Related models

- [Claude Fable 5.2](/models/anthropic/claude-fable-5.2): the newer Fable, up to 30% faster output and $8 / $40 instead of $10 / $50
- [Claude Fable 5](/models/anthropic/claude-fable-5): the earlier Fable, with a January 2026 knowledge cutoff and pricier cache reads
- [Claude Opus 5](/models/anthropic/claude-opus-5): half the per-token price, close to Fable 5 on many coding tasks

---
Machine-readable: [`catalog/models/anthropic/claude-fable-5.1.json`](../../../catalog/models/anthropic/claude-fable-5.1.json) · Store page: https://www.sandbase.ai/model/anthropic/claude-fable-5.1
