# Nano Banana 3 Edit API: pricing, parameters and code examples

`google/nano-banana-3/edit` · image generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.0336 to $0.3542 per run, depending on parameters · **Modes:** async

Nano Banana 3 Edit is Google's most precise image editing model, merging multiple reference images with strong subject consistency and 1K to 8K output.

## Pricing

- Depends on parameters (`params.enable_image_search`, `params.enable_web_search`, `params.resolution`).

| parameters | USD |
|---|---|
| enable_image_search=false, enable_web_search=false, resolution="1K" | 0.0336 |
| enable_image_search=false, enable_web_search=false, resolution="2K" | 0.0504 |
| enable_image_search=false, enable_web_search=false, resolution="4K" | 0.113 |
| enable_image_search=false, enable_web_search=false, resolution="8K" | 0.3402 |
| enable_image_search=false, enable_web_search=true, resolution="1K" | 0.0476 |
| enable_image_search=false, enable_web_search=true, resolution="2K" | 0.0644 |
| enable_image_search=false, enable_web_search=true, resolution="4K" | 0.127 |
| enable_image_search=false, enable_web_search=true, resolution="8K" | 0.3542 |
| enable_image_search=true, enable_web_search=false, resolution="1K" | 0.0476 |
| enable_image_search=true, enable_web_search=false, resolution="2K" | 0.0644 |
| enable_image_search=true, enable_web_search=false, resolution="4K" | 0.127 |
| enable_image_search=true, enable_web_search=false, resolution="8K" | 0.3542 |
| enable_image_search=true, enable_web_search=true, resolution="1K" | 0.0476 |
| enable_image_search=true, enable_web_search=true, resolution="2K" | 0.0644 |
| enable_image_search=true, enable_web_search=true, resolution="4K" | 0.127 |
| enable_image_search=true, enable_web_search=true, resolution="8K" | 0.3542 |

Formula: `((params.resolution ?? "1K") == "8K" ? 0.3402 : (params.resolution ?? "1K") == "4K" ? 0.113 : (params.resolution ?? "1K") == "2K" ? 0.0504 : 0.0336) + (((params.enable_web_search ?? false) || (params.enable_image_search ?? false)) ? 0.014 : 0.0)`

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/nano-banana-3/edit", "aspect_ratio": "16:9", "images": ["https://static.sandbase.ai/examples/c76458c7-64ee-4237-9b3b-0733fc744075/input/92b5656e-645a-4cc8-b35a-44e3fbb55191.png", "https://static.sandbase.ai/examples/c76458c7-64ee-4237-9b3b-0733fc744075/input/ddbfa5e0-a11c-431a-a36b-6f7c917cd77e.png"], "prompt": "Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/nano-banana-3/edit', {'aspect_ratio': '16:9', 'images': ['https://static.sandbase.ai/examples/c76458c7-64ee-4237-9b3b-0733fc744075/input/92b5656e-645a-4cc8-b35a-44e3fbb55191.png', 'https://static.sandbase.ai/examples/c76458c7-64ee-4237-9b3b-0733fc744075/input/ddbfa5e0-a11c-431a-a36b-6f7c917cd77e.png'], 'prompt': 'Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment.'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("google/nano-banana-3/edit", {
  "aspect_ratio": "16:9",
  "images": [
    "https://static.sandbase.ai/examples/c76458c7-64ee-4237-9b3b-0733fc744075/input/92b5656e-645a-4cc8-b35a-44e3fbb55191.png",
    "https://static.sandbase.ai/examples/c76458c7-64ee-4237-9b3b-0733fc744075/input/ddbfa5e0-a11c-431a-a36b-6f7c917cd77e.png"
  ],
  "prompt": "Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment."
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "google/nano-banana-3/edit", sandbase.Params{
	"aspect_ratio": "16:9",
	"images": []any{"https://static.sandbase.ai/examples/c76458c7-64ee-4237-9b3b-0733fc744075/input/92b5656e-645a-4cc8-b35a-44e3fbb55191.png", "https://static.sandbase.ai/examples/c76458c7-64ee-4237-9b3b-0733fc744075/input/ddbfa5e0-a11c-431a-a36b-6f7c917cd77e.png"},
	"prompt": "Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment.",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `images` | array | yes | The URLs of the images to use for image-to-image generation or image editing.  |
| `prompt` | string | yes | The text prompt to generate an image from. default `"Make a 3 panel comic in a gritty, noir art style with high-contrast black and white inks. Put the character in a humurous scene."` |
| `background` | string |  | Background mode. auto lets the model decide from the prompt and input images; transparent returns an RGBA PNG with an alpha channel; opaque forces a solid background. one of: `auto`, `transparent`, `opaque`; default `"auto"` |
| `resolution` | string |  | The resolution of the image to generate. one of: `1K`, `2K`, `4K`, `8K`; default `"1K"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. Leave empty to keep the aspect ratio of the input image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16`, `4:1`, `1:4` … |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`; default `"png"` |
| `enable_web_search` | boolean |  | Enable Google web search grounding to provide background context for image generation. default `false` |
| `enable_image_search` | boolean |  | Enable Google image search to retrieve web images as visual background reference for generation. default `false` |

## Details

Edit or combine images with Nano Banana 3. Send images with an instruction to restyle, retouch, swap objects, or merge several inputs into one scene.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `images` | image URL[], required | — | Images to edit or combine, Image 1, Image 2, … |
| `prompt` | string, required | — | Up to 50,000 characters. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` / `4:1` / `1:4` / `8:1` / `1:8` | — | Omit to follow the first input image. |
| `output_format` | `jpeg` / `png` | `png` | Output file format. |
| `resolution` | `1K` / `2K` / `4K` / `8K` | `1K` | Sets the per-image rate. |
| `background` | `auto` / `transparent` / `opaque` | `auto` | `transparent` returns an RGBA PNG with an alpha channel. |
| `enable_web_search` | boolean | false | Ground the image in Google Search results. |
| `enable_image_search` | boolean | false | Use image search results as visual references. |

### Billing

$0.0336 at 1K, $0.0504 at 2K, $0.113 at 4K, and $0.3402 at 8K per image, Google's list price. Input images are not metered. Turning on `enable_web_search` or `enable_image_search` adds $0.014 per request (charged once even if both are on).

| Request | 1K | 2K | 4K | 8K |
|---|---|---|---|---|
| One image | $0.0336 | $0.0504 | $0.113 | $0.3402 |

Failed runs are not charged.

### Prompting

- Say which image is the base and what each other image contributes.
- List what must not change.
- 4K and 8K requests take noticeably longer; use 1K or 2K to iterate.

### Limits

- One image per request.

### Also on SandBase

Other Nano Banana endpoints: `google/nano-banana-3`, `google/nano-banana-2`, `google/nano-banana-2/edit`, `google/nano-banana-2.1`, `google/nano-banana-2.1/edit`, `google/nano-banana-pro`, `google/nano-banana-pro/edit`.

---
Machine-readable: [`catalog/models/google/nano-banana-3/edit.json`](../../../../catalog/models/google/nano-banana-3/edit.json) · Store page: https://www.sandbase.ai/model/google/nano-banana-3/edit
