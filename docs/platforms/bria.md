# Bria models API: 1 endpoints with pricing and code examples

Call 1 Bria models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`bria/video/increase-resolution`](../models/bria/video/increase-resolution.md) | Video Increase Resolution by Bria enlarges a video under 30 seconds by 2× or 4×, optionally keeping its audio, and exports to MP4, MOV,… | about $0.7 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bria/video/increase-resolution", "desired_increase": "4", "output_container_and_codec": "mp4_h264", "video": "https://static.sandbase.ai/examples/5ca0be1c-f675-4476-b60f-7d19128444ab/input/95fe8c25-1194-4804-b701-7b0fc16a4c1b.mp4"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
