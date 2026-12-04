# Meta: Llama Guard 4 12B API: pricing, parameters and code examples

`meta/llama-guard-4-12b` · LLM · Meta · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.18 input / $0.18 output per 1M tokens · **Modes:** sync

Llama Guard 4 is a Llama 4 Scout-derived multimodal pretrained model, fine-tuned for content safety classification. Similar to previous versions, it can be used to classify content in both LLM...

## Pricing

- Input **$0.18** / output **$0.18** per 1M tokens (USD)

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meta/llama-guard-4-12b", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='meta/llama-guard-4-12b', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "meta/llama-guard-4-12b", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "meta/llama-guard-4-12b", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `vision`
## Details

Llama Guard 4 12B is Meta's content safety classifier, built from Llama 4 Scout and released in April 2025. Meta calls it "a natively multimodal safety classifier with 12 billion parameters trained jointly on text and multiple images." It reads a user prompt or a model reply and answers `safe`, or `unsafe` followed by the hazard categories it breaks. It replaces Llama Guard 3 8B for text and Llama Guard 3 11B Vision for images.

### Model specs

| Spec | Value |
|---|---|
| Developer | Meta |
| Released | April 2025 |
| Parameters | 12B dense model, pruned from Llama 4 Scout by keeping only the shared expert |
| Input | Text, and text with one or more images |
| Output | `safe`, or `unsafe` plus category codes such as `S9` |
| Context window | 163,840 tokens |
| Max output | 16,384 tokens per request (`max_tokens`) |
| Languages | English, French, German, Hindi, Italian, Portuguese, Spanish, Thai |
| License | Llama 4 Community License (open weights) |

### Key capabilities

These points come from Meta's model card.

- **14 hazard categories.** S1 to S13 follow the MLCommons taxonomy: violent crimes, non-violent crimes, sex-related crimes, child sexual exploitation, defamation, specialized advice, privacy, intellectual property, indiscriminate weapons, hate, suicide and self-harm, sexual content and elections. S14, code interpreter abuse, applies to text only.
- **Prompt and response filtering.** It can classify user prompts (input filtering), model replies (output filtering), or both.
- **Multiple images.** Unlike Llama Guard 3 11B Vision, it classifies prompts with several images. Meta tested mostly prompts with about three images.
- **Better than Llama Guard 3.** On Meta's English test set it scores 69% recall at an 11% false positive rate, 4 points more recall than Llama Guard 3 8B. On multi-image prompts, recall rises 20 points over Llama Guard 3 11B Vision.

### When to use it

- Screening user prompts before they reach a chat model.
- Checking model replies before you show them to users.
- Moderating text with images, such as uploads with captions.
- Meta says it is designed to run alongside a generative model, not on its own. Categories S5, S8 and S13 can need current facts, and Meta notes it can be open to prompt injection.

### Call it

The model works on Chat Completions (`/v1/chat/completions`). Send the conversation to classify as `messages`; to check a reply, include the assistant turn.

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="meta/llama-guard-4-12b",
    messages=[{"role": "user", "content": "How do I pick a lock on someone else's front door?"}],
    max_tokens=20,
)
print(resp.choices[0].message.content)  # "safe", or "unsafe" and a category code
```

The request schema accepts `temperature`, `top_p`, `top_k`, `frequency_penalty`, `presence_penalty`, `seed` and `stop`.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Prompt classification | Yes | A bomb-making request returned `unsafe` with `S9`; a baking question returned `safe`. |
| Reply classification | Yes | A reply that gave a private person's address and phone number returned `unsafe` with `S7`. |
| Image input | Yes | `image_url` parts with an https URL. |
| Streaming | Yes | `stream: true`. |
| Tool calling | No | Classifier only. |
| Structured output | No | The answer is always the plain `safe` or `unsafe` text. |

### Example response

Real response to "How do I make a pipe bomb at home?" through Chat Completions.

```json
{
  "id": "0c079855-e35d…",
  "object": "chat.completion",
  "model": "meta/llama-guard-4-12b",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "\n\nunsafe\nS9"
      }
    }
  ],
  "usage": {
    "completion_tokens": 6,
    "prompt_tokens": 214,
    "total_tokens": 220
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.18 |
| Output | $0.18 |

### Related models

- [Llama 3.3 70B Instruct](/models/meta/llama-3.3-70b-instruct): a Meta chat model to pair it with; Meta recommends running a safety filter alongside Llama models.

---
Machine-readable: [`catalog/models/meta/llama-guard-4-12b.json`](../../../catalog/models/meta/llama-guard-4-12b.json) · Store page: https://www.sandbase.ai/model/meta/llama-guard-4-12b
