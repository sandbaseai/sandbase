# Google: Gemini 3.5 Flash API: pricing, parameters and code examples

`google/gemini-3.5-flash` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.5 input / $9 output per 1M tokens · **Modes:** sync

Gemini 3.5 Flash is the Flash model of Google's Gemini 3.5 family, introduced at Google I/O in May 2026. Google positions it as delivering frontier-level intelligence at Flash speed, built for sub-agent deployment, multi-step workflows and long-horizon tasks at scale, and particularly effective in rapid agentic loops with complex coding iterations. It takes text, image, video, audio and PDF input with text output; Google's model list now labels it a legacy Flash model behind 3.6, 3.7 and 3.8 Flash.

## Pricing

- Input **$1.5** / output **$9** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-3.5-flash", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-3.5-flash', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-3.5-flash", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-3.5-flash", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `audio_input`, `reasoning`, `structured_output`, `function_calling`
## Details

Gemini 3.5 Flash is the first model of Google's Gemini 3.5 family, announced and made generally available at Google I/O on May 19, 2026. Google's model card calls it "the next iteration in the Gemini 3 series of highly-capable, natively multimodal, reasoning models", and Google's launch post calls it "our strongest agentic and coding model yet", with "intelligence that rivals large flagship models." Google has since replaced it with Gemini 3.6 Flash: its model docs mark 3.5 Flash as deprecated and route Gemini API calls for `gemini-3.5-flash` to `gemini-3.6-flash`.

### Model specs

| Spec | Value |
|---|---|
| Developer | Google DeepMind |
| Released | May 19, 2026 |
| Status | Deprecated by Google; successor is Gemini 3.6 Flash |
| Input | Text, images, audio, video, PDF |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 65,536 tokens |
| Thinking | Always on; Google's developer guide lists levels `MINIMAL`, `LOW`, `MEDIUM` and `HIGH`, default `MEDIUM` |
| Based on | Gemini 3 Flash |

### Key capabilities

These points come from Google's launch post, model card and developer guide.

- **Agents and coding.** Google built it for "sub-agent deployment, problem solving, and rapid agentic loops at scale" and "iterative coding cycles, rapid exploration, and prototyping." The model card reports 76.2% on Terminal-bench 2.1 (Gemini 3 Flash: 58.0%), 55.1% on SWE-Bench Pro and 83.6% on MCP Atlas.
- **Speed and cost.** Google says it is 4 times faster than other frontier models in output tokens per second, and often finishes long tasks "at less than half the cost of other frontier models."
- **Multimodal understanding.** 84.2% on CharXiv Reasoning and 83.6% on MMMU-Pro.
- **Long context.** 77.3% on MRCR v2 at 128K and 26.6% at 1M tokens.
- **Thought preservation.** The developer guide says the model keeps its intermediate reasoning across multi-turn conversations automatically.

### When to use it

- The "workhorse" model of an agent pipeline: execution steps, tool calls and intermediate reasoning, as Google's developer guide puts it.
- Coding loops with many fast iterations, and multi-step workflows under supervision.
- Requests that mix long documents, images, audio or video with text.
- For new projects, start with [Gemini 3.6 Flash](/models/google/gemini-3.6-flash) or [Gemini 3.8 Flash](/models/google/gemini-3.8-flash), which Google now recommends.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="google/gemini-3.5-flash",
    messages=[{"role": "user", "content": "Plan the steps to add a NOT NULL column to a large Postgres table without downtime."}],
    max_tokens=2048,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `seed` and `stop`. Google no longer recommends changing `temperature`, `top_p` or `top_k` on Gemini 3 models. Leave room in `max_tokens` for reasoning tokens: even short answers used several hundred.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with a `data:` URI or an https URL. An image URL that cannot be fetched gives an empty answer instead of an error. |
| Reasoning | By default | A three-step planning answer used 1,105 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number of tokens on a short puzzle. The reasoning text is not returned. |

### Example response

Real response to 'Break "add a NOT NULL column to a large Postgres table without downtime" into three numbered steps, one line each.' through Chat Completions, trimmed.

```json
{
  "id": "aa6a4d22-5228…",
  "object": "chat.completion",
  "model": "google/gemini-3.5-flash",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "1. Add the new column as nullable to prevent long-held exclusive table locks during the initial schema change.\n2. Backfill the data for the new column in…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 1188,
    "completion_tokens_details": {
      "reasoning_tokens": 1105
    },
    "prompt_tokens": 24,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 1212
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $1.50 |
| Output | $9.00 |
| Cached input (read) | $0.15 |

Reasoning tokens are part of `completion_tokens` and are billed at the output price.

### Related models

- [Gemini 3.6 Flash](/models/google/gemini-3.6-flash): the model Google now routes 3.5 Flash calls to.
- [Gemini 3.8 Flash](/models/google/gemini-3.8-flash): Google's current Flash model.
- [Gemini 3.5 Flash-Lite](/models/google/gemini-3.5-flash-lite): the lower-cost model of the same generation.

---
Machine-readable: [`catalog/models/google/gemini-3.5-flash.json`](../../../catalog/models/google/gemini-3.5-flash.json) · Store page: https://www.sandbase.ai/model/google/gemini-3.5-flash
