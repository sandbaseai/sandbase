# PixVerse models API: 3 endpoints with pricing and code examples

Call 3 PixVerse models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`pixverse/c1/image-to-video`](../models/pixverse/c1/image-to-video.md) | PixVerse C1 Image to Video animates a first-frame image into a 1 to 15 second clip from a text prompt at 360p, 540p, 720p, or 1080p, with… | from $0.03 to $1.8 per run, depending on parameters |
| [`pixverse/music-video`](../models/pixverse/music-video.md) | PixVerse Music Video (VibeMV) turns a 10 second to 6 minute song into a music video in one of 16 visual styles, with optional character… | about $21.6 per call |
| [`pixverse/v6/image-to-video`](../models/pixverse/v6/image-to-video.md) | PixVerse V6 Image to Video animates a first-frame image into a 1 to 15 second clip from a text prompt at 360p to 1080p, with optional… | from $0.025 to $1.725 per run, depending on parameters |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/c1/image-to-video", "duration": 5, "image": "https://static.sandbase.ai/examples/a09384d3-ab9c-4857-848c-6714aae97c59/input/8979e456-7a5e-4fe1-9129-2c16875f78ba.jpg", "prompt": "The hoverbike lifts off, kicking up sand, and weaves between the giant hulls; the camera follows low behind", "resolution": "540p"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
