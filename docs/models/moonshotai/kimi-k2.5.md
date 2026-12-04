# MoonshotAI: Kimi K2.5 API: pricing, parameters and code examples

`moonshotai/kimi-k2.5` · LLM · Moonshotai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.6 input / $3 output per 1M tokens · **Modes:** sync

Kimi K2.5 is Moonshot AI's open-source native multimodal agentic model, built by continuing pretraining of Kimi K2 on about 15 trillion mixed visual and text tokens. It is a 1T-parameter mixture-of-experts model with 32B active parameters and a 256K-token context, offering instant and thinking modes. Moonshot highlights coding from visual specifications such as UI designs and an agent swarm mode that splits complex tasks across parallel sub-agents; Kimi K2.6 later succeeded it.

## Pricing

- Input **$0.6** / output **$3** per 1M tokens (USD)
- cache read multiplier: 0.1667

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "moonshotai/kimi-k2.5", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='moonshotai/kimi-k2.5', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "moonshotai/kimi-k2.5", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "moonshotai/kimi-k2.5", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Kimi K2.5 is Moonshot AI's open-source native multimodal agentic model, released in January 2026. Moonshot says it "builds on Kimi K2 with continued pretraining over approximately 15T mixed visual and text tokens" and introduced it as "the most powerful open-source model to date." It added image and video understanding and a self-directed agent swarm mode, and Kimi K2.6 later succeeded it on the same architecture.

### Model specs

| Spec | Value |
|---|---|
| Developer | Moonshot AI |
| Released | January 2026 |
| Status | Deprecated on Moonshot's API; successors Kimi K2.6 and Kimi K3.1 Pro |
| Parameters / architecture | Mixture of experts, 1T total and 32B active parameters; continued pretraining of Kimi-K2-Base, 61 layers, MLA attention, 8 of 384 experts per token, MoonViT vision encoder, native INT4 weights |
| Input | Text, images, video (video is experimental and official API only) |
| Output | Text |
| Context window | 262,144 tokens |
| Max output | 65,535 tokens per request (`max_tokens`) |
| Thinking | Thinking mode by default; Instant mode with `thinking: {"type": "disabled"}` |
| License | Modified MIT (code and weights) |
| Vendor model ID | `kimi-k2.5` |

### Key capabilities

These points come from Moonshot's Kimi K2.5 announcement and Hugging Face model card.

- **Coding from visual specs.** Moonshot says reasoning over images and video "improves image/video-to-code generation and visual debugging," and that in Kimi Code the model inspects its own rendered output and iterates. It reports 76.8 on SWE-Bench Verified (Claude 4.5 Opus: 80.9, DeepSeek V3.2: 73.1).
- **Agent swarm.** K2.5 can "self-direct an agent swarm with up to 100 sub-agents" across up to 1,500 tool calls, which Moonshot says cuts execution time by up to 4.5x. The swarm was released as a research preview and scores 78.4 on BrowseComp.
- **Vision.** Moonshot reports 78.5 on MMMU-Pro (Gemini 3 Pro: 81.0) and 86.6 on VideoMMMU (GPT-5.2: 85.9).
- **Tool-augmented reasoning.** 50.2 on HLE-Full with tools, ahead of GPT-5.2 at 45.5 in Moonshot's table.

### When to use it

- Building frontends from UI designs, screenshots or screen recordings.
- Wide research tasks that benefit from parallel sub-agents.
- Visual question answering over images and video.
- Moonshot has deprecated K2.5 on its API; Kimi K2.6 keeps the same architecture with better coding and larger swarms, and Kimi K3.1 Pro is the current flagship.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="moonshotai/kimi-k2.5",
    messages=[{"role": "user", "content": "Describe the layout of this landing-page screenshot and write the matching HTML and Tailwind CSS."}],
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
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 224 reasoning tokens at `low` and 479 at `high`. |

### Example response

Real response to "List three things a frontend developer should check when turning a Figma mockup into responsive CSS, one line each." through Chat Completions, trimmed.

```json
{
  "id": "ef93695b-9a1f…",
  "object": "chat.completion",
  "model": "moonshotai/kimi-k2.5",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "• How layouts and components are intended to reflow across breakpoints beyond the static mockup frames.  \n• Whether typography should use relative or fluid…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 640,
    "completion_tokens_details": {
      "reasoning_tokens": 586
    },
    "prompt_tokens": 31,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 671
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.60 |
| Output | $3.00 |
| Cached input (read) | $0.10002 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Kimi K2.6](/models/moonshotai/kimi-k2.6): direct successor on the same 1T architecture with stronger coding and 300-agent swarms
- [Kimi K3](/models/moonshotai/kimi-k3): next generation with 2.8T parameters and a 1M context

---
Machine-readable: [`catalog/models/moonshotai/kimi-k2.5.json`](../../../catalog/models/moonshotai/kimi-k2.5.json) · Store page: https://www.sandbase.ai/model/moonshotai/kimi-k2.5
