# Google: Gemini 3.7 Flash API: pricing, parameters and code examples

`google/gemini-3.7-flash` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.5 input / $7.5 output per 1M tokens · **Modes:** sync

Gemini 3.7 Flash is a natively multimodal reasoning model in Google's Gemini 3 Flash line, released in August 2026, three weeks after 3.6 Flash. Google positions it as an everyday driver for developers, with improvements in software engineering, knowledge work, web development, instruction following and tool calling. It takes text, image, video, audio and PDF input and returns text; Gemini 3.8 Flash, released in September 2026, has since succeeded it as Google's top Flash model.

## Pricing

- Input **$1.5** / output **$7.5** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-3.7-flash", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-3.7-flash', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-3.7-flash", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-3.7-flash", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `audio_input`, `reasoning`, `structured_output`, `function_calling`
## Details

Gemini 3.7 Flash is a Gemini 3 Flash model released on August 13, 2026, three weeks after 3.6 Flash. Google called it "our most intelligent workhorse model yet for coding and agents" and said "a more disciplined execution means less manual oversight and fewer retries." Google has since deprecated it: it is no longer selectable in AI Studio, and Gemini API calls to `gemini-3.7-flash` are routed automatically to Gemini 3.8 Flash.

### Model specs

| Spec | Value |
|---|---|
| Developer | Google DeepMind |
| Released | August 13, 2026 |
| Status | Deprecated; calls route to Gemini 3.8 Flash |
| Based on | Gemini 3.6 Flash |
| Input | Text, images, audio, video, PDF |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Knowledge cutoff | March 2026 |
| Thinking | Levels `low`, `medium` and `high`; `minimal` returns an error |
| Vendor model ID | `gemini-3.7-flash` |

### Key capabilities

These points come from Google's launch post, the Gemini 3.7 Flash model card and the Gemini API model page.

- **Coding.** Google reports 43.6% on FrontierCode 1.1 (3.6 Flash: 34.4%), 65.3% on DeepSWE v1.1 (3.6 Flash: 49.0%) and 1588 Elo on WebDev Arena.
- **Business automation.** 30.4% on AutomationBench against 17.0% for 3.6 Flash.
- **Document-heavy work.** 34.0% on GDP.pdf (3.6 Flash: 22.0%) and 90.7% on Harvey LAB-AA.
- **Agentic video and long context.** The model card adds support for agentic video understanding; it reports 85.4% on LVBench and 97.0% on GDM-MRCR v2 at 128K.

### When to use it

- Debugging, issue resolution and production code where an existing integration already targets `gemini-3.7-flash`.
- UI generation that matches a reference screenshot or design system.
- Document work in finance, law and biosciences.
- Requests to this ID now run on Gemini 3.8 Flash in Google's API, so plan new work on Gemini 3.8 Flash directly.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="google/gemini-3.7-flash",
    messages=[{"role": "user", "content": "Generate a responsive pricing-card component in React and Tailwind that matches this description: three tiers, the middle one highlighted."}],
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
| Reasoning | By default | A short logic puzzle used 284 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "List the Tailwind utility classes you would use to center a card horizontally and give it a soft shadow, in one line." through Chat Completions, trimmed.

```json
{
  "id": "9908d06b-9585…",
  "object": "chat.completion",
  "model": "google/gemini-3.7-flash",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "`mx-auto shadow-md`"
      }
    }
  ],
  "usage": {
    "completion_tokens": 607,
    "completion_tokens_details": {
      "reasoning_tokens": 593
    },
    "prompt_tokens": 24,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 631
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $1.50 |
| Output | $7.50 |
| Cached input (read) | $0.15 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Gemini 3.8 Flash](/models/google/gemini-3.8-flash): Google's replacement, which now serves 3.7 Flash API calls
- [Gemini 3.6 Flash](/models/google/gemini-3.6-flash): the model 3.7 Flash is based on, still supported
- [Gemini 4 Hydrogen](/models/google/gemini-4-hydrogen): the Gemini 4 Flash-class option for new projects

---
Machine-readable: [`catalog/models/google/gemini-3.7-flash.json`](../../../catalog/models/google/gemini-3.7-flash.json) · Store page: https://www.sandbase.ai/model/google/gemini-3.7-flash
