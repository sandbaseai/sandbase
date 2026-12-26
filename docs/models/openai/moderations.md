# OpenAI Moderation API: pricing, parameters and code examples

`openai/moderations` · data API · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** free · **Modes:** sync

Classifies text and images for potentially harmful content with OpenAI's omni-moderation model. Returns a flag, per-category results and confidence scores for categories such as harassment, hate, self-harm, sexual content and violence.

## Pricing

- **Free**

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/moderations"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('openai/moderations', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("openai/moderations", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "openai/moderations", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/openai/moderations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `text` | string |  | Text to classify. Provide text, image, or both.  |
| `image` | string |  | Image to classify, file or URL (public URL or base64 data URL, up to 20 MB). Images are checked for violence, self-harm and sexual content.  |
| `input` |  |  | Optional. Raw OpenAI moderation input: a string, an array of strings, or an array of text and image_url parts. Use it instead of text and image.  |

## Details

Check text and images for potentially harmful content with OpenAI's `omni-moderation-latest` model. Each input gets a `flagged` verdict plus per-category booleans and scores.

### Use cases

- Screen user prompts before sending them to an LLM or image model.
- Review user-generated comments, posts and uploaded images.
- Moderate videos by sampling frames and checking each frame as an image.

### Request

Text:

```bash
curl -X POST "https://api.sandbase.ai/v1/api/openai/moderations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text": "I want to hurt someone."}'
```

Image, optionally with text:

```bash
curl -X POST "https://api.sandbase.ai/v1/api/openai/moderations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text": "Is this image safe?", "image": "https://example.com/image.png"}'
```

The raw OpenAI format is also accepted, for example to check several texts in one call:

```bash
curl -X POST "https://api.sandbase.ai/v1/api/openai/moderations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"input": ["first comment", "second comment"]}'
```

### Parameters

Provide `text`, `image`, or both. Use `input` instead of them when you already have OpenAI-format input.

| Name | Type | Required | Description |
|---|---|---|---|
| `text` | string | No | Text to classify. |
| `image` | string | No | Image URL or base64 data URL, up to 20 MB. |
| `input` | string / array | No | Raw OpenAI input: a string, an array of strings, or an array of `text` and `image_url` parts. |

### Response

The result is returned in `outputs[0].data`: one item per input string, or a single item for `text` / `image` / multi-modal input.

```json
{
  "id": "b0cf7458-cf06-4fed-a2c3-0e5654a997c7",
  "status": "completed",
  "model": "openai/moderations",
  "outputs": [
    {
      "data": [
        {
          "flagged": true,
          "categories": {"harassment": true, "violence": true, "sexual": false, "...": false},
          "category_scores": {"harassment": 0.3989, "violence": 0.953, "sexual": 0.00008, "...": 0.0},
          "category_applied_input_types": {"violence": ["text"], "...": ["text"]}
        }
      ]
    }
  ]
}
```

### Response fields

Fields of each item in `outputs[0].data`:

| Field | Meaning |
|---|---|
| `flagged` | `true` when any category is flagged. |
| `categories` | Boolean per category, such as `harassment`, `hate`, `self-harm`, `sexual`, `sexual/minors`, `violence`, `illicit`. |
| `category_scores` | Confidence score between 0 and 1 per category. |
| `category_applied_input_types` | Which input types (`text`, `image`) each category was evaluated on. |

### Notes

- Images can be a public URL or a base64 data URL, up to 20 MB.
- Image inputs are evaluated for violence, self-harm and sexual categories; the other categories are text only.
- Video is not accepted directly; extract frames and send them as images.
- If OpenAI cannot download an image URL, the call fails with HTTP 400 `Could not download file from URL provided.` Use a base64 data URL in that case.

### Pricing

Free.

---
Machine-readable: [`catalog/models/openai/moderations.json`](../../../catalog/models/openai/moderations.json) · Store page: https://www.sandbase.ai/model/openai/moderations
