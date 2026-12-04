# Google: Gemini 4 Carbon API: pricing, parameters and code examples

`google/gemini-4-carbon` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $4 input / $20 output per 1M tokens · **Modes:** sync

Gemini 4 Carbon is Google's most capable Gemini 4 model, released on November 10, 2026 and positioned above Gemini 4 Argon. Google built it for long-horizon agentic work such as complex software engineering, full-stack web development, scientific research and cybersecurity defense. It accepts text, image, video, audio and PDF input with a 1M-token context window, always reasons before answering with low, medium or high effort, and supports function calling and structured output.

## Pricing

- Input **$4** / output **$20** per 1M tokens (USD)
- cache read multiplier: 0.05

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-4-carbon", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-4-carbon', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-4-carbon", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-4-carbon", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `audio_input`, `reasoning`, `structured_output`, `function_calling`
## Details

Gemini 4 Carbon is the most capable model in Google's Gemini 4 family, generally available since November 10, 2026 after an October 28 preview for cyber defenders. Google calls it "our strongest model with frontier performance in cybersecurity capabilities" and says it is "built for tasks that test the limits of a model's intelligence." The model card says it is based on Gemini 4 Argon and spends more thinking tokens than Argon, and Google now routes Argon API calls to Carbon.

### Model specs

| Spec | Value |
|---|---|
| Developer | Google DeepMind |
| Released | November 10, 2026 (general availability) |
| Status | Stable |
| Based on | Gemini 4 Argon |
| Input | Text, images, audio, video, PDF |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Knowledge cutoff | March 2026 |
| Thinking | Always on; levels `low`, `medium` and `high` |
| Vendor model ID | `gemini-4-carbon` |

### Key capabilities

These points come from Google's launch posts, the Gemini 4 Carbon model card and the Gemini API model page.

- **Long-horizon agentic coding.** Google built Carbon for "sustained agentic workflows" such as multi-package migrations and root-causing bugs across large codebases. The model card reports 65.2% on Terminal-Bench 4.0 (Gemini 4 Argon: 57.1%) and 9.6% on SWE-sweep (Argon: 4.3%).
- **General intelligence.** The model card lists 59 on the Artificial Analysis Intelligence Index v5.0, against 50 for Gemini 4 Argon and 58 for Claude Opus 5.5.
- **Cyber defense.** Google reports 88.2% on SEC-bench Pro, 54.8% on ExploitGym and 71.0% on CWE-bench, with the less restricted cyber variant offered to vetted defenders through Google's Fairwind Program.
- **Long context.** 96.2% on GraphWalks BFS at 256K to 1M tokens, up from 84.2% for Argon.
- **Honesty and safety.** Google says Carbon passed 92% of 375 agentic honesty tasks (Argon: 70%) and had a 0% attack success rate on Gray Swan's indirect prompt injection benchmark.
- **Very long outputs.** Synchronous calls return up to 65,536 tokens by default; Google's long decode mode allows up to 1M tokens of combined input and output.

### When to use it

- Hard, multi-step coding and debugging, architecture redesigns and cross-subsystem root-cause work, as Google recommends.
- Open-ended scientific research and math or physics reasoning.
- Accuracy-sensitive knowledge work: legal and financial document analysis, spreadsheets and reports.
- The coordinating or auditing role in a multi-agent setup, with a faster model running the workers.
- Google says Argon-class work fits most software engineering; for faster, cheaper turns pick Gemini 4 Neon or Gemini 4 Hydrogen.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="google/gemini-4-carbon",
    messages=[{"role": "user", "content": "Find the root cause of a race condition where two workers both process the same job from a Postgres-backed queue, and propose a fix."}],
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
| Reasoning | Yes | Off at `reasoning_effort: "low"`; at `high` a short logic puzzle used 422 reasoning tokens. |

### Example response

Real response to "In two sentences, explain why SELECT ... FOR UPDATE SKIP LOCKED prevents two queue workers from claiming the same row." through Chat Completions, trimmed.

```json
{
  "id": "ecbfa7ce-9b83…",
  "object": "chat.completion",
  "model": "google/gemini-4-carbon",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "`FOR UPDATE` acquires an exclusive row-level lock on the selected rows for the duration of the transaction, preventing other workers from modifying or locking…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 66,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 86,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 152
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $4.00 |
| Output | $20.00 |
| Cached input (read) | $0.20 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Gemini 4 Argon](/models/google/gemini-4-argon): the model Carbon is based on; Google now routes Argon calls to Carbon
- [Gemini 4 Neon](/models/google/gemini-4-neon): the mid-tier Gemini 4 model, faster and about 25% cheaper per token than Carbon
- [Gemini 4 Hydrogen](/models/google/gemini-4-hydrogen): the fast Gemini 4 model Google pairs with Carbon as a worker agent

---
Machine-readable: [`catalog/models/google/gemini-4-carbon.json`](../../../catalog/models/google/gemini-4-carbon.json) · Store page: https://www.sandbase.ai/model/google/gemini-4-carbon
