# Qwen: Qwen3.8 Omni Flash API: pricing, parameters and code examples

`alibaba/qwen3.8-omni-flash` · LLM · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.15 input / $0.47 output per 1M tokens · **Modes:** sync

Qwen3.8 Omni Flash is Alibaba's omni-modal reasoning model in the Qwen3.8 family, accepting text, image, audio and video input and returning text, with a 1M-token context window. Alibaba positions it for audio and video understanding and content analysis, including transcription-aware summarization, meeting and lecture review, and multimodal agent steps, with tool calling and adjustable reasoning effort. Pick Qwen3.8 Flash for text and image workloads that do not need audio or video input.

## Pricing

- Input **$0.15** / output **$0.47** per 1M tokens (USD)
- cache read multiplier: 0.1067
- cache write multiplier: 1

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen3.8-omni-flash", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='alibaba/qwen3.8-omni-flash', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "alibaba/qwen3.8-omni-flash", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "alibaba/qwen3.8-omni-flash", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`, `audio_input`, `reasoning`, `structured_output`, `function_calling`
## Details

Qwen3.8-Omni-Flash is Alibaba's omni-modal model in the Qwen3.8 family, released in September 2026, that takes text, images, audio and video and answers in text. Model Studio describes it as "a model for audio and video understanding and content analysis", and Qwen's technical report calls it "a natively multimodal agentic model for real-world multimodal productivity." It supports thinking and non-thinking modes, function calling, web search and a 1M-token context.

### Model specs

| Spec | Value |
|---|---|
| Developer | Alibaba (Qwen team) |
| Released | September 2026 (Model Studio international release notes: September 17, 2026) |
| Parameters / architecture | Sparse Mixture-of-Experts, inherited from Qwen3.8-Next (per the technical report) |
| Input | Text, images, audio, video |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |
| Thinking | Thinking and non-thinking modes |
| Languages | Audio input in 113 languages and dialects |
| Vendor model ID | `qwen3.8-omni-flash` |

### Key capabilities

These points come from the Model Studio model page and release notes and Qwen's Qwen3.8-Omni technical report.

- **Audio and video understanding.** Model Studio positions it for audio and video understanding, multimodal analysis and agent applications, with context caching for audio and video input.
- **Agentic use of audio and video.** The technical report says native multimodal co-training keeps text skills intact while carrying agentic abilities over to audio and video, and that it can act as a primary agent or a sub-agent. Example uses include translating long audio and video and turning video into notes.
- **Spatial audio.** Model Studio supports multichannel audio input, enabled with `use_multichannel` in Chat Completions.
- **Tools.** Function calling, structured output and web search are supported, through Chat Completions or the Responses API.
- **Broad audio language coverage.** Audio input covers 113 languages and dialects, the same set as Qwen3.5-Omni.

### When to use it

- Summarizing and reviewing meetings, lectures or calls from audio or video files.
- Analyzing and tagging video content where the soundtrack matters.
- Agent steps that need to listen to or watch media and then call tools.
- For live speech-to-speech conversation, Model Studio points to `qwen3.8-omni-flash-realtime` (not on SandBase).

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="alibaba/qwen3.8-omni-flash",
    messages=[{"role": "user", "content": "Listen to this meeting recording and list each decision made, with who agreed to it."}],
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
| Reasoning | By default | A short logic puzzle used 110 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "In 3 short lines, explain the difference between transcribing a podcast and summarizing it, and which one keeps speaker names." through Chat Completions, trimmed.

```json
{
  "id": "0d497b8f-3a06…",
  "object": "chat.completion",
  "model": "alibaba/qwen3.8-omni-flash",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Transcribing converts the podcast into word-for-word text.\nSummarizing condenses the main points into a shorter overview.\nTranscription usually keeps speaker…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 109,
    "completion_tokens_details": {
      "reasoning_tokens": 68
    },
    "prompt_tokens": 78,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 187
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.15 |
| Output | $0.47 |
| Cached input (read) | $0.016005 |
| Cache write, 5-minute | $0.15 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Qwen3.8 Max](/models/alibaba/qwen3.8-max): the Qwen3.8 flagship for text, image and video work without audio input
- [Qwen4 Max](/models/alibaba/qwen4-max): the newer flagship for image and video reasoning, no audio
- [Qwen3.7 Flash](/models/alibaba/qwen3.7-flash): a lower-tier fast model for text, image and video without audio

---
Machine-readable: [`catalog/models/alibaba/qwen3.8-omni-flash.json`](../../../catalog/models/alibaba/qwen3.8-omni-flash.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen3.8-omni-flash
