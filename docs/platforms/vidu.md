# Vidu models API: 23 endpoints with pricing and code examples

Call 23 Vidu models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`vidu/2.0/image-to-video`](../models/vidu/2.0/image-to-video.md) | Vidu 2.0 image-to-video animates a first-frame image into a 4 second clip from a text prompt, with adjustable motion strength. | from $0.3 per run, depending on parameters |
| [`vidu/2.0/reference-to-image`](../models/vidu/2.0/reference-to-image.md) | Vidu 2.0 reference-to-image generates an image that keeps the subjects of one or more reference images, guided by a text prompt. | from $0.1 per run, depending on parameters |
| [`vidu/2.0/reference-to-video`](../models/vidu/2.0/reference-to-video.md) | Vidu 2.0 reference-to-video generates a 4 second clip that keeps the subjects of one or more reference images, guided by a text prompt. | from $0.4 per run, depending on parameters |
| [`vidu/2.0/start-end-to-video`](../models/vidu/2.0/start-end-to-video.md) | Vidu 2.0 start-end-to-video generates a 4 second clip that moves from a start frame to an end frame, guided by a text prompt. | from $0.2 per run, depending on parameters |
| [`vidu/2.0/template-to-video`](../models/vidu/2.0/template-to-video.md) | Vidu 2.0 template-to-video turns one or more photos into a short clip using one of 181 effect templates such as hug, kiss or dreamy wedding. | from $0.3 per run, depending on parameters |
| [`vidu/q1/image-to-video`](../models/vidu/q1/image-to-video.md) | Vidu Q1 image-to-video animates a first-frame image into a 5 second 1080p clip from a text prompt, with adjustable motion strength. | from $0.4 per run, depending on parameters |
| [`vidu/q1/reference-to-video`](../models/vidu/q1/reference-to-video.md) | Vidu Q1 reference-to-video generates a 5 second clip that keeps the subjects of up to 7 reference images, with optional background music. | from $0.4 per run, depending on parameters |
| [`vidu/q1/start-end-to-video`](../models/vidu/q1/start-end-to-video.md) | Vidu Q1 start-end-to-video generates a clip that moves from a start frame to an end frame, guided by a text prompt. | from $0.4 per run, depending on parameters |
| [`vidu/q1/text-to-video`](../models/vidu/q1/text-to-video.md) | Vidu Q1 text-to-video generates a 5 second 1080p clip from a text prompt, in general or anime style. | from $0.4 per run, depending on parameters |
| [`vidu/q2/image-to-video/pro`](../models/vidu/q2/image-to-video/pro.md) | Vidu Q2 Pro image-to-video animates a first-frame image, optionally toward an end frame, into a 2 to 8 second clip at 720p or 1080p, with… | from $0.2 to $1 per run, depending on parameters |
| [`vidu/q2/image-to-video/turbo`](../models/vidu/q2/image-to-video/turbo.md) | Vidu Q2 Turbo image-to-video is the faster, lower-cost Q2 tier: animate a first-frame image, optionally toward an end frame, into a 2 to 8… | from $0.1 to $0.55 per run, depending on parameters |
| [`vidu/q2/reference-to-image`](../models/vidu/q2/reference-to-image.md) | Vidu Q2 reference-to-image generates an image that keeps the subjects of one or more reference images, guided by a text prompt. | from $0.1 per run, depending on parameters |
| [`vidu/q2/reference-to-video/pro`](../models/vidu/q2/reference-to-video/pro.md) | Vidu Q2 Pro reference-to-video generates a 1 to 8 second clip from reference images and reference videos at 540p to 1080p, with optional… | from $0.2 to $1 per run, depending on parameters |
| [`vidu/q2/text-to-image`](../models/vidu/q2/text-to-image.md) | Vidu Q2 text-to-image generates an image from a text prompt in 16:9, 9:16 or 1:1. | from $0.1 per run, depending on parameters |
| [`vidu/q2/text-to-video`](../models/vidu/q2/text-to-video.md) | Vidu Q2 text-to-video generates a 2 to 8 second clip from a text prompt at 360p to 1080p, with optional background music. | from $0.1 to $0.9 per run, depending on parameters |
| [`vidu/q2/video-extension/pro`](../models/vidu/q2/video-extension/pro.md) | Vidu Q2 Pro video extension continues an existing video for 2 to 7 seconds at 720p or 1080p, optionally guided by a text prompt. | from $0.15 to $0.805 per run, depending on parameters |
| [`vidu/q3/image-to-video`](../models/vidu/q3/image-to-video.md) | Vidu Q3 by Shengshu - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion, camera… | from $0.07 to $2.56 per run, depending on parameters |
| [`vidu/q3/image-to-video/turbo`](../models/vidu/q3/image-to-video/turbo.md) | Vidu Q3 Turbo by Shengshu - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion,… | from $0.04 to $1.28 per run, depending on parameters |
| [`vidu/q3/reference-to-video/mix`](../models/vidu/q3/reference-to-video/mix.md) | Vidu Q3 Mix by Shengshu - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion,… | from $0.07 to $2.464 per run, depending on parameters |
| [`vidu/q3/text-to-video`](../models/vidu/q3/text-to-video.md) | Vidu Q3 Text to Video, the standard Vidu Q3 tier, generates a 1 to 16 second clip from a text prompt at 360p, 540p, 720p, or 1080p in 5… | from $0.07 to $2.56 per run, depending on parameters |
| [`vidu/q3/text-to-video/turbo`](../models/vidu/q3/text-to-video/turbo.md) | Vidu Q3 Text to Video Turbo, the faster Vidu Q3 tier, generates a 1 to 16 second clip from a text prompt at 360p, 540p, 720p, or 1080p in… | from $0.04 to $1.28 per run, depending on parameters |
| [`vidu/q4/image-to-video`](../models/vidu/q4/image-to-video.md) | Vidu Q4 Preview by Shengshu animates a first-frame image into a 3 to 16 second video at up to 4K. Prompts can direct motion, camera cuts,… | from $0.135 to $6.24 per run, depending on parameters |
| [`vidu/q4/reference-to-video`](../models/vidu/q4/reference-to-video.md) | Vidu Q4 Preview by Shengshu builds a 3 to 16 second video at up to 4K from up to 12 reference images and 3 voice clips, keeping… | from $0.135 to $6.24 per run, depending on parameters |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vidu/2.0/image-to-video", "prompt": "A stylish woman walks down a Tokyo street filled with warm glowing neon and animated city signage. She wears a black leather jacket, a long red dress, and black boots, and carries a black purse.", "image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/image-to-video/input_image_0.webp"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
