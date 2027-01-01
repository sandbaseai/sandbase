# Sand AI models API: 8 endpoints with pricing and code examples

Call 8 Sand AI models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sandai/magi-2`](../models/sandai/magi-2.md) | MAGI-2 by Sand AI turns text, a first and last frame, or reference images, videos and audio into a 1080p video of 4 to 30 seconds with… | [$0.32–$2.4 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=sandai%2Fmagi-2#inspect) |
| [`sandai/magi-2.5`](../models/sandai/magi-2.5.md) | MAGI-2.5 by Sand AI turns text, a first and last frame, or reference images, videos and audio into a 1080p video of 4 to 30 seconds with… | [variable (reference: $0.4)](https://sandbaseai.github.io/cli/?model=sandai%2Fmagi-2.5#inspect) |
| [`sandai/magi-2.5/image-to-video`](../models/sandai/magi-2.5/image-to-video.md) | MAGI-2.5 by Sand AI animates a first frame, or a first and last frame, into a 1080p video of 4 to 30 seconds with native audio. | [$0.32–$2.4 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=sandai%2Fmagi-2.5%2Fimage-to-video#inspect) |
| [`sandai/magi-2.5/reference-to-video`](../models/sandai/magi-2.5/reference-to-video.md) | MAGI-2.5 by Sand AI creates a 1080p video of 4 to 30 seconds with native audio, guided by up to 10 reference images, 5 video clips and 5… | [variable (reference: $0.4)](https://sandbaseai.github.io/cli/?model=sandai%2Fmagi-2.5%2Freference-to-video#inspect) |
| [`sandai/magi-2.5/text-to-video`](../models/sandai/magi-2.5/text-to-video.md) | MAGI-2.5 by Sand AI turns a text prompt into a 1080p video of 4 to 30 seconds with native audio, with strong instruction following,… | [$0.32–$2.4 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=sandai%2Fmagi-2.5%2Ftext-to-video#inspect) |
| [`sandai/magi-2/image-to-video`](../models/sandai/magi-2/image-to-video.md) | MAGI-2 by Sand AI animates a first frame, or a first and last frame, into a 1080p video of 4 to 30 seconds with native audio. | [$0.32–$2.4 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=sandai%2Fmagi-2%2Fimage-to-video#inspect) |
| [`sandai/magi-2/reference-to-video`](../models/sandai/magi-2/reference-to-video.md) | MAGI-2 by Sand AI creates a 1080p video of 4 to 30 seconds with native audio, guided by up to 10 reference images, 5 video clips and 5… | [$0.32–$2.4 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=sandai%2Fmagi-2%2Freference-to-video#inspect) |
| [`sandai/magi-2/text-to-video`](../models/sandai/magi-2/text-to-video.md) | MAGI-2 by Sand AI turns a text prompt into a 1080p video of 4 to 30 seconds with native audio, with strong instruction following, complex… | [$0.32–$2.4 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=sandai%2Fmagi-2%2Ftext-to-video#inspect) |

## Quick start

[Preview `sandai/magi-2` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sandai%2Fmagi-2) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandai/magi-2", "aspect_ratio": "16:9", "audios": ["https://static.sandbase.ai/examples/73bbfb3e-ad14-4a3c-b36c-1de58a2b3f68/input/9f8680a0-c8af-48b5-92c7-60eeee8c161e.wav"], "duration": 5, "prompt": "The character from @Video1 performs the same moves on a glowing stage in a futuristic arena, laser beams sweeping in time with @Audio1, crowd silhouettes below", "videos": ["https://static.sandbase.ai/examples/73bbfb3e-ad14-4a3c-b36c-1de58a2b3f68/input/981d96e9-3d01-483f-b708-98844aac05df.mp4"]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
