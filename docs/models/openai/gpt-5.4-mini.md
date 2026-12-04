# OpenAI: GPT-5.4 Mini API: pricing, parameters and code examples

`openai/gpt-5.4-mini` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.75 input / $4.5 output per 1M tokens · **Modes:** sync

GPT-5.4 mini is the smaller, faster tier of OpenAI's GPT-5.4 family, released in March 2026 with text and image input and text output. OpenAI describes it as its strongest mini model at release for coding, computer use and subagents, bringing much of GPT-5.4's capability to high-volume workloads at more than twice the speed of GPT-5 mini. Pick it over full GPT-5.4 for responsive coding assistants and agent fleets, and over nano when tasks need computer use.

## Pricing

- Input **$0.75** / output **$4.5** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-5.4-mini", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-5.4-mini', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-5.4-mini", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "openai/gpt-5.4-mini", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

GPT-5.4 mini is the smaller, faster tier of OpenAI's GPT-5.4 family, released on March 17, 2026 together with GPT-5.4 nano. OpenAI calls it "our strongest mini model yet for coding, computer use, and subagents" and says it "brings the strengths of GPT-5.4 to a faster, more efficient model designed for high-volume workloads." OpenAI says it runs more than twice as fast as GPT-5 mini.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | March 17, 2026 |
| Input | Text, images |
| Output | Text |
| Context window | 400,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | August 31, 2025 |
| Thinking | Reasoning effort `none` (default), `low`, `medium`, `high`, `xhigh` |
| Vendor model ID | `gpt-5.4-mini` (snapshot `gpt-5.4-mini-2026-03-17`) |

### Key capabilities

These points come from OpenAI's GPT-5.4 mini and nano announcement and API model docs.

- **Fast coding loops.** OpenAI recommends it for "targeted edits, codebase navigation, front-end generation, and debugging loops with low latency." It reports 54.4% on SWE-Bench Pro, against 57.7% for GPT-5.4 and 45.7% for GPT-5 mini.
- **Subagents.** OpenAI describes systems where "larger models decide what to do and smaller models execute quickly at scale," with mini as the executor. It reports 42.9% on Toolathlon (GPT-5 mini: 26.9%).
- **Computer use.** OpenAI says it can "quickly interpret screenshots of dense user interfaces." It scores 72.1% on OSWorld-Verified, close to GPT-5.4's 75.0% and well above GPT-5 mini's 42.0%.
- **Speed over its predecessor.** OpenAI says it improves on GPT-5 mini in coding, reasoning, multimodal work and tool use "while running more than 2x faster."
- **Full tool support.** In the Responses API it supports function calling, web search, file search, tool search, code interpreter, hosted shell, apply patch, skills, computer use and MCP.

### When to use it

- Responsive coding assistants that make targeted edits and run tight debugging loops.
- Subagents that carry out steps planned by a larger model such as GPT-5.4.
- Computer-use agents that read screenshots of busy interfaces at high volume.
- For very long inputs, GPT-5.4 is much stronger: OpenAI reports 79.3% on MRCR v2 at 128K to 256K tokens against 33.6% for mini.
- For classification, extraction and ranking where cost matters most, OpenAI points to GPT-5.4 nano.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-5.4-mini",
    messages=[{"role": "user", "content": "Split this task into subtasks a coding agent can run in parallel: add a dark mode toggle to a React settings page, persist the choice, and update the tests."}],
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
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 14 reasoning tokens at `low` and 21 at `high`. |

### Example response

Real response to "You are a planner for subagents. Break the task 'publish a weekly sales report from a CSV file' into at most four numbered steps, each a single short line." through Chat Completions, trimmed.

```json
{
  "id": "9be8bad7-bd64…",
  "object": "chat.completion",
  "model": "openai/gpt-5.4-mini",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "1. Load and validate the CSV sales data.\n2. Aggregate the weekly sales metrics.\n3. Generate the report in the required format.\n4. Publish or send the completed report."
      }
    }
  ],
  "usage": {
    "completion_tokens": 41,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 41,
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
| Input | $0.75 |
| Output | $4.50 |
| Cached input (read) | $0.075 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-5.4](/models/openai/gpt-5.4): the full GPT-5.4 model, stronger on long context and terminal tasks but slower
- [GPT-5.4 Nano](/models/openai/gpt-5.4-nano): the smallest GPT-5.4 tier, API-only, for classification, extraction and ranking
- [GPT-5 Mini](/models/openai/gpt-5-mini): the earlier mini model that GPT-5.4 mini outperforms at similar latency

---
Machine-readable: [`catalog/models/openai/gpt-5.4-mini.json`](../../../catalog/models/openai/gpt-5.4-mini.json) · Store page: https://www.sandbase.ai/model/openai/gpt-5.4-mini
