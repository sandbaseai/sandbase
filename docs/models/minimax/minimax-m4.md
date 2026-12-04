# MiniMax: MiniMax M4 API: pricing, parameters and code examples

`minimax/minimax-m4` · LLM · Minimax · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.8 input / $3.1 output per 1M tokens · **Modes:** sync

MiniMax M4 is the latest generation of MiniMax models. It accepts text, image and video input, always reasons before answering with adjustable reasoning depth, supports function calling and JSON output, and handles up to a 1M-token context.

## Pricing

- Input **$0.8** / output **$3.1** per 1M tokens (USD)
- cache read multiplier: 0.0625

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "minimax/minimax-m4", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='minimax/minimax-m4', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "minimax/minimax-m4", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "minimax/minimax-m4", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

MiniMax M4 is the newest flagship in MiniMax's M series, listed in MiniMax's release notes on December 3, 2026. MiniMax calls it "the most intelligent model we have ever trained" and describes it as a "2.74T natively multimodal open-weight flagship with a 1M token context window and major advances in long-horizon coding." MiniMax also says "a substantial gap remains compared with the very best overseas models."

### Model specs

| Spec | Value |
|---|---|
| Developer | MiniMax |
| Released | December 3, 2026 |
| Parameters / architecture | 2.74 trillion total parameters, 66 billion active per token; all 68 attention layers use MiniMax's MSA2 sparse attention |
| Input | Multimodal (MiniMax's API accepts text, image and video input) |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 512,000 tokens per request (`max_tokens`) |
| Thinking | Always on; `reasoning_effort` (or `output_config.effort`) takes `low`, `medium`, `high`, `xhigh`, `max`, default `max`. `thinking: {"type": "disabled"}` returns a 400 error |
| License | Open weights announced, not yet released; MiniMax says it hopes to publish them "within the next few weeks" |
| Vendor model ID | `MiniMax-M4` |

### Key capabilities

These points come from MiniMax's M4 announcement and its API docs.

- **Long-horizon coding.** MiniMax's model listing highlights "major advances in long-horizon coding", and its showcases include systems software, Unreal Engine 5 games and interactive websites. In one demo the browser M4 built scores 100/100 on the Acid3 compatibility test.
- **Post-training research tasks.** MiniMax reports 38.2 on PostTrain Bench v1.2 and says M4 is "steadily approaching the level of proprietary frontier models" on it.
- **Cheaper long context.** MSA2 cuts per-token KV cache by 4x versus the previous sparse attention version, and MiniMax reports 4.48x higher prefill and 8x higher decode throughput. A companion system, MFlashKV, moves most of the KV cache to SSD during decoding.
- **Broad domain claims.** MiniMax claims frontier results in "coding, domain knowledge, RSI, chip design, finance and business", plus design work such as 3D modeling and computer use.
- **Reduced cyber capability in the public version.** MiniMax says it "attenuated certain cybersecurity capabilities" in the public release and will offer a separate Cyber edition to compliant security research institutions.

### When to use it

- Long-running coding projects that span many files and steps.
- Agent work over very long inputs, such as whole repositories, where the 1M-token window matters.
- Finance, business and technical domain tasks that MiniMax lists among M4's strongest areas.
- For lower cost and latency on everyday agent and coding work, MiniMax M3.1 Flash is MiniMax's efficiency tier.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="minimax/minimax-m4",
    messages=[{"role": "user", "content": "Plan the module layout for a small HTTP/1.1 server in Rust, then write the request parser."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature` and `top_p`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | No | `response_format` with a JSON schema was accepted but ignored; the model answered in prose. Describe the JSON in the prompt instead. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 44 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "A Rust crate compiles but cargo test hangs forever on one async test that awaits a tokio::sync::Mutex lock inside a loop that also holds a std::sync::MutexGuard. In 2-3 sentences, name the likely cause and the fix." through Chat Completions, trimmed.

```json
{
  "id": "edcef37b-366c…",
  "object": "chat.completion",
  "model": "minimax/minimax-m4",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "This is likely a lock-order deadlock: the test yields at `.await` while still holding a blocking `std::sync::MutexGuard`, preventing another task—possibly the…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 1615,
    "completion_tokens_details": {
      "reasoning_tokens": 1536
    },
    "prompt_tokens": 250,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 192
    },
    "total_tokens": 1865
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.80 |
| Output | $3.10 |
| Cached input (read) | $0.05 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [MiniMax M3.1 Flash](/models/minimax/minimax-m3.1-flash): MiniMax's faster, much cheaper tier with the same 1M context and effort levels
- [MiniMax M3](/models/minimax/minimax-m3): the previous flagship, which can switch thinking off for low-latency calls

---
Machine-readable: [`catalog/models/minimax/minimax-m4.json`](../../../catalog/models/minimax/minimax-m4.json) · Store page: https://www.sandbase.ai/model/minimax/minimax-m4
