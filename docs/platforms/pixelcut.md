# Pixelcut models API: 1 endpoints with pricing and code examples

Call 1 Pixelcut models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`pixelcut/video-background-removal`](../models/pixelcut/video-background-removal.md) | Video Background Removal by Pixelcut - AI-powered video editing and transformation. Apply style transfer, motion control, lip-sync, and… | [variable (reference: $0.11)](https://sandbaseai.github.io/cli/?model=pixelcut%2Fvideo-background-removal#inspect) |

## Quick start

[Preview `pixelcut/video-background-removal` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=pixelcut%2Fvideo-background-removal) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixelcut/video-background-removal", "background": "transparent", "video": "https://static.sandbase.ai/examples/bb47a943-f192-440d-80df-9fa39cd46b80/input/cc84eec4-d3e3-442f-addc-92c8f5c39476.mp4"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
