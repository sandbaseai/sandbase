# TypeSafe: Jev 1.14 API: pricing, parameters and code examples

`typesafe/jev-1.14` · LLM · TypeSafe · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.042 input / $0 output per 1M tokens · **Modes:** sync

Jev 1.14 is the latest version of Jev, TypeSafe AI's flagship and first public System One model, which makes structured decisions for software instead of generating text. Given a state and typed questions, it returns a chosen option, a rubric score or the probability that a statement is true, with confidence estimates that code can threshold. Compared with Jev 1.13 it brings small improvements across the board, with the largest gains in multilingual support. TypeSafe positions it for automated decision points that software can branch on, sort or route with, with complex judgments split into atomic questions combined in code.

## Pricing

- Input **$0.042** / output **$0** per 1M tokens (USD)

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "typesafe/jev-1.14", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='typesafe/jev-1.14', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "typesafe/jev-1.14", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "typesafe/jev-1.14", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `decisions`
## Details

Jev 1.14 is the current version of Jev, TypeSafe's flagship model and its first System One model, released on October 14, 2026. It does not write text. TypeSafe built System One models "to make fast, structured decisions that software can use directly": you send a state and typed questions, and Jev returns "typed values and probability distributions that your code can branch on, sort by, and route with."

### Model specs

| Spec | Value |
|---|---|
| Developer | TypeSafe |
| Released | October 14, 2026 |
| Input | A `state` (text, JSON or images) and typed `questions` |
| Output | Typed answers with probabilities and confidence. No generated text. |
| Context | 64K tokens per request (state plus all questions) and 32K per question; 262K for both with TypeSafe's long-context mode |
| Question types | Choice, Score, Noul (true/false probability), Box (bounding box in an image) |
| Vendor model ID | `jev-1.14.0` |

### Key capabilities

These points come from TypeSafe's documentation and changelog.

- **Four question types in one request.** Choice picks an option from a list, Score places the state on an ordered rubric, Noul gives the probability that a statement is true, and Box locates something in an image. Any mix can go in a single request.
- **Parallel, isolated questions.** TypeSafe says questions are "evaluated in parallel and in isolation against the same state", so "adding questions barely changes the response time" and does not cause context rot.
- **Calibrated output.** Choice, Score and Box answers include a `confidence` value and a probability for each option, which code can threshold.
- **New in 1.14.** Better multilingual support, the Box question type, and images in the `state`, `instructions` or `criteria`. Box questions need Jev 1.14.

### When to use it

- Routing support tickets, messages or documents to a team or queue.
- Scoring content on a rubric, such as tone, risk or quality, and sorting by the score.
- Yes/no checks that code can threshold, such as "this message asks for a refund."
- Finding an object in an image with a Box question.
- TypeSafe recommends one specific, well-scoped thing per question; split a judgment that needs extended reasoning into several questions. For generated text, use a chat model instead.

### Call it

Jev uses the Decisions API (`POST /v1/decisions`), not Chat Completions.

```bash
curl https://api.sandbase.ai/v1/decisions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "typesafe/jev-1.14",
    "state": "Customer email: \"I was charged twice for my Pro plan this month. Please refund the extra charge today.\"",
    "questions": {
      "team": {"type": "choice", "instructions": "Which team should handle this message",
               "criteria": {"billing": "Charges, refunds or plans", "technical": "Bugs, crashes or outages", "sales": "Quotes or new accounts"}},
      "frustration": {"type": "score", "instructions": "How frustrated the writer is",
                      "criteria": ["Calm", "Annoyed", "Very frustrated"]},
      "urgent": {"type": "noul", "instructions": "The writer asks for action within a day"}
    }
  }'
```

For Choice, `criteria` maps each label to a description. For Score, `criteria` is an ordered list and the score runs from 0 to its last index. Noul takes only `instructions`.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Choice, Score and Noul | Yes | Mixed in one request; each answer has its `type`, and Choice and Score include `probabilities` and `confidence`. |
| Image input | Yes | An `image_url` part with a `data:` URI in `state`. |
| Box questions | Yes | With a `data:` URI image, returns `top`, `bottom`, `left` and `right` as fractions of the image. The same request with an https image URL returned a 400 error. |
| Streaming | No | The Decisions API returns one JSON response. |

### Example response

Real response to the request in "Call it", with the email "I was charged twice for my Pro plan this month. Please refund the extra charge today, this is the second time."

```json
{
  "answers": {
    "frustration": {
      "confidence": 0.64,
      "legend": {
        "0": "Calm",
        "1": "Annoyed",
        "2": "Very frustrated"
      },
      "probabilities": {
        "0": 0,
        "1": 0.76,
        "2": 0.24
      },
      "score": 1.23,
      "type": "score"
    },
    "team": {
      "choice": "billing",
      "confidence": 1,
      "probabilities": {
        "billing": 1,
        "sales": 0,
        "technical": 0
      },
      "type": "choice"
    },
    "urgent": {
      "noul": 0.96,
      "type": "noul"
    }
  },
  "id": "87c18a2e-aedd…",
  "model": "typesafe/jev-1.14",
  "usage": {
    "input_tokens": 415,
    "output_tokens": 70
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.042 |
| Output | Free |

Only input tokens are billed: the state and the questions.

### Related models

- [Jev 1.13](/models/typesafe/jev-1.13): the previous Jev version, without Box questions.

---
Machine-readable: [`catalog/models/typesafe/jev-1.14.json`](../../../catalog/models/typesafe/jev-1.14.json) · Store page: https://www.sandbase.ai/model/typesafe/jev-1.14
