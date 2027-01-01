# MeiGen-AI models API: 3 endpoints with pricing and code examples

Call 3 MeiGen-AI models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`meigen/infinitetalk/image-to-video`](../models/meigen/infinitetalk/image-to-video.md) | InfiniteTalk turns a portrait image and speech audio into a long-form talking video with natural lip sync, head and body motion. | [variable (reference: $2.32)](https://sandbaseai.github.io/cli/?model=meigen%2Finfinitetalk%2Fimage-to-video#inspect) |
| [`meigen/infinitetalk/text-to-video`](../models/meigen/infinitetalk/text-to-video.md) | InfiniteTalk speaks the given text with a chosen voice and animates the portrait into a talking video. | [variable (reference: $2.32)](https://sandbaseai.github.io/cli/?model=meigen%2Finfinitetalk%2Ftext-to-video#inspect) |
| [`meigen/infinitetalk/video-to-video`](../models/meigen/infinitetalk/video-to-video.md) | InfiniteTalk dubs an existing video: it re-animates lips, face and body to match new speech audio. | [variable (reference: $3.48)](https://sandbaseai.github.io/cli/?model=meigen%2Finfinitetalk%2Fvideo-to-video#inspect) |

## Quick start

[Preview `meigen/infinitetalk/image-to-video` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=meigen%2Finfinitetalk%2Fimage-to-video) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meigen/infinitetalk/image-to-video", "audio": "https://static.sandbase.ai/examples/d33fa92a-e37d-4e1b-ae63-7dc37efcf42f/input/eb358b1f-cd6a-45d4-b926-27a4bdc68388.mp3", "image": "https://static.sandbase.ai/examples/d33fa92a-e37d-4e1b-ae63-7dc37efcf42f/input/cd175c0b-f141-4ec1-8f8b-9fcf5c063865.png", "num_frames": 41, "prompt": "A woman with colorful hair talking on a podcast.", "resolution": "480p"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
