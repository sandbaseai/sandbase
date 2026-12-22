# Seedream 5.5 Layer Decomposition API: pricing, parameters and code examples

`bytedance/seedream/5.5/layer-decomposition` · image generation model · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $1.058 per call · **Modes:** async

Seedream 5.5 Layer Decomposition by ByteDance splits one image into a base image and up to 99 transparent PNG layers. Each layer comes back with its stacking order, its position on the base image, and a name and description, so the image can be rebuilt or edited layer by layer.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$1.058**

## Call it

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/seedream/5.5/layer-decomposition", "enable_text_recognition": true, "image": "https://static.sandbase.ai/examples/de994373-be63-46f8-82a6-eaac4ad195c0/input/36547ee9-8724-4b6a-96c1-5bd523bfbab9.png", "max_images": 4, "prompt": "Decompose the elements in the image into independent layers.", "resolution": "1k"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bytedance/seedream/5.5/layer-decomposition', {'enable_text_recognition': True, 'image': 'https://static.sandbase.ai/examples/de994373-be63-46f8-82a6-eaac4ad195c0/input/36547ee9-8724-4b6a-96c1-5bd523bfbab9.png', 'max_images': 4, 'prompt': 'Decompose the elements in the image into independent layers.', 'resolution': '1k'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bytedance/seedream/5.5/layer-decomposition", {
  "enable_text_recognition": true,
  "image": "https://static.sandbase.ai/examples/de994373-be63-46f8-82a6-eaac4ad195c0/input/36547ee9-8724-4b6a-96c1-5bd523bfbab9.png",
  "max_images": 4,
  "prompt": "Decompose the elements in the image into independent layers.",
  "resolution": "1k"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bytedance/seedream/5.5/layer-decomposition", sandbase.Params{
	"enable_text_recognition": true,
	"image": "https://static.sandbase.ai/examples/de994373-be63-46f8-82a6-eaac4ad195c0/input/36547ee9-8724-4b6a-96c1-5bd523bfbab9.png",
	"max_images": 4,
	"prompt": "Decompose the elements in the image into independent layers.",
	"resolution": "1k",
})
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string | yes | The image to decompose, as a file or URL (a data:image/png;base64,... URI also works). PNG or JPEG, 512×512 to 6000×6000 pixels, aspect ratio between 1:16 and 16:1, up to 30 MB.  |
| `prompt` | string |  | Optional. Which elements to split out. Leave empty to let the model pick the main elements.  |
| `max_images` | integer |  | Upper limit on returned images, base image included (2–100). The model may return fewer. Each returned image is billed. default `30`; range 2–100 |
| `resolution` | string |  | Size of the base image and each layer. auto keeps each one's original size (scaled into the 1K–2K range); 1k / 1.5k / 2k scale every output close to that tier. one of: `auto`, `1k`, `1.5k`, `2k`; default `"auto"` |
| `output_format` | string |  | File format of the base image. Layers are always transparent PNG. one of: `png`, `jpeg`; default `"png"` |
| `enable_text_recognition` | boolean |  | Also return OCR results (text, position, approximate font, size, color and style) for regular text layers. default `false` |

## Details

Seedream 5.5 Layer Decomposition splits one image into a base image and up to 99 transparent PNG layers in a single request. Every output carries its stacking order (`z_index`), its position on the base image (`bounding_box`), and a `name` and `description`, so you can rebuild the image or edit it layer by layer.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | file or URL, required | — | One image. A `data:image/png;base64,...` URI also works. PNG or JPEG, 512×512 to 6000×6000 px, aspect ratio 1:16 to 16:1, up to 30 MB. |
| `prompt` | string | — | Which elements to split out. Leave empty to let the model choose. |
| `max_images` | integer 2–100 | 30 | Upper limit on returned images, base image included. Larger values give finer splits. |
| `resolution` | `auto` / `1k` / `1.5k` / `2k` | `auto` | `auto` keeps each output's original size within the 1K–2K range; a tier scales every output close to it. |
| `enable_text_recognition` | boolean | `false` | Adds OCR results for regular text layers. |
| `output_format` | `png` / `jpeg` | `png` | Base image only; layers are always PNG. |

### Output

`outputs` lists the base image first (`z_index` 0), then each layer (`z_index` 1, 2, …, higher on top). Each item has:

| Field | Notes |
|---|---|
| `url` | Image URL. |
| `z_index` | Stacking order. |
| `bounding_box.absolute` | `[left, top, right, bottom]` in base-image pixels. |
| `bounding_box.normalized` | The same box on a 0–1000 scale, for canvases of any size. |
| `name`, `description` | What the layer contains. |
| `size` | Pixel size of this output, `WIDTHxHEIGHT`. |
| `text_recognition` | OCR result, on text layers when `enable_text_recognition` is on. |

### Billing

Each returned image (base image and layers) is billed, plus $0.008 for the input image.

| Resolution | Per returned image |
|---|---|
| `1k`, `1.5k` | $0.02 |
| `2k`, `auto` | $0.035 |

A request that returns 10 images at `2k` costs 10 × $0.035 + $0.008 = $0.358. The balance check reserves `max_images` images; you pay only for what is returned. Failed runs are not charged.

### Limits

- One input image per request.
- Requests with many layers can take a few minutes.
- If any layer fails, the whole request fails.

### Also on SandBase

Other Seedream 5.5 endpoints: `bytedance/seedream/5.5`, `bytedance/seedream/5.5/edit`.

---
Machine-readable: [`catalog/models/bytedance/seedream/5.5/layer-decomposition.json`](../../../../../catalog/models/bytedance/seedream/5.5/layer-decomposition.json) · Store page: https://www.sandbase.ai/model/bytedance/seedream/5.5/layer-decomposition
