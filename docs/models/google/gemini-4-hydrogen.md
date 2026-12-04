# Google: Gemini 4 Hydrogen API: pricing, parameters and code examples

`google/gemini-4-hydrogen` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.5 input / $7.5 output per 1M tokens · **Modes:** sync

Gemini 4 Hydrogen is the high-efficiency model of Google's Gemini 4 family, released on November 12, 2026. Google built it for high-throughput agentic workflows, coding and multi-model routing at lower cost and latency than the larger Gemini 4 models. It accepts text, image, video, audio and PDF input with a 1M-token context window, supports adjustable reasoning effort, and supports function calling and structured output.

## Pricing

- Input **$1.5** / output **$7.5** per 1M tokens (USD)
- cache read multiplier: 0.05

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-4-hydrogen", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-4-hydrogen', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-4-hydrogen", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-4-hydrogen", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `audio_input`, `reasoning`, `structured_output`, `function_calling`
## Details

Gemini 4 Hydrogen is the fast, low-cost model of Google's Gemini 4 family, released on November 12, 2026. Google calls it "our daily driver for agentic workflows" and "the high-efficiency execution engine in multi-model workflows", designed to run on its own or as the worker beside Gemini 4 Carbon or Argon. The model card says it is adapted from Gemini 4 Carbon.

### Model specs

| Spec | Value |
|---|---|
| Developer | Google DeepMind |
| Released | November 12, 2026 |
| Status | Stable |
| Based on | Gemini 4 Carbon |
| Input | Text, images, audio, video, PDF |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Knowledge cutoff | March 2026 |
| Thinking | Levels `low`, `medium`, `high` and `xhigh`; default `high` |
| Vendor model ID | `gemini-4-hydrogen` |

### Key capabilities

These points come from Google's Hydrogen launch post, the Gemini 4 Hydrogen model card and the Gemini API model page.

- **Argon-level intelligence at Flash-like cost.** Google reports 51 on the Artificial Analysis Intelligence Index at the default `high` level, against 50 for Gemini 4 Argon, and 54 at `xhigh`.
- **Repository coding.** 57% on Terminal-Bench 4.1 against 18.2% for Gemini 3.8 Flash, with tasks finished 2.5x faster at `high`; 13.5% on SWE-sweep.
- **Worker agent in multi-model setups.** On Terminal-Bench 4.0, Carbon orchestrating Hydrogen came close to Carbon alone while using 24% less quota and finishing 19% faster, per Google.
- **Knowledge and multimodal work.** 52.3% on Vals Tax Agent Bench, 53.4% on the Multimodal Knowledge Agent benchmark and 66.6% on Chartography.
- **Fewer fabrications.** Google says Hydrogen makes over 5x fewer fabricated claims than Gemini 3.8 Flash on Terminal-Bench 4.1.

### When to use it

- Everyday coding in existing repositories: fixing issues, debugging and answering codebase questions.
- Worker or verifier agents running in parallel under a Carbon or Neon orchestrator.
- Multi-step research and data analysis, and turning PDFs, sheets, audio or video into reports.
- Quick web and UI prototyping.
- Google suggests Hydrogen as a migration path from Gemini 3.8 Flash and earlier Flash models; for harder reasoning choose Gemini 4 Neon or Carbon.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="google/gemini-4-hydrogen",
    messages=[{"role": "user", "content": "This pytest test fails with a KeyError on 'user_id'. Here is the traceback and the function; suggest a minimal fix."}],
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
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 66 reasoning tokens at `low` and 132 at `high`. |

### Example response

Real response to "Write a Python one-liner that safely reads 'user_id' from a dict d and returns None if it is missing." through Chat Completions, trimmed.

```json
{
  "id": "daa1eac1-56cb…",
  "object": "chat.completion",
  "model": "google/gemini-4-hydrogen",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "```python\nuser_id = d.get('user_id')\n```\n\n`dict.get()` returns `None` by default if the key is not found. You can also make the default explicit with…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 288,
    "completion_tokens_details": {
      "reasoning_tokens": 232
    },
    "prompt_tokens": 60,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 348
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $1.50 |
| Output | $7.50 |
| Cached input (read) | $0.075 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Gemini 4 Neon](/models/google/gemini-4-neon): the stronger mid-tier Gemini 4 model, at twice Hydrogen's token price
- [Gemini 4 Carbon](/models/google/gemini-4-carbon): the frontier model Hydrogen is adapted from and often paired with
- [Gemini 3.8 Flash](/models/google/gemini-3.8-flash): the previous Flash model Google compares Hydrogen against

---
Machine-readable: [`catalog/models/google/gemini-4-hydrogen.json`](../../../catalog/models/google/gemini-4-hydrogen.json) · Store page: https://www.sandbase.ai/model/google/gemini-4-hydrogen
