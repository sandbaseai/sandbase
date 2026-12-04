# Meta: Llama 3.3 70B Instruct API: pricing, parameters and code examples

`meta/llama-3.3-70b-instruct` · LLM · Meta · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.1 input / $0.32 output per 1M tokens · **Modes:** sync

Llama 3.3 70B Instruct is Meta's instruction-tuned, text-only multilingual model released on December 6, 2024, built on an optimized transformer with grouped-query attention and a 128K-token context. It is optimized for assistant-style multilingual dialogue in eight officially supported languages, including English, German, French, Spanish, Hindi and Thai. It is a static open-weight model with a December 2023 knowledge cutoff, and its license also permits synthetic data generation and distillation.

## Pricing

- Input **$0.1** / output **$0.32** per 1M tokens (USD)

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meta/llama-3.3-70b-instruct", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='meta/llama-3.3-70b-instruct', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "meta/llama-3.3-70b-instruct", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "meta/llama-3.3-70b-instruct", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `structured_output`, `function_calling`
## Details

Llama 3.3 70B Instruct is Meta's instruction-tuned, text-only 70B model, released on December 6, 2024 with open weights under the Llama 3.3 Community License. Meta describes it as a "multilingual large language model" that is "optimized for multilingual dialogue use cases" and says it "outperforms many of the available open source and closed chat models on common industry benchmarks."

### Model specs

| Spec | Value |
|---|---|
| Developer | Meta |
| Released | December 6, 2024 |
| Parameters | 70B, transformer with grouped-query attention (GQA) |
| Input | Text |
| Output | Text |
| Context window | 131,072 tokens (128K) |
| Max output | 16,384 tokens on SandBase |
| Knowledge cutoff | December 2023 |
| Training data | 15T+ tokens of public data, tuned with SFT and RLHF |
| Languages | English, German, French, Italian, Portuguese, Hindi, Spanish, Thai |
| License | Llama 3.3 Community License (open weights) |

### Key capabilities

These points and scores come from Meta's model card.

- **Instruction following.** 92.1 on IFEval, above Llama 3.1 405B Instruct.
- **Code and math.** 88.4 on HumanEval and 77.0 on MATH (CoT).
- **Multilingual dialogue.** 91.1 on MGSM across the eight supported languages.
- **Tool use.** Meta says the model supports tool use in several formats.
- **Synthetic data and distillation.** The license allows using its outputs to improve other models.

### When to use it

- Assistant-style chat in the eight supported languages. Meta "strongly discourages" other languages without extra fine-tuning and system controls.
- Translation and localization of short product or support text.
- Generating synthetic training data, or distilling it into a smaller model.
- Low-cost text tasks that do not need images, reasoning or knowledge after December 2023.
- Meta says the model should run as part of a larger system with safeguards, such as [Llama Guard](/models/meta/llama-guard-4-12b).

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="meta/llama-3.3-70b-instruct",
    messages=[{"role": "user", "content": "Translate 'Your order has shipped.' into Spanish and Thai."}],
    max_tokens=512,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `top_k`, `frequency_penalty`, `presence_penalty`, `seed` and `stop`.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | No | Text-only model. |
| Reasoning | No | It is not a reasoning model; `reasoning_tokens` is always 0. |

### Example response

Real response to 'Translate "Your order has shipped and will arrive on Friday." into German, French and Hindi. One line per language.' through Chat Completions, trimmed.

```json
{
  "id": "59e3e0f4-dd20…",
  "object": "chat.completion",
  "model": "meta/llama-3.3-70b-instruct",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Ihre Bestellung ist versandt und wird am Freitag ankommen.\nVotre commande a été expédiée et arrivera vendredi.\nआपका ऑर्डर भेज दिया गया है और शुक्रवार को पहुंच जाएगा।"
      }
    }
  ],
  "usage": {
    "completion_tokens": 62,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 59,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 121
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.10 |
| Output | $0.32 |

### Related models

- [Llama Guard 4 12B](/models/meta/llama-guard-4-12b): Meta's safety classifier, to screen prompts and replies.
- [gpt-oss-120b](/models/openai/gpt-oss-120b): an open-weight model with reasoning, for harder text tasks.
- [Qwen3 32B](/models/alibaba/qwen3-32b): an open-weight multilingual text model with reasoning.

---
Machine-readable: [`catalog/models/meta/llama-3.3-70b-instruct.json`](../../../catalog/models/meta/llama-3.3-70b-instruct.json) · Store page: https://www.sandbase.ai/model/meta/llama-3.3-70b-instruct
