# Google: Gemini 4 Neon API: pricing, parameters and code examples

`google/gemini-4-neon` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $3 input / $15 output per 1M tokens · **Modes:** sync

Gemini 4 Neon is a fast, mid-priced model in Google's Gemini 4 family, released on November 18, 2026. Google built it for coding and agentic work, including repository and terminal coding and web development. It accepts text, image, video, audio and PDF input with a 1M-token context window, supports adjustable reasoning effort, and supports function calling and structured output.

## Pricing

- Input **$3** / output **$15** per 1M tokens (USD)
- cache read multiplier: 0.05

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-4-neon", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-4-neon', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-4-neon", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-4-neon", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `audio_input`, `reasoning`, `structured_output`, `function_calling`
## Details

Gemini 4 Neon is the middle model of Google's Gemini 4 family, released on November 18, 2026. Google says it is "built for complex coding, analytical reasoning, and production-grade enterprise workflows" and that "Neon balances depth and efficiency", sitting between Carbon for the hardest long-horizon work and Hydrogen for fast everyday execution. The model card says it is adapted from Gemini 4 Carbon.

### Model specs

| Spec | Value |
|---|---|
| Developer | Google DeepMind |
| Released | November 18, 2026 |
| Status | Stable |
| Based on | Gemini 4 Carbon |
| Input | Text, images, audio, video, PDF |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Knowledge cutoff | March 2026 |
| Thinking | Levels `low`, `medium`, `high` and `xhigh`; default `high` |
| Vendor model ID | `gemini-4-neon` |

### Key capabilities

These points come from Google's Neon launch post, the Gemini 4 Neon model card and the Gemini API model page.

- **Agentic coding.** The model card reports 65.4% on CursorBench 4.1 (Claude Opus 5.5: 58.1%), 65.2% on Terminal-bench 4.1 and 39.0% on SWE-sweep with its provider harness.
- **General intelligence at lower cost.** Google reports 61 on the Artificial Analysis Intelligence Index at `xhigh`, and says Neon costs 32% less per task than Carbon at `high`.
- **Knowledge work.** 56.3% on Zapier's AutomationBench and 75.8% on Agents' Last Exam v1.1, plus first place on Vals Legal Research Bench and Tax Agent Bench per Google.
- **Science and math.** 84.0% on RiemannBench and 71.3% on HLE-Diamond.
- **Long context.** 95.2% on GraphWalks BFS at 256K to 1M tokens.
- **Secure code.** Google says Neon writes more secure code than Carbon on all three AutoBaxBench tiers and scores 90.5% on SEC-bench Pro.

### When to use it

- Multi-file debugging and refactoring with targeted edits.
- Long, tool-heavy agent sessions, either alone or as the orchestrator directing Gemini 4 Hydrogen subagents, as Google describes.
- Turning spreadsheets, PDFs, charts, audio and video into structured deliverables.
- Legal, tax, finance and science reasoning where you want most of Carbon's quality at lower cost.
- For the hardest long-horizon projects Google points to Gemini 4 Carbon; for cheap fast execution, Gemini 4 Hydrogen.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="google/gemini-4-neon",
    messages=[{"role": "user", "content": "Refactor this Express route handler into a service layer and a thin controller, keeping the public API unchanged."}],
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
| Reasoning | By default | A short logic puzzle used 156 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "Give three short bullet points on when to split a monolithic Express app into separate services." through Chat Completions, trimmed.

```json
{
  "id": "828b9f99-4fe5…",
  "object": "chat.completion",
  "model": "google/gemini-4-neon",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "* **Independent Scaling:** Specific endpoints (like CPU-heavy tasks) bottleneck the Node.js event loop or require scaling separately from the rest of the…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 535,
    "completion_tokens_details": {
      "reasoning_tokens": 449
    },
    "prompt_tokens": 83,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 618
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $3.00 |
| Output | $15.00 |
| Cached input (read) | $0.15 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Gemini 4 Carbon](/models/google/gemini-4-carbon): the larger Gemini 4 model Neon is adapted from, for the hardest long-horizon work
- [Gemini 4 Hydrogen](/models/google/gemini-4-hydrogen): the faster, cheaper Gemini 4 model Google pairs with Neon as a subagent
- [Gemini 3.8 Flash](/models/google/gemini-3.8-flash): the previous-generation Flash model at a lower price

---
Machine-readable: [`catalog/models/google/gemini-4-neon.json`](../../../catalog/models/google/gemini-4-neon.json) · Store page: https://www.sandbase.ai/model/google/gemini-4-neon
