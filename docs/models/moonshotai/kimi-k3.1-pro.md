# MoonshotAI: Kimi K3.1 Pro API: pricing, parameters and code examples

`moonshotai/kimi-k3.1-pro` · LLM · Moonshotai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $2 input / $10 output per 1M tokens · **Modes:** sync

Kimi K3.1 Pro is Moonshot AI's flagship open-weight multimodal reasoning model, a post-trained successor to Kimi K3 with a 1M-token context window. It accepts text, image and video input and is built for long-horizon coding, agentic tool use and visual software work.

## Pricing

- Input **$2** / output **$10** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "moonshotai/kimi-k3.1-pro", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='moonshotai/kimi-k3.1-pro', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "moonshotai/kimi-k3.1-pro", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "moonshotai/kimi-k3.1-pro", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

Kimi K3.1 Pro is Moonshot AI's flagship model and the first model in the K3.1 series, launched in October 2026 as a post-trained version of Kimi K3. Moonshot calls it "our most capable 3T-class open-weight model to date" and says it is "a post-trained version of Kimi K3, with substantially larger post-training compute." It keeps K3's 1M-token context and native vision, and Moonshot reports gains in coding, 3D creation, financial research and agentic work.

### Model specs

| Spec | Value |
|---|---|
| Developer | Moonshot AI |
| Released | October 23, 2026 (API and Kimi apps); open weights promised by November 4, 2026 |
| Parameters / architecture | Mixture of experts, 2.8T total and 104B active parameters, 16 of 896 experts per token; same base model as Kimi K3 with MoonViT-V2 vision encoder |
| Input | Text, images, video (video through uploaded files on Moonshot's API) |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |
| Thinking | Always on; `reasoning_effort` `low`, `high` or `max` (default `max`). Thinking cannot be disabled |
| License | Open weights under the Kimi K3.1 Pro License |
| Vendor model ID | `kimi-k3.1-pro` (faster variant: `kimi-k3.1-pro-highspeed`) |

### Key capabilities

These points come from Moonshot's K3.1 Pro announcement, API quickstart and Hugging Face model card.

- **More post-training on the K3 base.** Moonshot reports 61.2% on its internal Kimi Code Bench 3.0 Long-horizon, up from 55.95% for Kimi K3, and 65.7% on Terminal-Bench 4.0 (Claude Opus 5.5: 66.4%, GPT-6 Astra: 58.2%).
- **3D and CAD work.** Moonshot says it "particularly excels at parametric modeling" and reports 92.7 on BenchCAD with tools (Claude Opus 5.5: 96.2). It highlights game engines such as Unity, Unreal Engine and Godot, plus Three.js and Blender scripting.
- **Finance and office work.** Moonshot reports 70.4 on its internal Financial Research benchmark (K3: 58.8) and 64.4 on OfficeQA Pro v2.
- **Fewer hallucinations.** On Kimi Hallu Bench Hard with tools, the claim-level hallucination rate fell from 23.4% for K3 to 8.3%.
- **Cyber safeguards.** Moonshot removed cyber-related data from mid-training and RL. It reports 81.0% on xdev-bench-hard for the released model against 90.5% for a checkpoint trained without these measures, and says its cyber capability stays behind frontier proprietary models.

### When to use it

- Long-horizon coding, from quick fixes to full project builds, through harnesses such as Kimi Code.
- Game development and 3D or parametric CAD modeling driven by code.
- Financial modeling, investment analysis and source-grounded research.
- Defensive code auditing, including legacy systems that rarely get a security review.
- Moonshot lists Kimi K3 as its previous-generation flagship; use K3.1 Pro for new work.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="moonshotai/kimi-k3.1-pro",
    messages=[{"role": "user", "content": "Write a Three.js snippet that creates a rotating low-poly gear with 12 teeth."}],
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
| Reasoning | Yes | `reasoning_effort` changes the depth: a short logic puzzle used 26 reasoning tokens at `low` and 47 at `high`. |

### Example response

Real response to "Give an OpenSCAD one-liner for a 40 mm cube with a centered 10 mm through-hole along the Z axis." through Chat Completions, trimmed.

```json
{
  "id": "37bae454-fd1c…",
  "object": "chat.completion",
  "model": "moonshotai/kimi-k3.1-pro",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "```openscad\ndifference(){cube(40,center=true);cylinder(h=42,d=10,center=true,$fn=64);}\n```"
      }
    }
  ],
  "usage": {
    "completion_tokens": 373,
    "completion_tokens_details": {
      "reasoning_tokens": 333
    },
    "prompt_tokens": 112,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 485
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $2.00 |
| Output | $10.00 |
| Cached input (read) | $0.20 |
| Cache write, 5-minute | $2.00 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Kimi K3](/models/moonshotai/kimi-k3): same base model before K3.1 Pro's larger post-training; higher hallucination rate in Moonshot's tests
- [Kimi K2.6](/models/moonshotai/kimi-k2.6): older 1T-parameter model with a 256K context that can switch thinking off

---
Machine-readable: [`catalog/models/moonshotai/kimi-k3.1-pro.json`](../../../catalog/models/moonshotai/kimi-k3.1-pro.json) · Store page: https://www.sandbase.ai/model/moonshotai/kimi-k3.1-pro
