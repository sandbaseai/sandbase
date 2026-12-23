# MiniMax: MiniMax M3 API: pricing, parameters and code examples

`minimax/minimax-m3` · LLM · Minimax · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.6 input / $2.4 output per 1M tokens · **Modes:** sync

MiniMax-M3 is MiniMax's flagship multimodal foundation model, which MiniMax describes as open-weight. It is built on MiniMax Sparse Attention, which selects key-value blocks to cut long-context compute and supports up to a 1M-token context, and it was trained natively on text and visual data for image and video understanding. MiniMax positions it for long-horizon coding, agentic tool use and autonomous multi-step work such as research paper reproduction and GPU kernel optimization.

## Pricing

- Input **$0.6** / output **$2.4** per 1M tokens (USD)
- cache read multiplier: 0.2

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "minimax/minimax-m3", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='minimax/minimax-m3', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "minimax/minimax-m3", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "minimax/minimax-m3", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

MiniMax M3 is MiniMax's open-weight multimodal flagship from June 1, 2026, the first M-series model trained on text, images and video from the start. MiniMax says it "reaches frontier-level performance on specialized tasks such as coding and agentic work" and calls it "the first and only open-weight model to bring all three together": coding and agent ability, a 1M-token context and native multimodality. It introduced MiniMax Sparse Attention (MSA).

### Model specs

| Spec | Value |
|---|---|
| Developer | MiniMax |
| Released | June 1, 2026 |
| Parameters / architecture | About 428B total, 23B active parameters; sparse mixture of experts with MiniMax Sparse Attention (MSA) |
| Input | Text, images, video |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 512,000 tokens per request (`max_tokens`) |
| Thinking | Can be switched on or off per request (`thinking` set to `adaptive` or `disabled` on the API); no effort levels, `reasoning_effort` is ignored |
| License | Open weights, `minimax-community` license |
| Vendor model ID | `MiniMax-M3` |

### Key capabilities

These points come from MiniMax's M3 announcement, its M3 model page and Hugging Face model card.

- **Long-context efficiency.** MiniMax says that at 1M tokens, M3's per-token compute is "just 1/20 that of the previous-generation model", with more than 9x faster prefill and more than 15x faster decoding. The API guarantees at least 512K tokens of context.
- **Coding and agents.** MiniMax reports 59.0% on SWE-Bench Pro, 66.0% on Terminal-Bench 2.1 and 74.2% on MCP Atlas.
- **Research and kernel work.** 0.37 on PostTrainBench, "slightly below Opus 4.7 (0.42) and GPT-5.5 (0.39)", and 28.8% on KernelBench Hard. In a case study it raised FP8 GEMM utilization from 7.6% to 71.3%.
- **Vision and computer use.** 84.6 on Video-MME at 512 frames; OSWorld-Verified completion rose from 68.70% to 70.06% when max steps went from 100 to 200.
- **Two thinking modes at one price.** MiniMax says both modes "share the same pricing" and recommends thinking off for "latency-sensitive scenarios such as conversation and code completion."

### When to use it

- Complex reasoning and long-horizon agent tasks, with thinking on.
- Chat and code completion where latency matters, with thinking off.
- Very long inputs such as "ultra-long document parsing and full-repository code understanding."
- Long-video and chart understanding.
- MiniMax now marks MiniMax M3.1 Flash as the newer version, faster and about 70% cheaper per MiniMax; M3 stays available.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="minimax/minimax-m3",
    messages=[{"role": "user", "content": "Here is a 40-minute lecture video. List each topic change with its timestamp."}],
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
| Reasoning | By default | The reasoning comes back inside `content`, wrapped in `<think>…</think>` before the answer, and `reasoning_tokens` reports 0. Strip the block before showing or parsing the answer. |

### Example response

Real response to "A CUDA matrix-multiply kernel reaches only 8% of peak FP8 throughput on an H100, and profiling shows most time stalled on global memory loads. Give the two highest-impact changes to try first, one sentence each." through Chat Completions, trimmed, with the `<think>` block removed.

```json
{
  "id": "2bea03b8-57bd…",
  "object": "chat.completion",
  "model": "minimax/minimax-m3",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "1. Replace synchronous global loads with Hopper `cp.async`/TMA transfers into shared memory and multi-stage double buffering to overlap memory latency with…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 591,
    "completion_tokens_details": {
      "reasoning_tokens": 518
    },
    "prompt_tokens": 244,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 128
    },
    "total_tokens": 835
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.60 (over 512K input tokens: $1.20) |
| Output | $2.40 (over 512K input tokens: $4.80) |
| Cached input (read) | $0.12 (over 512K input tokens: $0.24) |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [MiniMax M3.1 Flash](/models/minimax/minimax-m3.1-flash): its successor: always-on thinking with effort levels, faster and cheaper
- [MiniMax M4](/models/minimax/minimax-m4): MiniMax's newer 2.74T flagship with MSA2 attention
- [MiniMax M2.7](/models/minimax/minimax-m2.7): the older text-only M2 model that M3 replaced, now retired

---
Machine-readable: [`catalog/models/minimax/minimax-m3.json`](../../../catalog/models/minimax/minimax-m3.json) · Store page: https://www.sandbase.ai/model/minimax/minimax-m3
