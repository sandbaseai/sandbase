# ClarityAI models API: 2 endpoints with pricing and code examples

Call 2 ClarityAI models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`clarity-ai/clarity-upscaler`](../models/clarity-ai/clarity-upscaler.md) | Clarity Upscaler by ClarityAI - AI-powered image editing, style transfer, and transformation. Edit photos with natural language… | $0.03 per call |
| [`clarityai/crystal-video-upscaler`](../models/clarityai/crystal-video-upscaler.md) | Crystal Video Upscaler by ClarityAI enlarges an input video by a chosen scale factor (default 2×), as long as the upscaled result stays… | about $1.037 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clarity-ai/clarity-upscaler", "creativity": 0.2, "image": "https://static.sandbase.ai/examples/df9f57c7-f355-4956-8234-66814b391d82/input/32c81b8d-c107-4f98-a1b8-8d8af8bee862.jpg", "prompt": "detailed lunar surface, crisp crater rims, clean shadows, astrophotography", "resemblance": 0.85, "upscale_factor": 2}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
