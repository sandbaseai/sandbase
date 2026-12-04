# OpenAI: GPT-6 Sol API: pricing, parameters and code examples

`openai/gpt-6-sol` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $10 output per 1M tokens · **Modes:** sync

GPT-6 Sol is the middle tier of OpenAI's GPT-6 reasoning family, released in September 2026 alongside GPT-6 Luna and built, according to OpenAI, for complex coding and agentic workflows, with text and image input. It was trained with methods similar to GPT-6 Astra to bring much of Astra's capability to a faster tier. OpenAI's docs now point to GPT-6.1 Sol as the updated Sol model, so this entry mainly suits workloads already validated on GPT-6 Sol.

## Pricing

- Input **$2** / output **$10** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-6-sol", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-6-sol', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-6-sol", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-6-sol", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-6 Sol is the middle tier of OpenAI's GPT-6 family, released on September 22, 2026 together with GPT-6 Luna, a few weeks after GPT-6 Astra. OpenAI says it trained Sol and Luna "with similar methods as GPT-6 Astra" and that Sol offers "approaching Astra-level reliability at much lower cost." The docs describe it as "built to power complex coding and agentic workflows" and now point to GPT-6.1 Sol as the newer Sol model.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | September 22, 2026 |
| Status | Superseded by GPT-6.1 Sol and GPT-6.2 Sol |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | April 20, 2026 |
| Thinking | `reasoning_effort` `none`, `low`, `medium` (default), `high`, `xhigh`, `max` |
| Vendor model ID | `gpt-6-sol` |

### Key capabilities

These points come from OpenAI's GPT-6 Sol and Luna announcement and the model docs page.

- **Agentic automation.** On AutomationBench 1.0.6 at `xhigh` it scores 33.2%, compared with 30.3% for GPT-6 Astra at `low` effort, which OpenAI says costs 3.9 times as much per task.
- **Software engineering.** On DeepSWE v1.1 at `max` it scores 68.8%, against 69.9% for Claude Fable 5 at `xhigh`, at about 80% lower cost per task according to OpenAI.
- **Computer use.** It scores 60.5% on OSWorld 2.0 offline at `xhigh` (Claude Opus 5 at medium: 60.3%) and 56.4% on Agents' Last Exam V1 at `max`.
- **Factuality.** OpenAI says it makes about half the mistakes of GPT-5.6 Sol on its internal factuality evaluation, close to GPT-6 Astra.
- **Effort changes mid-conversation.** OpenAI says developers can change reasoning effort during a conversation without losing cached context.

### When to use it

- Coding and agent workflows that are already tested and pinned on `gpt-6-sol`.
- Function calling over Chat Completions, which the docs allow only with `reasoning_effort` set to `none`.
- For new projects, OpenAI's docs direct you to GPT-6.1 Sol, and GPT-6.2 Sol is newer still at the same input and output price.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-6-sol",
    messages=[{"role": "user", "content": "Review this contract clause for risks to the customer and suggest a fairer wording."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `seed`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | Not visible | `reasoning_effort` is accepted, but `reasoning_tokens` was 0 on every call, including a harder math question at `high`, and no reasoning text is returned. |

### Example response

Real response to "In two sentences, explain what risk this contract clause creates for the customer: 'Provider may modify these terms at any time by posting the updated terms on its website.'" through Chat Completions, trimmed.

```json
{
  "id": "d4930f53-0b6b…",
  "object": "chat.completion",
  "model": "openai/gpt-6-sol",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "The provider could change the contract without directly notifying the customer or obtaining its consent. The customer may become subject to new fees,…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 43,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 39,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 82
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $2.00 |
| Output | $10.00 |
| Cached input (read) | $0.20 |
| Cache write, 5-minute | $2.50 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-6.1 Sol](/models/openai/gpt-6.1-sol): the upgrade OpenAI's docs point to, with a later knowledge cutoff and no `none` effort
- [GPT-6 Astra](/models/openai/gpt-6-astra): the GPT-6 flagship that Sol was trained to approach
- [GPT-6 Luna](/models/openai/gpt-6-luna): the smaller, faster GPT-6 tier released the same day

---
Machine-readable: [`catalog/models/openai/gpt-6-sol.json`](../../../catalog/models/openai/gpt-6-sol.json) · Store page: https://www.sandbase.ai/model/openai/gpt-6-sol
