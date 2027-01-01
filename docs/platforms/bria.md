# Bria models API: 2 endpoints with pricing and code examples

Call 2 Bria models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bria/video/background-removal/3.0`](../models/bria/video/background-removal/3.0.md) | Video Background Removal 3.0 by Bria - AI-powered video editing and transformation. Apply style transfer, motion control, lip-sync, and… | [variable (reference: $0.25)](https://sandbaseai.github.io/cli/?model=bria%2Fvideo%2Fbackground-removal%2F3.0#inspect) |
| [`bria/video/increase-resolution`](../models/bria/video/increase-resolution.md) | Video Increase Resolution by Bria enlarges a video under 30 seconds by 2× or 4×, optionally keeping its audio, and exports to MP4, MOV,… | [variable (reference: $0.7)](https://sandbaseai.github.io/cli/?model=bria%2Fvideo%2Fincrease-resolution#inspect) |

## Quick start

[Preview `bria/video/background-removal/3.0` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bria%2Fvideo%2Fbackground-removal%2F3.0) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bria/video/background-removal/3.0", "background_color": "White", "output_container_and_codec": "mp4_h264", "preserve_audio": true, "video": "https://static.sandbase.ai/examples/5d44d42b-1ded-49f7-8cdc-f47d47f69c70/input/bf9c8126-cb7e-442b-a110-cc917c9fa312.mp4"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
