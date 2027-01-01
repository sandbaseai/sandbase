# Vidu models on SandBase · Pricing and examples

Choose a category, then open an ID for pricing, inputs and code examples.

- [Video models (20)](#video-models)
- [Image models (3)](#image-models)
- [Quick start](#quick-start)

[Search Vidu in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Vidu%22) · Add keywords or filter by type and price. No API key required.

## Video models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`vidu/2.0/image-to-video`](../models/vidu/2.0/image-to-video.md) | Vidu 2.0 image-to-video animates a first-frame image into a 4 second clip from a text prompt, with adjustable motion strength. | [$0.3 per run](https://sandbaseai.github.io/cli/?model=vidu%2F2.0%2Fimage-to-video#inspect) |
| [`vidu/2.0/reference-to-video`](../models/vidu/2.0/reference-to-video.md) | Vidu 2.0 reference-to-video generates a 4 second clip that keeps the subjects of one or more reference images, guided by a text prompt. | [$0.4 per run](https://sandbaseai.github.io/cli/?model=vidu%2F2.0%2Freference-to-video#inspect) |
| [`vidu/2.0/start-end-to-video`](../models/vidu/2.0/start-end-to-video.md) | Vidu 2.0 start-end-to-video generates a 4 second clip that moves from a start frame to an end frame, guided by a text prompt. | [$0.2 per run](https://sandbaseai.github.io/cli/?model=vidu%2F2.0%2Fstart-end-to-video#inspect) |
| [`vidu/2.0/template-to-video`](../models/vidu/2.0/template-to-video.md) | Vidu 2.0 template-to-video turns one or more photos into a short clip using one of 181 effect templates such as hug, kiss or dreamy wedding. | [$0.3 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vidu%2F2.0%2Ftemplate-to-video#inspect) |
| [`vidu/q1/image-to-video`](../models/vidu/q1/image-to-video.md) | Vidu Q1 image-to-video animates a first-frame image into a 5 second 1080p clip from a text prompt, with adjustable motion strength. | [$0.4 per run](https://sandbaseai.github.io/cli/?model=vidu%2Fq1%2Fimage-to-video#inspect) |
| [`vidu/q1/reference-to-video`](../models/vidu/q1/reference-to-video.md) | Vidu Q1 reference-to-video generates a 5 second clip that keeps the subjects of up to 7 reference images, with optional background music. | [$0.4 per run](https://sandbaseai.github.io/cli/?model=vidu%2Fq1%2Freference-to-video#inspect) |
| [`vidu/q1/start-end-to-video`](../models/vidu/q1/start-end-to-video.md) | Vidu Q1 start-end-to-video generates a clip that moves from a start frame to an end frame, guided by a text prompt. | [$0.4 per run](https://sandbaseai.github.io/cli/?model=vidu%2Fq1%2Fstart-end-to-video#inspect) |
| [`vidu/q1/text-to-video`](../models/vidu/q1/text-to-video.md) | Vidu Q1 text-to-video generates a 5 second 1080p clip from a text prompt, in general or anime style. | [$0.4 per run](https://sandbaseai.github.io/cli/?model=vidu%2Fq1%2Ftext-to-video#inspect) |
| [`vidu/q2/image-to-video/pro`](../models/vidu/q2/image-to-video/pro.md) | Vidu Q2 Pro image-to-video animates a first-frame image, optionally toward an end frame, into a 2 to 8 second clip at 720p or 1080p, with… | [$0.2–$1 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=vidu%2Fq2%2Fimage-to-video%2Fpro#inspect) |
| [`vidu/q2/image-to-video/turbo`](../models/vidu/q2/image-to-video/turbo.md) | Vidu Q2 Turbo image-to-video is the faster, lower-cost Q2 tier: animate a first-frame image, optionally toward an end frame, into a 2 to 8… | [$0.1–$0.55 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=vidu%2Fq2%2Fimage-to-video%2Fturbo#inspect) |
| [`vidu/q2/reference-to-video/pro`](../models/vidu/q2/reference-to-video/pro.md) | Vidu Q2 Pro reference-to-video generates a 1 to 8 second clip from reference images and reference videos at 540p to 1080p, with optional… | [$0.2–$1 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=vidu%2Fq2%2Freference-to-video%2Fpro#inspect) |
| [`vidu/q2/text-to-video`](../models/vidu/q2/text-to-video.md) | Vidu Q2 text-to-video generates a 2 to 8 second clip from a text prompt at 360p to 1080p, with optional background music. | [$0.1–$0.9 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=vidu%2Fq2%2Ftext-to-video#inspect) |
| [`vidu/q2/video-extension/pro`](../models/vidu/q2/video-extension/pro.md) | Vidu Q2 Pro video extension continues an existing video for 2 to 7 seconds at 720p or 1080p, optionally guided by a text prompt. | [$0.15–$0.805 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=vidu%2Fq2%2Fvideo-extension%2Fpro#inspect) |
| [`vidu/q3/image-to-video`](../models/vidu/q3/image-to-video.md) | Vidu Q3 by Shengshu - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion, camera… | [$0.07–$2.56 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=vidu%2Fq3%2Fimage-to-video#inspect) |
| [`vidu/q3/image-to-video/turbo`](../models/vidu/q3/image-to-video/turbo.md) | Vidu Q3 Turbo by Shengshu - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion,… | [$0.04–$1.28 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=vidu%2Fq3%2Fimage-to-video%2Fturbo#inspect) |
| [`vidu/q3/reference-to-video/mix`](../models/vidu/q3/reference-to-video/mix.md) | Vidu Q3 Mix by Shengshu - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion,… | [$0.07–$2.464 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=vidu%2Fq3%2Freference-to-video%2Fmix#inspect) |
| [`vidu/q3/text-to-video`](../models/vidu/q3/text-to-video.md) | Vidu Q3 Text to Video, the standard Vidu Q3 tier, generates a 1 to 16 second clip from a text prompt at 360p, 540p, 720p, or 1080p in 5… | [$0.07–$2.56 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=vidu%2Fq3%2Ftext-to-video#inspect) |
| [`vidu/q3/text-to-video/turbo`](../models/vidu/q3/text-to-video/turbo.md) | Vidu Q3 Text to Video Turbo, the faster Vidu Q3 tier, generates a 1 to 16 second clip from a text prompt at 360p, 540p, 720p, or 1080p in… | [$0.04–$1.28 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=vidu%2Fq3%2Ftext-to-video%2Fturbo#inspect) |
| [`vidu/q4/image-to-video`](../models/vidu/q4/image-to-video.md) | Vidu Q4 Preview by Shengshu animates a first-frame image into a 3 to 16 second video at up to 4K. Prompts can direct motion, camera cuts,… | [$0.135–$6.24 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=vidu%2Fq4%2Fimage-to-video#inspect) |
| [`vidu/q4/reference-to-video`](../models/vidu/q4/reference-to-video.md) | Vidu Q4 Preview by Shengshu builds a 3 to 16 second video at up to 4K from up to 12 reference images and 3 voice clips, keeping… | [$0.135–$6.24 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=vidu%2Fq4%2Freference-to-video#inspect) |

## Image models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`vidu/2.0/reference-to-image`](../models/vidu/2.0/reference-to-image.md) | Vidu 2.0 reference-to-image generates an image that keeps the subjects of one or more reference images, guided by a text prompt. | [$0.1 per run](https://sandbaseai.github.io/cli/?model=vidu%2F2.0%2Freference-to-image#inspect) |
| [`vidu/q2/reference-to-image`](../models/vidu/q2/reference-to-image.md) | Vidu Q2 reference-to-image generates an image that keeps the subjects of one or more reference images, guided by a text prompt. | [$0.1 per run](https://sandbaseai.github.io/cli/?model=vidu%2Fq2%2Freference-to-image#inspect) |
| [`vidu/q2/text-to-image`](../models/vidu/q2/text-to-image.md) | Vidu Q2 text-to-image generates an image from a text prompt in 16:9, 9:16 or 1:1. | [$0.1 per run](https://sandbaseai.github.io/cli/?model=vidu%2Fq2%2Ftext-to-image#inspect) |

## Quick start

[Preview `vidu/2.0/image-to-video` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=vidu%2F2.0%2Fimage-to-video) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vidu/2.0/image-to-video", "prompt": "A stylish woman walks down a Tokyo street filled with warm glowing neon and animated city signage. She wears a black leather jacket, a long red dress, and black boots, and carries a black purse.", "image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/image-to-video/input_image_0.webp"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
