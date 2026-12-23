# Topaz Labs models API: 3 endpoints with pricing and code examples

Call 3 Topaz Labs models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`topaz/bit-depth/video`](../models/topaz/bit-depth/video.md) | Topaz Bit Depth converts 8-bit SDR video to 10-bit with Topaz Labs Hyperion 3, removing banding in gradients while keeping the source… | about $1.2 per call |
| [`topaz/upscale/image`](../models/topaz/upscale/image.md) | Upscale Image is Topaz Labs's intelligent image editing model. Transform, retouch, and reimagine existing images using text prompts - from… | about $0.08 per call |
| [`topaz/upscale/video`](../models/topaz/upscale/video.md) | Topaz Video Upscale enlarges a video 1× to 4× and cleans it up with adjustable noise, halo and compression-artifact reduction, detail… | about $0.1 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "topaz/bit-depth/video", "video": "https://static.sandbase.ai/admin-assets/2026/12/f45ada96-d994-4a79-bbb9-121fc5f02857.mp4"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
