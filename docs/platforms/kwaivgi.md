# KwaiVGI models on SandBase · Pricing and examples

Choose a category, then open an ID for pricing, inputs and code examples.

- [Image models (5)](#image-models)
- [Audio models (3)](#audio-models)
- [Video models (50)](#video-models)
- [Quick start](#quick-start)

[Search KwaiVGI in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22KwaiVGI%22) · Add keywords or filter by type and price. No API key required.

## Image models

| Endpoint | What it does | Price |
|---|---|---|
| [`kwaivgi/kling-image/o3`](../models/kwaivgi/kling-image/o3.md) | Kling Image O3 by Kuaishou generates images from a text prompt at 1K, 2K, or 4K resolution in common aspect ratios. | $0.028–$0.056 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-image/o3/edit`](../models/kwaivgi/kling-image/o3/edit.md) | Kling Image O3 Edit by Kuaishou edits or recomposes images from a text instruction using up to 10 reference images, with 1K, 2K, or 4K… | $0.028–$0.056 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-image/v4`](../models/kwaivgi/kling-image/v4.md) | Kling Image V4 by Kuaishou generates photorealistic images with accurate text rendering from a text prompt at native 2K, 4K or 8K… | $0.063–$1.413 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-image/v4/edit`](../models/kwaivgi/kling-image/v4/edit.md) | Kling Image V4 Edit by Kuaishou edits or recomposes 1 to 10 reference images from a text instruction at native 2K, 4K or 8K resolution. | $0.066–$1.416 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-image/v4/long-image`](../models/kwaivgi/kling-image/v4/long-image.md) | Kling Image V4 Long Image by Kuaishou designs one complete ultra-tall image, such as an ecommerce product detail page from 1 to 3 product… | $0.235–$0.862 per run in these examples (actual price may fall outside this range) |

## Audio models

| Endpoint | What it does | Price |
|---|---|---|
| [`kwaivgi/kling-tts`](../models/kwaivgi/kling-tts.md) | Kling TTS by Kuaishou converts up to 500 characters of text into speech with 46 preset Chinese and English voices and adjustable speaking… | $0.007 per call |
| [`kwaivgi/kling-video/create-voice`](../models/kwaivgi/kling-video/create-voice.md) | Kling Create Voice turns a 5-30 second voice sample into a reusable custom voice ID. Pass the returned voice_id in voice_ids of… | $0.007 per call |
| [`kwaivgi/kling-video/video-to-audio`](../models/kwaivgi/kling-video/video-to-audio.md) | Kling Video to Audio generates sound effects and background music for a 3–20 second video and returns both the MP3 soundtrack and the… | $0.035 per run |

## Video models

| Endpoint | What it does | Price |
|---|---|---|
| [`kwaivgi/kling-video/3.0/omni/pro/image-to-video`](../models/kwaivgi/kling-video/3.0/omni/pro/image-to-video.md) | Kling 3.0 Omni Pro Image to Video by Kuaishou animates a start image, optionally toward an end image, into a 3-10 second 1080p video. | $0.336–$0.896 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/3.0/omni/pro/reference-to-video`](../models/kwaivgi/kling-video/3.0/omni/pro/reference-to-video.md) | Kling 3.0 Omni Pro Reference to Video by Kuaishou generates a 3-10 second 1080p video that keeps characters and objects from reference… | $0.336–$0.896 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/3.0/omni/pro/video-to-video/edit`](../models/kwaivgi/kling-video/3.0/omni/pro/video-to-video/edit.md) | Kling 3.0 Omni Pro Video Edit by Kuaishou edits an input video from a text instruction, optionally guided by reference images, at 1080p. | variable (reference: $0.84) |
| [`kwaivgi/kling-video/ai-avatar/2.0/pro`](../models/kwaivgi/kling-video/ai-avatar/2.0/pro.md) | Kling AI Avatar 2.0 Pro by Kuaishou animates a portrait image into a talking-head video lip-synced to an input audio track, at Pro quality. | variable (reference: $0.575) |
| [`kwaivgi/kling-video/ai-avatar/2.0/standard`](../models/kwaivgi/kling-video/ai-avatar/2.0/standard.md) | Kling AI Avatar 2.0 Standard by Kuaishou animates a portrait image into a talking-head video lip-synced to an input audio track, at… | variable (reference: $0.281) |
| [`kwaivgi/kling-video/o3`](../models/kwaivgi/kling-video/o3.md) | Kling O3 by Kuaishou is a single entry point for Kling 3.0 Omni video: text, image, reference, and video-guided generation in Standard,… | $0.252–$3.36 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/o3/4k/edit`](../models/kwaivgi/kling-video/o3/4k/edit.md) | Kling O3 4K Video Edit by Kuaishou edits an input video from a text instruction, optionally guided by reference images, at native 4K. | variable (reference: $2.1) |
| [`kwaivgi/kling-video/o3/4k/image-to-video`](../models/kwaivgi/kling-video/o3/4k/image-to-video.md) | Kling O3 4K Image to Video by Kuaishou animates a start image, optionally toward an end image, into a 3-15 second native 4K video with… | $1.26–$3.36 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/o3/4k/reference-to-video`](../models/kwaivgi/kling-video/o3/4k/reference-to-video.md) | Kling O3 4K Reference to Video by Kuaishou generates a 3-15 second native 4K video that keeps characters and objects from reference images… | $1.26–$3.36 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/o3/4k/text-to-video`](../models/kwaivgi/kling-video/o3/4k/text-to-video.md) | Kling O3 4K Text to Video by Kuaishou turns a text prompt into a 3-15 second native 4K video with optional native audio. | $1.26–$3.36 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/o3/4k/video-to-video`](../models/kwaivgi/kling-video/o3/4k/video-to-video.md) | Kling O3 4K Video Reference by Kuaishou generates a new native 4K shot that follows the style and camera motion of a reference video,… | $1.26–$3.36 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/o3/pro/edit`](../models/kwaivgi/kling-video/o3/pro/edit.md) | Kling O3 Pro Video Edit by Kuaishou edits an input video from a text instruction, optionally guided by reference images, at 1080p. | variable (reference: $0.84) |
| [`kwaivgi/kling-video/o3/pro/image-to-video`](../models/kwaivgi/kling-video/o3/pro/image-to-video.md) | Kling O3 Pro Image to Video by Kuaishou animates a start image, optionally toward an end image, into a 3-15 second 1080p video with… | $0.336–$1.12 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/o3/pro/reference-to-video`](../models/kwaivgi/kling-video/o3/pro/reference-to-video.md) | Kling O3 Pro Reference to Video by Kuaishou generates a 3-15 second 1080p video that keeps characters and objects from reference images… | $0.336–$1.12 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/o3/pro/text-to-video`](../models/kwaivgi/kling-video/o3/pro/text-to-video.md) | Kling O3 Pro Text to Video by Kuaishou turns a text prompt into a 3-15 second 1080p video with optional native audio. | $0.336–$1.12 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/o3/pro/video-to-video`](../models/kwaivgi/kling-video/o3/pro/video-to-video.md) | Kling O3 Pro Video Reference by Kuaishou generates a new 1080p shot that follows the style and camera motion of a reference video,… | $0.504–$1.344 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/o3/standard/edit`](../models/kwaivgi/kling-video/o3/standard/edit.md) | Kling O3 Standard Video Edit by Kuaishou edits an input video from a text instruction, optionally guided by reference images, at 720p. | variable (reference: $0.63) |
| [`kwaivgi/kling-video/o3/standard/image-to-video`](../models/kwaivgi/kling-video/o3/standard/image-to-video.md) | Kling O3 Standard Image to Video by Kuaishou animates a start image, optionally toward an end image, into a 3-15 second 720p video with… | $0.252–$0.896 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/o3/standard/reference-to-video`](../models/kwaivgi/kling-video/o3/standard/reference-to-video.md) | Kling O3 Standard Reference to Video by Kuaishou generates a 3-15 second 720p video that keeps characters and objects from reference… | $0.252–$0.896 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/o3/standard/text-to-video`](../models/kwaivgi/kling-video/o3/standard/text-to-video.md) | Kling O3 Standard Text to Video by Kuaishou turns a text prompt into a 3-15 second 720p video with optional native audio. | $0.252–$0.896 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/o3/standard/video-to-video`](../models/kwaivgi/kling-video/o3/standard/video-to-video.md) | Kling O3 Standard Video Reference by Kuaishou generates a new 720p shot that follows the style and camera motion of a reference video,… | $0.378–$1.008 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v2.5-turbo/pro/image-to-video`](../models/kwaivgi/kling-video/v2.5-turbo/pro/image-to-video.md) | Kling V2.5 Turbo Pro Image to Video by Kuaishou animates a start image, optionally toward an end image, into a 5 or 10 second 1080p video. | $0.35–$0.7 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v2.5-turbo/pro/text-to-video`](../models/kwaivgi/kling-video/v2.5-turbo/pro/text-to-video.md) | Kling V2.5 Turbo Pro Text to Video by Kuaishou turns a text prompt into a 5 or 10 second 1080p video. | $0.35–$0.7 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v2.5-turbo/standard/image-to-video`](../models/kwaivgi/kling-video/v2.5-turbo/standard/image-to-video.md) | Kling V2.5 Turbo Standard Image to Video by Kuaishou animates a start image into a 5 or 10 second 720p video. | $0.21–$0.42 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v2.6/pro/image-to-video`](../models/kwaivgi/kling-video/v2.6/pro/image-to-video.md) | Kling V2.6 Pro Image to Video by Kuaishou animates a start image, optionally toward an end image, into a 5 or 10 second 1080p video with… | $0.35–$1.4 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v2.6/pro/motion-control`](../models/kwaivgi/kling-video/v2.6/pro/motion-control.md) | Kling V2.6 Pro Motion Control by Kuaishou transfers the motion, expressions, and camera movement of a reference video onto the character… | variable (reference: $0.56) |
| [`kwaivgi/kling-video/v2.6/pro/text-to-video`](../models/kwaivgi/kling-video/v2.6/pro/text-to-video.md) | Kling V2.6 Pro Text to Video by Kuaishou turns a text prompt into a 5 or 10 second 1080p video with optional native audio. | $0.35–$1.4 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v2.6/standard/motion-control`](../models/kwaivgi/kling-video/v2.6/standard/motion-control.md) | Kling V2.6 Standard Motion Control by Kuaishou transfers the motion, expressions, and camera movement of a reference video onto the… | variable (reference: $0.35) |
| [`kwaivgi/kling-video/v3`](../models/kwaivgi/kling-video/v3.md) | Kling V3 by Kuaishou is a single entry point for Kling 3.0 video: text, image, reference, and video-guided generation in Standard, Pro, or… | $0.252–$3.36 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v3/4k/image-to-video`](../models/kwaivgi/kling-video/v3/4k/image-to-video.md) | Kling V3 4K Image to Video by Kuaishou animates a start image, optionally toward an end image, into a 3-15 second native 4K video with… | $1.26–$3.36 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v3/4k/text-to-video`](../models/kwaivgi/kling-video/v3/4k/text-to-video.md) | Kling V3 4K Text to Video by Kuaishou turns a text prompt into a 3-15 second native 4K video with optional native audio. | $1.26–$3.36 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v3/pro/image-to-video`](../models/kwaivgi/kling-video/v3/pro/image-to-video.md) | Kling V3 Pro Image to Video by Kuaishou animates a start image, optionally toward an end image, into a 3-15 second 1080p video with… | $0.336–$1.344 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v3/pro/motion-control`](../models/kwaivgi/kling-video/v3/pro/motion-control.md) | Kling V3 Pro Motion Control by Kuaishou transfers the motion, expressions, and camera movement of a reference video onto the character in… | variable (reference: $0.84) |
| [`kwaivgi/kling-video/v3/pro/text-to-video`](../models/kwaivgi/kling-video/v3/pro/text-to-video.md) | Kling V3 Pro Text to Video by Kuaishou turns a text prompt into a 3-15 second 1080p video with optional native audio. | $0.336–$1.344 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v3/standard/image-to-video`](../models/kwaivgi/kling-video/v3/standard/image-to-video.md) | Kling V3 Standard Image to Video by Kuaishou animates a start image, optionally toward an end image, into a 3-15 second 720p video with… | $0.252–$1.008 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v3/standard/motion-control`](../models/kwaivgi/kling-video/v3/standard/motion-control.md) | Kling V3 Standard Motion Control by Kuaishou transfers the motion, expressions, and camera movement of a reference video onto the… | variable (reference: $0.63) |
| [`kwaivgi/kling-video/v3/standard/text-to-video`](../models/kwaivgi/kling-video/v3/standard/text-to-video.md) | Kling V3 Standard Text to Video by Kuaishou turns a text prompt into a 3-15 second 720p video with optional native audio. | $0.252–$1.008 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v4`](../models/kwaivgi/kling-video/v4.md) | Kling V4 by KwaiVGI in one endpoint: generate 3-30 second videos with native audio from text, start and end frames, reference images and… | variable (reference: $1.175) |
| [`kwaivgi/kling-video/v4.5-preview/draft-to-video`](../models/kwaivgi/kling-video/v4.5-preview/draft-to-video.md) | Kling 4.5 Preview Draft to Video re-renders a 480p Kling 4.5 Preview draft at 1080p, keeping its shot, duration and aspect ratio, so you… | variable (reference: $8.865) |
| [`kwaivgi/kling-video/v4.5-preview/image-to-video`](../models/kwaivgi/kling-video/v4.5-preview/image-to-video.md) | Kling 4.5 Preview Image to Video by Kuaishou animates a start image, optionally toward an end image, into a 3-45 second video at 480p or… | $0.147–$8.865 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v4.5-preview/reference-to-video`](../models/kwaivgi/kling-video/v4.5-preview/reference-to-video.md) | Kling 4.5 Preview Reference to Video by Kuaishou generates a 3-45 second video at 480p or 1080p that keeps characters, props, products and… | $0.147–$8.865 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v4.5-preview/text-to-video`](../models/kwaivgi/kling-video/v4.5-preview/text-to-video.md) | Kling 4.5 Preview Text to Video by Kuaishou turns a text prompt into a 3-45 second video at 480p or 1080p. It is an early-access preview… | $0.147–$8.865 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v4/flash/image-to-video`](../models/kwaivgi/kling-video/v4/flash/image-to-video.md) | Kling V4 Flash Image to Video by Kuaishou animates a start image into a 3-20 second 720p video at a lower price than Kling V4. | $0.282–$1.88 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v4/flash/reference-to-video`](../models/kwaivgi/kling-video/v4/flash/reference-to-video.md) | Kling V4 Flash Reference to Video by Kuaishou generates a 3-20 second 720p video that keeps characters, objects and motion from reference… | variable (reference: $0.47) |
| [`kwaivgi/kling-video/v4/flash/text-to-video`](../models/kwaivgi/kling-video/v4/flash/text-to-video.md) | Kling V4 Flash Text to Video by Kuaishou turns a text prompt into a 3-20 second 720p video at a lower price than Kling V4. | $0.282–$1.88 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v4/flash/video-edit`](../models/kwaivgi/kling-video/v4/flash/video-edit.md) | Kling V4 Flash Video Edit by Kuaishou edits a 3-20 second source video into a 720p result from a text instruction and optional reference… | variable (reference: $2.52) |
| [`kwaivgi/kling-video/v4/image-to-video`](../models/kwaivgi/kling-video/v4/image-to-video.md) | Kling V4 Image to Video by Kuaishou animates a start image, optionally toward an end image, into a 3-30 second video. | $0.471–$18.81 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v4/reference-to-video`](../models/kwaivgi/kling-video/v4/reference-to-video.md) | Kling V4 Reference to Video by Kuaishou generates a 3-30 second video that keeps characters, objects and motion from reference images and… | variable (reference: $1.175) |
| [`kwaivgi/kling-video/v4/text-to-video`](../models/kwaivgi/kling-video/v4/text-to-video.md) | Kling V4 Text to Video by Kuaishou turns a text prompt into a 3-30 second video at 720p, 1080p or 4K. | $0.471–$18.81 per run in these examples (actual price may fall outside this range) |
| [`kwaivgi/kling-video/v4/video-edit`](../models/kwaivgi/kling-video/v4/video-edit.md) | Kling V4 Video Edit by Kuaishou edits a 3-30 second source video from a text instruction and optional reference images. | variable (reference: $8.46) |

## Quick start

[Preview `kwaivgi/kling-image/o3` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=kwaivgi%2Fkling-image%2Fo3) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kwaivgi/kling-image/o3", "aspect_ratio": "3:4", "prompt": "A street during the Holi spring festival: people throwing clouds of pink, yellow and green colour powder, a rickshaw passing, sunlit pastel facades, laughter and motion blur, documentary photo", "resolution": "2K"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
