# MoonshotAI: Kimi K2.6 API: pricing, parameters and code examples

`moonshotai/kimi-k2.6` · LLM · Moonshotai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.95 input / $4 output per 1M tokens · **Modes:** sync

Kimi K2.6 is Moonshot AI's general-purpose multimodal model, taking text, image and video input with both thinking and non-thinking modes and a 256K-token context. Moonshot highlights more reliable long-horizon coding across languages such as Rust, Go and Python and tasks like frontend, DevOps and performance optimization, along with stronger instruction following, self-correction and autonomous agent execution. Choose Kimi K3 for flagship-level work with a 1M context.

## Pricing

- Input **$0.95** / output **$4** per 1M tokens (USD)
- cache read multiplier: 0.1684

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "moonshotai/kimi-k2.6", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='moonshotai/kimi-k2.6', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "moonshotai/kimi-k2.6", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "moonshotai/kimi-k2.6", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Kimi K2.6 is Moonshot AI's open-source native multimodal agentic model, released in April 2026 as the successor to Kimi K2.5 on the same 1T-parameter architecture. Moonshot highlights "state-of-the-art coding, long-horizon execution, and agent swarm capabilities" and "reliable generalization across programming languages (e.g., Rust, Go, and Python)." On Moonshot's own API it is now closed to newly registered users, with deprecation expected in late December 2026.

### Model specs

| Spec | Value |
|---|---|
| Developer | Moonshot AI |
| Released | April 20, 2026 |
| Status | Deprecated on Moonshot's API: closed to users registered after November 1, 2026, retirement expected late December 2026; successor Kimi K3.1 Pro |
| Parameters / architecture | Mixture of experts, 1T total and 32B active parameters; 61 layers, MLA attention, 8 of 384 experts per token, MoonViT vision encoder, native INT4 weights |
| Input | Text, images, video (video is experimental and official API only) |
| Output | Text |
| Context window | 262,144 tokens |
| Max output | 32,768 tokens per request (`max_tokens`) |
| Thinking | Thinking mode by default; Instant mode with `thinking: {"type": "disabled"}`; optional `preserve_thinking` across turns |
| License | Modified MIT (code and weights) |
| Vendor model ID | `kimi-k2.6` |

### Key capabilities

These points come from Moonshot's Kimi K2.6 announcement and Hugging Face model card.

- **Coding.** Moonshot reports 58.6 on SWE-Bench Pro (GPT-5.4: 57.7, Claude Opus 4.6: 53.4, K2.5: 50.7) and 80.2 on SWE-Bench Verified. It cites a 12-hour run with over 4,000 tool calls that raised a Zig inference engine from about 15 to about 193 tokens per second.
- **Terminal and tools.** 66.7 on Terminal-Bench 2.0 (K2.5: 50.8) and 54.0 on HLE-Full with tools (Claude Opus 4.6: 53.0).
- **Bigger agent swarms.** Moonshot says K2.6 runs "300 sub-agents executing across 4,000 coordinated steps," up from K2.5's 100 sub-agents and 1,500 steps, and reports 86.3 on BrowseComp in swarm mode.
- **Proactive agents.** Moonshot describes an internal agent that ran autonomously for five days and says K2.6 beats K2.5 on Claw Bench task completion and tool-call accuracy.

### When to use it

- End-to-end coding in Rust, Go and Python, including frontend, DevOps and performance optimization.
- Turning prompts or screenshots into complete frontend interfaces.
- Swarm-style research and long-running background agents.
- Turn thinking off for faster replies at Moonshot's recommended `temperature` 0.6.
- Moonshot is retiring K2.6 on its own API; for new work use Kimi K3.1 Pro, which has a 1M context.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="moonshotai/kimi-k2.6",
    messages=[{"role": "user", "content": "Rewrite this Go function to avoid allocating a new slice on every call: func keys(m map[string]int) []string { var out []string; for k := range m { out = append(out, k) }; return out }"}],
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
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 402 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to 'In Rust, why does `let s = String::from("hi"); let t = s; println!("{}", s);` fail to compile? Answer in two sentences.' through Chat Completions, trimmed.

```json
{
  "id": "1f2d4c7c-8154…",
  "object": "chat.completion",
  "model": "moonshotai/kimi-k2.6",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "In Rust, assigning a `String` to another variable moves its ownership rather than copying the data because `String` does not implement the `Copy` trait.…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 423,
    "completion_tokens_details": {
      "reasoning_tokens": 347
    },
    "prompt_tokens": 42,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 465
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.95 |
| Output | $4.00 |
| Cached input (read) | $0.15998 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Kimi K2.5](/models/moonshotai/kimi-k2.5): predecessor on the same architecture with smaller swarms and lower coding scores
- [Kimi K3](/models/moonshotai/kimi-k3): next generation: 2.8T parameters, 1M context, thinking always on
- [Kimi K3.1 Pro](/models/moonshotai/kimi-k3.1-pro): Moonshot's current flagship and the replacement for new API users

---
Machine-readable: [`catalog/models/moonshotai/kimi-k2.6.json`](../../../catalog/models/moonshotai/kimi-k2.6.json) · Store page: https://www.sandbase.ai/model/moonshotai/kimi-k2.6
