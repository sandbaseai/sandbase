# Image to Prompt API: pricing, parameters and code examples

`sandbase/image-to-prompt` · data API · SandBase · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.003 per run, depending on parameters · **Modes:** sync

Turn a picture into a text-to-image prompt and a negative prompt, written for Midjourney, Stable Diffusion or plain natural language.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003 |

Formula: `0.003`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase/image-to-prompt"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase/image-to-prompt', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sandbase/image-to-prompt", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sandbase/image-to-prompt", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sandbase/image-to-prompt` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string |  | Base64 JPEG, PNG or WebP (or a data URL), up to 1.5 MB. Send this or image_url.  |
| `style` | string |  | Prompt style: natural (default), midjourney or stable-diffusion. one of: `natural`, `midjourney`, `stable-diffusion` |
| `width` | integer |  | Optional image width in pixels, used for the aspect ratio (Midjourney gets --ar).  |
| `detail` | string |  | short or detailed (default). one of: `short`, `detailed` |
| `height` | integer |  | Optional image height in pixels.  |
| `image_url` | string |  | Public https URL of the picture. Send this or image.  |

## Details

Send a picture and get back a prompt that recreates it with a text-to-image model, plus a negative prompt.

### Input

- `image_url`: a public https URL, or `image`: base64 JPEG, PNG or WebP up to 1.5 MB.
- `style`: `natural` (default), `midjourney` or `stable-diffusion`.
- `detail`: `short` or `detailed` (default).
- `width`, `height`: optional. With Midjourney, a non-square picture gets `--ar`.

### Example

```bash
curl https://api.sandbase.ai/v1/api/sandbase/image-to-prompt \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"image_url":"https://example.com/beach.jpg","style":"midjourney"}'
```

The answer is in `outputs[0].data`: `prompt`, `negative_prompt`, `style`, `detail`, `aspect_ratio`, `model`.

### Price

$0.003 per call. Calls that fail (bad input, unreadable or refused picture) are not charged.

Pictures with nudity, sexual content or graphic violence are refused.

---
Machine-readable: [`catalog/models/sandbase/image-to-prompt.json`](../../../catalog/models/sandbase/image-to-prompt.json) · Store page: https://www.sandbase.ai/model/sandbase/image-to-prompt
