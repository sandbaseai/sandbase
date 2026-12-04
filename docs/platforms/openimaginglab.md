# openimaginglab models API: 1 endpoints with pricing and code examples

Call 1 openimaginglab models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`openimaginglab/flashvsr-plus`](../models/openimaginglab/flashvsr-plus.md) | FlashVSR+ by OpenImagingLab upscales a video 1× to 4× (capped at about 4K) with turbo, base or v1 weights, optional color correction, and… | about $0.156 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openimaginglab/flashvsr-plus", "color_fix": true, "preserve_audio": true, "temporal_compression": 2, "upscale_factor": 2, "video": "https://static.sandbase.ai/examples/2eca5a7e-a9ce-4ee8-87fe-c14e62bf4cc0/input/8e3b2e3b-1992-4c44-82a5-c8a07a9ca355.mp4", "video_output_type": "X264 (.mp4)", "video_quality": "high"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
