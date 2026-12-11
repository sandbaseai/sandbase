# Midjourney V8.1 API: pricing, parameters and code examples

`midjourney/midjourney-v8.1` · image generation model · Midjourney · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.089 to $0.133 per run, depending on parameters · **Modes:** async

Midjourney V8.1 text-to-image generation.

## Pricing

- Depends on parameters (`params.quality`).

| parameters | USD |
|---|---|
| quality="standard" | 0.089 |
| quality="hd" | 0.133 |

Formula: `(params.quality ?? "standard") == "hd" ? 0.133 : 0.089`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "midjourney/midjourney-v8.1", "prompt": "Square flash sale poster for a pair of white running shoes on a bright yellow background. A headline that reads exactly: \"FLASH SALE\". Show the old price \"Was $129.00\" with a strikethrough line, and the new price \"Now $89.00\" larger next to it. At the bottom, a line that reads exactly: \"Ends 2026.10.03\". Render the text exactly as written, with no other text anywhere in the image."}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('midjourney/midjourney-v8.1', {'prompt': 'Square flash sale poster for a pair of white running shoes on a bright yellow background. A headline that reads exactly: "FLASH SALE". Show the old price "Was $129.00" with a strikethrough line, and the new price "Now $89.00" larger next to it. At the bottom, a line that reads exactly: "Ends 2026.10.03". Render the text exactly as written, with no other text anywhere in the image.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("midjourney/midjourney-v8.1", {
  "prompt": "Square flash sale poster for a pair of white running shoes on a bright yellow background. A headline that reads exactly: \"FLASH SALE\". Show the old price \"Was $129.00\" with a strikethrough line, and the new price \"Now $89.00\" larger next to it. At the bottom, a line that reads exactly: \"Ends 2026.10.03\". Render the text exactly as written, with no other text anywhere in the image."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "midjourney/midjourney-v8.1", sandbase.Params{
	"prompt": "Square flash sale poster for a pair of white running shoes on a bright yellow background. A headline that reads exactly: \"FLASH SALE\". Show the old price \"Was $129.00\" with a strikethrough line, and the new price \"Now $89.00\" larger next to it. At the bottom, a line that reads exactly: \"Ends 2026.10.03\". Render the text exactly as written, with no other text anywhere in the image.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `speed` | string |  | Generation speed. one of: `draft`, `fast`; default `"fast"` |
| `prompt` | string | yes | Text prompt used to generate the image.  |
| `quality` | string |  | Output quality. HD is unavailable with draft speed. one of: `standard`, `hd`; default `"standard"` |

## Details

Midjourney V8.1 text-to-image and image-prompt generation with native Midjourney prompt parameters.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 1,024 characters. Text prompt with native Midjourney parameters such as --ar 16:9 --s 500. Put image URLs at the start for image prompts. |
| `speed` | `draft` / `fast` | `fast` | draft returns 24 small 0.5K sketches for the same price; fast returns 4 images. |
| `quality` | `standard` / `hd` | `standard` | hd renders native 2K. Not available with draft speed. |

### Billing

Billed per request, not per image.

| Mode | Price |
|---|---|
| Draft (24 sketches) | $0.089 |
| Fast, standard | $0.089 |
| Fast, HD | $0.133 |

Failed runs are not charged.

### Prompting

- Write native Midjourney syntax in the prompt: `--ar 16:9`, `--s 500`, `--chaos 15`, `--sref <url>`, `--seed`.
- Image prompts: put public image URLs at the start of the prompt. One image needs text after it.
- Use Draft to explore composition, then render the chosen idea with Fast + HD.
- Speed and quality are request fields; `--v`, `--niji`, `--fast`, `--hd` in the prompt are ignored.

### Limits

- Output: 4 images per request (24 sketches in Draft). Midjourney moderates each image, so you may receive fewer; the run is still billed if at least one image passes.
- Output links are valid for 7 days. Save results you want to keep.

### Also on SandBase

- `midjourney/midjourney-v8.1/variation`: Midjourney V8.1 Variation
- `midjourney/midjourney-v8.1/remix`: Midjourney V8.1 Remix
- `midjourney/midjourney-v8.1/edit`: Midjourney V8.1 Canvas Edit
- `midjourney/midjourney-v8.1/retexture`: Midjourney V8.1 Retexture
- `midjourney/midjourney-v8.1/upload-paint`: Midjourney V8.1 Upload Paint
- `midjourney/midjourney-v8.1/remove-bg`: Midjourney V8.1 Remove Background

---
Machine-readable: [`catalog/models/midjourney/midjourney-v8.1.json`](../../../catalog/models/midjourney/midjourney-v8.1.json) · Store page: https://www.sandbase.ai/model/midjourney/midjourney-v8.1
