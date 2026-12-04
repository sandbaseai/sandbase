# xAI: Grok 4.7 API: pricing, parameters and code examples

`x-ai/grok-4.7` · LLM · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $6 output per 1M tokens · **Modes:** sync

Grok 4.7 is xAI's flagship reasoning model for coding, agentic tasks and knowledge work, released on the xAI API in September 2026 as the successor to Grok 4.6. xAI says it uses a larger base model and a longer reinforcement learning run weighted toward multi-hour problems, making it better at checking its own work, managing long context and producing documents and presentations. It accepts text and image input, returns text, and supports configurable reasoning effort.

## Pricing

- Input **$2** / output **$6** per 1M tokens (USD)
- cache read multiplier: 0.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-4.7", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='x-ai/grok-4.7', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "x-ai/grok-4.7", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "x-ai/grok-4.7", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Grok 4.7 is the flagship model in xAI's Grok 4 line, released on September 21, 2026 as the successor to Grok 4.6. xAI, which now publishes as SpaceX Super Intelligence (SpaceXSI), calls it its "most powerful model for coding and knowledge work" and says it "checks its own work more carefully, and comes with our best-calibrated safeguards to date". It keeps Grok 4.6's price and speed.

### Model specs

| Spec | Value |
|---|---|
| Developer | xAI (SpaceXSI) |
| Released | September 21, 2026 |
| Input | Text, images |
| Output | Text |
| Context window | 500,000 tokens |
| Max output | 450,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | May 2026 |
| Thinking | Always reasons; `reasoning_effort` `low`, `medium`, `high` (default), `xhigh`. `none` returns a 400 error. Reasoning summaries can be streamed. |
| Vendor model ID | `grok-4.7` (alias `grok-4.7-latest`) |

### Key capabilities

These points come from xAI's Grok 4.7 announcement, release notes and API model docs.

- **Bigger base, longer RL than Grok 4.6.** xAI says Grok 4.7 is built on a newer, larger base model and trained with a longer reinforcement learning run on harder tasks weighted toward problems that take many hours, which improved self-verification and long-context handling.
- **Coding.** At `xhigh` effort xAI reports 46.3% on CursorBench 4.0 (Grok 4.6: 40.4%), 37.6% on Terminal-Bench 4.0 (Grok 4.6: 20.3%) and 71.0% on DeepSWE v1.1 at high effort (Grok 4.6: 65.2%). xAI says it sits "at the frontier in price-performance" on CursorBench.
- **Professional knowledge work.** xAI reports 64.0% on EEBench (Grok 4.6: 53.0%), 19.6% on Harvey Legal Agent (Grok 4.6: 15.8%) and a GDPval Elo of 1695 (Grok 4.6: 1605), covering tasks from lawyers, nurses and financial analysts.
- **Safeguards.** xAI calls it "the strongest model we've tested on refusals and jailbreak resistance". On HackerBench v0.3 it let only 3.3% of risky dual-use prompts through, and it scored 62.4% on LatchBio's biosafety benchmark.
- **Reasoning handling.** On the Responses API it always returns `reasoning.encrypted_content`, which xAI says to pass back unchanged in the next request's `input`. Chat Completions has no field for it.

### When to use it

- Coding and longer-running agent tasks where the model should check its own work.
- Professional document work such as legal, financial and medical analysis, plus document and presentation creation.
- Long-context tasks up to its 500,000-token window where Grok 4.6-level price matters.
- For very long inputs past 500,000 tokens, or cheaper high-volume tool calling, xAI's Grok 4.3 has a 1M context at a lower price.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="x-ai/grok-4.7",
    messages=[{"role": "user", "content": "Write a Python function that merges overlapping time intervals and include two unit tests."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `frequency_penalty`, `presence_penalty`, `seed` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 384 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "A Python service reads a 3 GB log file with f.read().splitlines() and runs out of memory. Give the fix in at most three lines of code and one sentence explaining why it works." through Chat Completions, trimmed.

```json
{
  "id": "5fa983ab-bfb6…",
  "object": "chat.completion",
  "model": "x-ai/grok-4.7",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "```python\nwith open(path) as f:\n    for line in f:\n        process(line)\n```\n\nIterating the file object yields one line at a time, so the whole 3 GB file is…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 230,
    "completion_tokens_details": {
      "reasoning_tokens": 181
    },
    "prompt_tokens": 1256,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 1152
    },
    "total_tokens": 1486
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $2.00 |
| Output | $6.00 |
| Cached input (read) | $0.50 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Grok 4.6](/models/x-ai/grok-4.6): the previous flagship at the same price and speed, with lower scores on every benchmark xAI published for 4.7
- [Grok 4.5](/models/x-ai/grok-4.5): earlier coding model with cheaper cached input ($0.30 vs $0.50 per 1M) and no `xhigh` effort
- [Grok 4.3](/models/x-ai/grok-4.3): 1M context at lower prices, and the only one of these that can turn reasoning off

---
Machine-readable: [`catalog/models/x-ai/grok-4.7.json`](../../../catalog/models/x-ai/grok-4.7.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-4.7
