# MiniMax: MiniMax M2.7 API: pricing, parameters and code examples

`minimax/minimax-m2.7` · LLM · Minimax · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.3 input / $1.2 output per 1M tokens · **Modes:** sync

MiniMax-M2.7 is a MiniMax M2-series language model that MiniMax describes as its first model to take part in its own development, building agent harnesses, skills and memory for reinforcement learning experiments. It is positioned for end-to-end software engineering including log analysis, bug troubleshooting and code security, high-fidelity editing in Excel, PowerPoint and Word, and character-consistent interaction. A faster highspeed variant exists, and MiniMax-M3 adds multimodality and longer context.

## Pricing

- Input **$0.3** / output **$1.2** per 1M tokens (USD)
- cache read multiplier: 0.2

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "minimax/minimax-m2.7", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='minimax/minimax-m2.7', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "minimax/minimax-m2.7", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "minimax/minimax-m2.7", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `reasoning`, `structured_output`, `function_calling`
## Details

MiniMax M2.7 is a text model in MiniMax's M2 series, released on March 18, 2026 together with a faster `MiniMax-M2.7-highspeed` variant. MiniMax calls it "our first model deeply participating in its own evolution", having used it to build agent harnesses and run its own reinforcement learning experiments. MiniMax retired it on its own API on November 18, 2026, with MiniMax M3.1 Flash as the redirect target for plan users.

### Model specs

| Spec | Value |
|---|---|
| Developer | MiniMax |
| Released | March 18, 2026 |
| Status | Retired by MiniMax on November 18, 2026; closed to new MiniMax users from October 19, 2026. Successor: MiniMax M3.1 Flash |
| Parameters / architecture | 229B parameters |
| Input | Text |
| Output | Text |
| Context window | 204,800 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |
| License | Open weights on Hugging Face under MiniMax's own license (listed as "other") |
| Vendor model ID | `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` |

### Key capabilities

These points come from MiniMax's M2.7 announcement and Hugging Face model card.

- **Self-improvement loop.** MiniMax says M2.7 ran more than 100 autonomous rounds of scaffold optimization for a 30% gain on internal evaluation sets, and handles 30% to 50% of its RL team's workflow.
- **Software engineering.** 56.22% on SWE-Pro, which MiniMax says matches GPT-5.3-Codex, plus 57.0% on Terminal Bench 2 and 76.5 on SWE Multilingual. MiniMax says it cut recovery time for live production incidents to under three minutes.
- **Office and finance work.** An ELO of 1495 on GDPval-AA, which MiniMax says is "second only to Opus 4.6, Sonnet 4.6, and GPT5.4" among 45 models, with complex editing in Excel, PowerPoint and Word.
- **Agents and skills.** 46.3% on Toolathon and 97% skill compliance across 40 long skills; native Agent Teams for multi-agent work.
- **Machine learning tasks.** A 66.6% average medal rate on MLE Bench Lite, behind Opus-4.6 (75.7%) and GPT-5.4 (71.2%) and tied with Gemini-3.1.

### When to use it

- Production debugging: log analysis, bug troubleshooting and code security review.
- Editing Excel, PowerPoint and Word files, and first-draft financial reports.
- Character-consistent companion or role-play agents, which MiniMax highlights for this model.
- MiniMax has retired M2.7 and routes plan traffic to MiniMax M3.1 Flash; use that for new work.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="minimax/minimax-m2.7",
    messages=[{"role": "user", "content": "Here are the last 200 lines of our API server log. Find the root cause of the 502 errors."}],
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

Real response to "These three log lines appeared right before a Node.js service crashed: 'FATAL ERROR: Reached heap limit Allocation failed', 'GC: Mark-Compact 2040.1 -> 2039.8 MB', 'Ineffective mark-compacts near heap limit'. In two sentences, what happened and what should be checked first?" through Chat Completions, trimmed, with the `<think>` block removed.

```json
{
  "id": "4cebc84c-7d77…",
  "object": "chat.completion",
  "model": "minimax/minimax-m2.7",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "The Node.js process exhausted its V8 heap, causing a fatal allocation failure as the garbage collector could not reclaim enough memory and mark‑compact…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 684,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 110,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 13
    },
    "total_tokens": 794
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.30 |
| Output | $1.20 |
| Cached input (read) | $0.06 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [MiniMax M3.1 Flash](/models/minimax/minimax-m3.1-flash): the model MiniMax routes M2.7 plan traffic to; adds images, video and 1M context
- [MiniMax M2.5](/models/minimax/minimax-m2.5): the earlier M2 release that M2.7 replaced
- [MiniMax M3](/models/minimax/minimax-m3): MiniMax's first multimodal M-series model with a 1M-token window

---
Machine-readable: [`catalog/models/minimax/minimax-m2.7.json`](../../../catalog/models/minimax/minimax-m2.7.json) · Store page: https://www.sandbase.ai/model/minimax/minimax-m2.7
