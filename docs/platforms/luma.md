# Luma models API: 2 endpoints with pricing and code examples

Call 2 Luma models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`luma/ray/3.2/image-to-video`](../models/luma/ray/3.2/image-to-video.md) | Agent Ray 3.2 by Luma - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion,… | from $0.5 to $12 per run, depending on parameters |
| [`luma/ray/3.2/text-to-video`](../models/luma/ray/3.2/text-to-video.md) | Luma Ray 3.2 Text to Video generates a 5 or 10 second clip from a text prompt at 540p, 720p, or 1080p, with an optional seamless loop or… | from $0.5 to $4 per run, depending on parameters |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "luma/ray/3.2/image-to-video", "aspect_ratio": "1:1", "duration": 5, "image": "https://static.sandbase.ai/examples/e00fa4a9-e7da-4eb0-aa13-edbc8559060c/input/09e76607-3ee1-4bc9-89de-d9aa535d6043.jpg", "loop": true, "prompt": "Gentle looping motion: the windmill turns, chimney smoke curls, the river sparkles and a glow pulses at the top of the tower", "resolution": "720p"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
