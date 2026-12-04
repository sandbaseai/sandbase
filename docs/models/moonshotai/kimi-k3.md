# MoonshotAI: Kimi K3 API: pricing, parameters and code examples

`moonshotai/kimi-k3` · LLM · Moonshotai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $3 input / $15 output per 1M tokens · **Modes:** sync

Kimi K3 is Moonshot AI's flagship model, a 2.8-trillion-parameter open-weight mixture-of-experts model with native visual understanding and a 1M-token context. It is built on Kimi Delta Attention, a hybrid linear attention, plus Attention Residuals, and always runs in thinking mode with selectable effort. Moonshot positions it for long-horizon coding across large codebases and terminal tools, visual software tasks such as frontend and game work, and end-to-end knowledge work.

## Pricing

- Input **$3** / output **$15** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "moonshotai/kimi-k3", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='moonshotai/kimi-k3', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "moonshotai/kimi-k3", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "moonshotai/kimi-k3", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Kimi K3 is Moonshot AI's 2.8T-parameter open-weight model, launched in July 2026 and now listed by Moonshot as its previous-generation flagship behind Kimi K3.1 Pro. Moonshot calls it "the world's first open 3T-class model" and built it on Kimi Delta Attention and Attention Residuals, with native vision and a 1M-token context. It targets "long-horizon coding, knowledge work, and reasoning."

### Model specs

| Spec | Value |
|---|---|
| Developer | Moonshot AI |
| Released | July 2026; open weights promised by July 27, 2026 |
| Parameters / architecture | Mixture of experts, 2.8T total and 104B active parameters; 93 layers (69 Kimi Delta Attention, 24 gated MLA) with Attention Residuals, 16 of 896 experts per token, MoonViT-V2 vision encoder, MXFP4 weights from quantization-aware training |
| Input | Text, images, video |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |
| Thinking | Always on; `reasoning_effort` `low`, `high` or `max` (default `max`) |
| License | Open weights under the Kimi K3 License |
| Vendor model ID | `kimi-k3` |

### Key capabilities

These points come from Moonshot's Kimi K3 announcement, API quickstart and Hugging Face model card.

- **New attention design.** Kimi Delta Attention, a hybrid linear attention, runs in 69 of 93 layers, and Attention Residuals improve information flow across depth. Moonshot says K3 reaches "roughly 2.5x the overall scaling efficiency of K2."
- **Long-horizon coding.** The model card reports 88.3 on Terminal-Bench 2.1 (GPT-5.6 Sol: 88.8, Claude Opus 4.8: 84.6) and 42.0 on SWE-Marathon (GPT-5.6 Sol: 39.0).
- **Search and computer use.** Moonshot reports 91.2 on BrowseComp and 84.8 on OSWorld-Verified (Claude Fable 5: 85.0). The blog says it scored 90.4 on BrowseComp with the full 1M context and no context management.
- **One model for text, images and video.** Moonshot says its "native multimodal architecture understands text, images, and video within the same model," with 81.6 on MMMU-Pro without tools.
- **Where it trails.** Moonshot says its overall performance "still trails" Claude Fable 5 and GPT 5.6 Sol.

### When to use it

- Long-horizon coding across large codebases, such as GPU kernels, compilers and chip design, run inside a harness like Kimi Code.
- Visual software work such as game development, frontend engineering and CAD.
- Agentic knowledge work such as deep research, dashboards and video editing.
- Moonshot advises against switching to K3 in the middle of an agent session and suggests explicit constraints in the system prompt or `AGENTS.md` for bounded agents.
- Kimi K3.1 Pro is the newer flagship on the same base model, with more post-training and a lower hallucination rate.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="moonshotai/kimi-k3",
    messages=[{"role": "user", "content": "Profile this CUDA kernel description and suggest two changes to raise memory throughput: a naive matrix transpose that reads rows and writes columns."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `top_p`, `top_k`, `frequency_penalty`, `presence_penalty`, `seed` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 68 reasoning tokens at `low` and 123 at `high`. |

### Example response

Real response to "In two sentences, explain why a linear attention layer scales better than softmax attention at a 1M-token context." through Chat Completions, trimmed.

```json
{
  "id": "e0fca8c0-b3ea…",
  "object": "chat.completion",
  "model": "moonshotai/kimi-k3",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Softmax attention must score every query against every key, so compute grows quadratically—at a 1M-token context that's ~10¹² pairwise interactions dominating…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 760,
    "completion_tokens_details": {
      "reasoning_tokens": 636
    },
    "prompt_tokens": 108,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 868
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $3.00 |
| Output | $15.00 |
| Cached input (read) | $0.30 |
| Cache write, 5-minute | $3.00 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Kimi K3.1 Pro](/models/moonshotai/kimi-k3.1-pro): same base model with much more post-training; Moonshot's current flagship
- [Kimi K2.6](/models/moonshotai/kimi-k2.6): previous 1T-parameter generation with a 256K context and an optional non-thinking mode

---
Machine-readable: [`catalog/models/moonshotai/kimi-k3.json`](../../../catalog/models/moonshotai/kimi-k3.json) · Store page: https://www.sandbase.ai/model/moonshotai/kimi-k3
