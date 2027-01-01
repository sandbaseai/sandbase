# Hybrid API: 1 endpoints with pricing and code examples

Call 1 Hybrid endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hybrid/video-data`](../models/hybrid/video-data.md) | Parse a shared video link from Douyin, TikTok and other supported platforms and get the video details, author and no-watermark media URLs. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=hybrid%2Fvideo-data#inspect) |

## Quick start

[Preview `hybrid/video-data` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hybrid%2Fvideo-data) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hybrid/video-data", "url": "https://v.douyin.com/L4FJNR3/"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
