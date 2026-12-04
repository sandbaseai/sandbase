# OpenAI: GPT-5.3-Codex API: pricing, parameters and code examples

`openai/gpt-5.3-codex` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.75 input / $14 output per 1M tokens · **Modes:** sync

GPT-5.3-Codex is OpenAI's agentic coding model announced in February 2026, optimized for Codex and similar environments, with text and image input and text output. OpenAI called it its most capable agentic coding model at release and says it extends Codex from writing and reviewing code to most tasks developers and professionals do on a computer. It supports low to extra-high reasoning effort and suits long-running coding, debugging and computer-use agents.

## Pricing

- Input **$1.75** / output **$14** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-5.3-codex", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-5.3-codex', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-5.3-codex", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-5.3-codex", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-5.3-Codex is OpenAI's agentic coding model announced on February 5, 2026 and released to the Responses API on February 24, 2026. OpenAI called it "the most capable agentic coding model to date" and said it combines GPT-5.2-Codex's coding performance with GPT-5.2's reasoning and professional knowledge in one model that is also 25% faster. OpenAI has since deprecated it in favor of GPT-6.2 Sol.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | February 24, 2026 (API; announced February 5, 2026) |
| Status | Deprecated; OpenAI shuts it down on April 1, 2027 and recommends `gpt-6.2-sol` |
| Input | Text, images |
| Output | Text |
| Context window | 400,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | August 31, 2025 |
| Thinking | `reasoning.effort`: `low`, `medium`, `high`, `xhigh` |
| Vendor model ID | `gpt-5.3-codex` |

### Key capabilities

These points come from OpenAI's GPT-5.3-Codex announcement and model page.

- **Coding benchmarks.** At `xhigh` effort OpenAI reports 56.8% on SWE-Bench Pro (Public) and 77.3% on Terminal-Bench 2.0, against 56.4% and 64.0% for GPT-5.2-Codex.
- **Much stronger computer use.** 64.7% on OSWorld-Verified, up from 38.2% for GPT-5.2-Codex.
- **Work beyond code.** OpenAI says Codex goes "from an agent that can write and review code to an agent that can do nearly anything developers and professionals can do on a computer." It scored 70.9% wins or ties on GDPval, matching GPT-5.2.
- **Steerable while working.** In Codex, users can ask questions and redirect it mid-task without losing context. OpenAI calls it its "first model that was instrumental in creating itself."

### When to use it

- Long-running coding tasks in Codex or a similar agent harness.
- Building and iterating on apps or games over many turns.
- Software-lifecycle work around the code, such as debugging, deploying, monitoring and writing tests.
- OpenAI has deprecated GPT-5.3-Codex and names GPT-6.2 Sol as the replacement.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-5.3-codex",
    messages=[{"role": "user", "content": "Write a pytest test that fails if parse_date('2026-02-30') does not raise ValueError, then implement parse_date to make it pass."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature` and `seed`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | Yes | Off at `reasoning_effort: "low"`; at `high` a short logic puzzle used 47 reasoning tokens. |

### Example response

Real response to "In a git repo, which single command lists the commits on my current branch that are not on main? Give the command and one sentence explaining it." through Chat Completions, trimmed.

```json
{
  "id": "2818410c-c46d…",
  "object": "chat.completion",
  "model": "openai/gpt-5.3-codex",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "```bash\ngit log --oneline main..HEAD\n```\n\nThis shows commits reachable from your current branch (`HEAD`) that are not reachable from `main`, i.e., the commits…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 93,
    "completion_tokens_details": {
      "reasoning_tokens": 44
    },
    "prompt_tokens": 36,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 129
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $1.75 |
| Output | $14.00 |
| Cached input (read) | $0.175 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-6.2 Sol](/models/openai/gpt-6.2-sol): OpenAI's recommended replacement after deprecation.
- [GPT-5.1-Codex](/models/openai/gpt-5.1-codex): an earlier Codex model from the GPT-5.1 generation.
- [GPT-5.2](/models/openai/gpt-5.2): the general GPT-5.2 model whose reasoning GPT-5.3-Codex folds in.

---
Machine-readable: [`catalog/models/openai/gpt-5.3-codex.json`](../../../catalog/models/openai/gpt-5.3-codex.json) · Store page: https://www.sandbase.ai/model/openai/gpt-5.3-codex
