# MiniMax: MiniMax M2.5 API: pricing, parameters and code examples

`minimax/minimax-m2.5` · LLM · Minimax · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.3 input / $1.2 output per 1M tokens · **Modes:** sync

MiniMax-M2.5 is a MiniMax M2-series language model released in February 2026 for real-world productivity, trained with reinforcement learning across hundreds of thousands of complex real-world environments. MiniMax highlights coding across more than ten languages and the full development lifecycle, planning projects like a software architect before writing code, plus agentic search, tool use and office work. MiniMax now lists it as a legacy model behind M2.7 and M3.

## Pricing

- Input **$0.3** / output **$1.2** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "minimax/minimax-m2.5", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='minimax/minimax-m2.5', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "minimax/minimax-m2.5", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "minimax/minimax-m2.5", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `reasoning`, `structured_output`, `function_calling`
## Details

MiniMax M2.5 is a text model in MiniMax's M2 series, released on February 12, 2026 and "extensively trained with reinforcement learning in hundreds of thousands of complex real-world environments." MiniMax positions it as "SOTA in coding, agentic tool use and search, office work" and as "the first frontier model where users do not need to worry about cost." MiniMax retired it on its own API on November 18, 2026.

### Model specs

| Spec | Value |
|---|---|
| Developer | MiniMax |
| Released | February 12, 2026 |
| Status | Retired by MiniMax on November 18, 2026; closed to new MiniMax users from October 19, 2026. Successors: MiniMax M2.7, then MiniMax M3.1 Flash |
| Parameters / architecture | 229B parameters, mixture of experts |
| Input | Text |
| Output | Text |
| Context window | 204,800 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |
| License | Open weights, Modified-MIT |
| Vendor model ID | `MiniMax-M2.5`, `MiniMax-M2.5-highspeed` |

### Key capabilities

These points come from MiniMax's M2.5 announcement and Hugging Face model card.

- **Coding.** 80.2% on SWE-Bench Verified and 51.3% on Multi-SWE-Bench. On the Droid harness it scored 79.7 versus 78.9 for Opus 4.6.
- **Plans before coding.** MiniMax says that "before writing any code, M2.5 actively decomposes and plans the features, structure, and UI design", across more than ten languages including Go, Rust, Kotlin and TypeScript.
- **Search and tools.** 76.3% on BrowseComp with context management, and about 20% fewer search rounds than M2.1.
- **Low cost and speed.** MiniMax says it runs at 100 tokens per second on the faster variant and that an hour of continuous output costs about $1. SWE-Bench Verified runs finished 37% faster than M2.1.
- **Office work.** An average 59.0% win rate on GDPval-MM for Word, PowerPoint and Excel financial modeling tasks.

### When to use it

- Full-cycle software projects, from system design and environment setup to feature development.
- Agentic search and tool use where cost per task matters.
- Word, PowerPoint and Excel tasks such as financial models.
- MiniMax has retired M2.5 and marks MiniMax M2.7 as its newer version; plan traffic now goes to MiniMax M3.1 Flash.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="minimax/minimax-m2.5",
    messages=[{"role": "user", "content": "Design the database schema and REST endpoints for a small library-lending app, then write the models in Python."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `top_k`, `frequency_penalty`, `presence_penalty`, `seed` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | No | `response_format` with a JSON schema was accepted but ignored; the model answered in prose. Describe the JSON in the prompt instead. |
| Image input | No | Text-only model. |
| Reasoning | By default | The reasoning comes back inside `content`, wrapped in `<think>…</think>` before the answer, and `reasoning_tokens` reports 0. Strip the block before showing or parsing the answer. |

### Example response

Real response to "Before writing any code, outline in at most four short lines how you would structure a command-line to-do app in Go: packages, data storage and the main commands." through Chat Completions, trimmed, with the `<think>` block removed.

```json
{
  "id": "38842781-f45d…",
  "object": "chat.completion",
  "model": "minimax/minimax-m2.5",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "`cmd/cli` – CLI entry, flag/arg parsing, command dispatch  \n`internal/task` – task model and business logic (add, complete, delete)  \n`internal/storage` –…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 511,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 77,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 14
    },
    "total_tokens": 588
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.30 |
| Output | $1.20 |
| Cached input (read) | $0.03 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [MiniMax M2.7](/models/minimax/minimax-m2.7): its direct successor in the M2 series, stronger on production debugging
- [MiniMax M3.1 Flash](/models/minimax/minimax-m3.1-flash): MiniMax's current low-cost model, with images, video and 1M context

---
Machine-readable: [`catalog/models/minimax/minimax-m2.5.json`](../../../catalog/models/minimax/minimax-m2.5.json) · Store page: https://www.sandbase.ai/model/minimax/minimax-m2.5
