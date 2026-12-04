# Tencent: Hy4 API: pricing, parameters and code examples

`tencent/hy4` · LLM · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.834 input / $2.501 output per 1M tokens · **Modes:** sync

Hy4 is the official release of Tencent Hunyuan's Hy4 generation, following Hy4 Preview with broad improvements, especially in agentic capabilities and long-horizon productivity tasks. It accepts text and image input, has a context window of about 1M tokens, and supports reasoning, tool calling and structured output. It targets software development, office and financial analysis, and other real-world multi-step work.

## Pricing

- Input **$0.834** / output **$2.501** per 1M tokens (USD)
- cache read multiplier: 0.0504

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hy4", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='tencent/hy4', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "tencent/hy4", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "tencent/hy4", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Hy4 is the official release of the Hy4 generation from the Tencent Hy (Hunyuan) team, launched in November 2026 after the open-weight Hy4 preview of August 28, 2026. Tencent describes it as "a new-generation Mixture-of-Experts (MoE) flagship model" that understands text and images, and its Tencent Cloud announcement positions it as an "enterprise-grade long-horizon agent foundation". Compared with the preview, it adds image understanding and computer operation and cuts the hallucination rate Tencent measures internally.

### Model specs

| Spec | Value |
|---|---|
| Developer | Tencent (Hy team) |
| Released | November 2026 |
| Parameters / architecture | MoE language backbone with 770B total and 49B active parameters per token, 78 layers (1 dense, 77 MoE with 256 routed experts plus 1 shared, top-8 routing), Gated DeepSeek Sparse Attention with IndexCache, 1.23B ViT vision encoder, built-in 3.3B DFly2 speculative-decoding drafter |
| Input | Text, images |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 64,000 tokens per request (`max_tokens`) |
| Thinking | `reasoning_effort` `high` (default, deep chain-of-thought) or `no_think` (direct answers); Tencent Cloud lists preserved deep thinking |
| License | Open weights under the Tencent Hy License (`tencent/Hy4`, `tencent/Hy4-FP8`, `tencent/Hy4-base`) |
| Vendor model ID | `hy4` |

### Key capabilities

These points come from Tencent's Hy4 model card and Tencent Cloud's launch article and model list.

- **Fewer hallucinations than the preview.** Tencent reports that internal hallucination rate fell from 15.76% (Hy4 preview) to 5.45%, and errors from guessing fell from 23.1% to 5.6%. Its launch article sums this up as "the model didn't get smarter, it got more reliable."
- **Vision and computer use.** New in the official release: chart analysis, mathematical visual reasoning and computer operation across command-line and graphical interfaces, with dedicated training for Blender, CAD and multi-application tasks.
- **Finance and office work.** On 579 real-world finance tasks rated by 213 finance professionals, Hy4 averaged 3.04 out of 4, ahead of DeepSeek-V4.1-Flash (2.97), Kimi K3.1 Pro (2.68) and GLM-5.3 (2.68). Tencent also cites real-time co-editing of Word, Excel and PowerPoint files.
- **Game development and research.** Tencent reports gains over Hy4 preview of 19.1% on GameDev and 9.8% on GameLogic, support for Unreal, Unity and Godot, and first place among open-weight models on its internal TenureTrail research benchmark (123 tasks across 7 disciplines).
- **Agentic coding.** The model card lists 37.9 on Terminal-Bench 4.1 (Hy4 preview: 19.1) and a 63.8 resolve rate on CWE-Bench (Hy4 preview: 52). Tencent also says "a notable gap remains between it and top proprietary models" on research-level math, long-horizon coding and advanced visual question answering.

### When to use it

- Long-horizon agent work for enterprises where avoiding made-up answers matters, such as deep research and multi-step analysis.
- Finance and office tasks: financial analysis, spreadsheets, documents and slides.
- Front-end and full-stack development, and game prototyping in Unreal, Unity or Godot.
- Tasks that mix screenshots, charts or GUI operation with text reasoning.
- For everyday office and agent tasks at lower cost, Tencent points to Hy4 flash and keeps Hy4 for complex work that needs its "higher intelligence ceiling".

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="tencent/hy4",
    messages=[{"role": "user", "content": "Summarize the main revenue drivers and risks in this quarterly report excerpt in five bullet points."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 78 reasoning tokens at `low` and 191 at `high`. |

### Example response

Real response to "A company's revenue grew from 120 million to 150 million while operating costs grew from 90 million to 105 million. Calculate the operating margin for both years and state in one sentence what changed." through Chat Completions, trimmed.

```json
{
  "id": "2f355454-eb2e…",
  "object": "chat.completion",
  "model": "tencent/hy4",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "**Operating margins**\n\n- **Year 1:** (120 M – 90 M) / 120 M = 30 M / 120 M = **25 %**\n- **Year 2:** (150 M – 105 M) / 150 M = 45 M / 150 M =…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 717,
    "completion_tokens_details": {
      "reasoning_tokens": 598
    },
    "prompt_tokens": 62,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 779
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.834 |
| Output | $2.501 |
| Cached input (read) | $0.0420336 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Hy4 flash](/models/tencent/hy4-flash): Tencent's cheaper Hy4 tier with 12B active parameters, for everyday office and agent tasks.
- [Hy4 preview](/models/tencent/hy4-preview): The earlier text-only open preview of the same 770B backbone, scheduled to shut down on Tencent Cloud.
- [Hy3](/models/tencent/hy3): The previous Hy generation, with a 256K context and a larger 128K output limit.

---
Machine-readable: [`catalog/models/tencent/hy4.json`](../../../catalog/models/tencent/hy4.json) · Store page: https://www.sandbase.ai/model/tencent/hy4
