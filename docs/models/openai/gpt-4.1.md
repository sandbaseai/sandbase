# OpenAI: GPT-4.1 API: pricing, parameters and code examples

`openai/gpt-4.1` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $8 output per 1M tokens · **Modes:** sync

GPT-4.1 is OpenAI's flagship non-reasoning model in the GPT-4.1 series, released in April 2025 alongside GPT-4.1 mini and nano, with text and image input and text output. OpenAI positions it for instruction following, tool calling and coding, with improved long-context comprehension across its 1M-token window and low latency because it skips a separate reasoning step. Pick it over the mini and nano tiers when output quality matters more than speed; OpenAI suggests GPT-5-class models for the most complex tasks.

## Pricing

- Input **$2** / output **$8** per 1M tokens (USD)
- cache read multiplier: 0.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-4.1", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-4.1', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-4.1", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-4.1", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `structured_output`, `function_calling`
## Details

GPT-4.1 is the flagship of OpenAI's GPT-4.1 series, launched in the API on April 14, 2025 alongside GPT-4.1 mini and GPT-4.1 nano. OpenAI's model page calls it the "Smartest non-reasoning model" and says it "excels at instruction following and tool calling, with broad knowledge across domains." It reads up to about 1M tokens of context and was released only in the API, not in ChatGPT.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | April 14, 2025 |
| Status | Deprecated; OpenAI shuts down `gpt-4.1-2025-04-14` on January 14, 2027 and recommends `gpt-6-luna` |
| Input | Text, images |
| Output | Text |
| Context window | 1,047,576 tokens |
| Max output | 32,768 tokens per request (`max_tokens`) |
| Knowledge cutoff | June 1, 2024 |
| Thinking | None; it is a non-reasoning model |
| Vendor model ID | `gpt-4.1` (snapshot `gpt-4.1-2025-04-14`) |

### Key capabilities

These points come from OpenAI's GPT-4.1 announcement and the GPT-4.1 model page.

- **Coding and code diffs.** 54.6% on SWE-bench Verified, against 33.2% for GPT-4o (2024-11-20). OpenAI trained it to follow diff formats more reliably, and its internal eval saw extraneous code edits drop from 9% with GPT-4o to 2%.
- **Instruction following.** 38.3% on Scale's MultiChallenge, 10.5 points above GPT-4o, and 87.4% on IFEval against 81.0%. OpenAI notes that it "can be more literal," so prompts should be explicit and specific.
- **Long context.** It handles 1M tokens and scored 72.0% on the Video-MME long, no-subtitles category, 6.7 points above GPT-4o. OpenAI measured about fifteen seconds to first token at 128,000 tokens and about a minute at 1M.
- **API features.** Streaming, function calling, Structured Outputs, fine-tuning and predicted outputs are supported.

### When to use it

- Agents and tool-calling flows that need a fast answer without a reasoning step.
- Editing large files through diffs instead of full rewrites.
- Questions over long documents or whole codebases that fit in about 1M tokens.
- Pipelines with strict format, ordering or negative instructions.
- OpenAI's model page says "we recommend starting with GPT-5 for complex tasks," and OpenAI's deprecations page names GPT-6 Luna as the replacement for this snapshot.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-4.1",
    messages=[{"role": "user", "content": "Rename the function getData to fetchUserProfile in this snippet and return only a unified diff: def getData(uid): return db.get(uid)"}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p` and `seed`.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | No | It is not a reasoning model; `reasoning_tokens` is always 0. |

### Example response

Real response to "Reply in exactly three bullet points, each under ten words: what are the main risks of storing passwords in plain text?" through Chat Completions, trimmed.

```json
{
  "id": "ee24b383-43e8…",
  "object": "chat.completion",
  "model": "openai/gpt-4.1",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "- Easy for attackers to steal all user credentials  \n- No protection if database is breached  \n- Violates basic cybersecurity best practices"
      }
    }
  ],
  "usage": {
    "completion_tokens": 25,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 31,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 56
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $2.00 |
| Output | $8.00 |
| Cached input (read) | $0.50 |

### Related models

- [GPT-4.1 Mini](/models/openai/gpt-4.1-mini): the mid-size GPT-4.1 tier with lower latency and price.
- [GPT-4.1 Nano](/models/openai/gpt-4.1-nano): the smallest GPT-4.1 tier for classification and autocompletion.
- [GPT-4o](/models/openai/gpt-4o): the previous generation, with a 128,000-token context window.

---
Machine-readable: [`catalog/models/openai/gpt-4.1.json`](../../../catalog/models/openai/gpt-4.1.json) · Store page: https://www.sandbase.ai/model/openai/gpt-4.1
