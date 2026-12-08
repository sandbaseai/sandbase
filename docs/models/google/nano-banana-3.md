# Nano Banana 3 Text to Image API: pricing, parameters and code examples

`google/nano-banana-3` · image generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** from $0.0336 to $0.3542 per run, depending on parameters · **Modes:** async

Nano Banana 3 is Google's most precise fast image generation model, with native 1K to 8K output, extreme aspect ratios and optional web and image search grounding.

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
  -d '{"model": "google/nano-banana-3", "aspect_ratio": "16:9", "prompt": "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/nano-banana-3', {'aspect_ratio': '16:9', 'prompt': 'Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("google/nano-banana-3", {
  "aspect_ratio": "16:9",
  "prompt": "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "google/nano-banana-3", sandbase.Params{
	"aspect_ratio": "16:9",
	"prompt": "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prompt` | string | yes | The text prompt to generate an image from. default `"A photo of a close-up portrait of an elderly Japanese ceramicist with deep, sun-etched wrinkles and a warm, knowing smile. He is carefully inspecting a freshly glazed tea bowl. The setting is his rustic, sun-drenched workshop. The scene is illuminated by soft, golden hour light streaming through a window, highlighting the fine texture of the clay. Captured with an 85mm portrait lens, resulting in a soft, blurred background (bokeh). The overall mood is serene and masterful. Vertical portrait orientation."` |
| `background` | string |  | Background mode. auto lets the model decide from the prompt and input images; transparent returns an RGBA PNG with an alpha channel; opaque forces a solid background. one of: `auto`, `transparent`, `opaque`; default `"auto"` |
| `resolution` | string |  | The resolution of the image to generate. one of: `1K`, `2K`, `4K`, `8K`; default `"1K"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16`, `4:1`, `1:4` …; default `"1:1"` |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`; default `"png"` |
| `enable_web_search` | boolean |  | Enable Google web search grounding to provide background context for image generation. default `false` |
| `enable_image_search` | boolean |  | Enable Google image search to retrieve web images as visual background reference for generation. default `false` |

## Details

Nano Banana 3 (`gemini-nano-banana-3`) is Google's image model with 1K to 8K output, extreme aspect ratios up to 8:1, and optional web and image search grounding.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 50,000 characters. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` / `4:1` / `1:4` / `8:1` / `1:8` | `1:1` | Output frame shape. |
| `output_format` | `jpeg` / `png` | `png` | Output file format. |
| `resolution` | `1K` / `2K` / `4K` / `8K` | `1K` | Sets the per-image rate. |
| `background` | `auto` / `transparent` / `opaque` | `auto` | `transparent` returns an RGBA PNG with an alpha channel. |
| `enable_web_search` | boolean | false | Ground the image in Google Search results. |
| `enable_image_search` | boolean | false | Use image search results as visual references. |

### Billing

$0.0336 at 1K, $0.0504 at 2K, $0.113 at 4K, and $0.3402 at 8K per image, Google's list price. Turning on `enable_web_search` or `enable_image_search` adds $0.014 per request (charged once even if both are on).

| Request | 1K | 2K | 4K | 8K |
|---|---|---|---|---|
| One image | $0.0336 | $0.0504 | $0.113 | $0.3402 |

Failed runs are not charged.

### Prompting

- Turn on `enable_web_search` for real places, products, or events.
- Quote all text that must appear.
- 4K and 8K requests take noticeably longer; use 1K or 2K to iterate.

### Limits

- One image per request.

### Also on SandBase

Other Nano Banana endpoints: `google/nano-banana-3/edit`, `google/nano-banana-2`, `google/nano-banana-2/edit`, `google/nano-banana-2.1`, `google/nano-banana-2.1/edit`, `google/nano-banana-pro`, `google/nano-banana-pro/edit`.

---
Machine-readable: [`catalog/models/google/nano-banana-3.json`](../../../catalog/models/google/nano-banana-3.json) · Store page: https://www.sandbase.ai/model/google/nano-banana-3
