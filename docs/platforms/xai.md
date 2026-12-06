# xAI models API: 26 endpoints with pricing and code examples

Call 26 xAI models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`x-ai/grok-4.3`](../models/x-ai/grok-4.3.md) | Grok 4.3 is an xAI reasoning model that xAI describes as fast and reliable, with strong tool calling and instruction following. It accepts… | $1.25 input / $2.5 output per 1M tokens |
| [`x-ai/grok-4.5`](../models/x-ai/grok-4.5.md) | Grok 4.5 is an xAI reasoning model for coding, agentic tasks and knowledge work, released on the xAI API in July 2026 and trained… | $2 input / $6 output per 1M tokens |
| [`x-ai/grok-4.6`](../models/x-ai/grok-4.6.md) | Grok 4.6 is xAI's frontier reasoning model for coding, agentic tasks and knowledge work, released in August 2026 as the successor to Grok… | $2 input / $6 output per 1M tokens |
| [`x-ai/grok-4.7`](../models/x-ai/grok-4.7.md) | Grok 4.7 is xAI's flagship reasoning model for coding, agentic tasks and knowledge work, released on the xAI API in September 2026 as the… | $2 input / $6 output per 1M tokens |
| [`x-ai/grok-imagine-image`](../models/x-ai/grok-imagine-image.md) | Grok Imagine Image by xAI generates images from a prompt or edits up to 5 input images, at $0.02 per image. Call it from this page,… | about $0.02 per call |
| [`x-ai/grok-imagine-image-2.0`](../models/x-ai/grok-imagine-image-2.0.md) | Grok Imagine Image 2.0 by xAI generates images from a prompt or edits up to 5 input images at 1K, 1.5K or 2K. Call it from this page,… | about $0.04 per call |
| [`x-ai/grok-imagine-image/2.0/edit`](../models/x-ai/grok-imagine-image/2.0/edit.md) | Grok Imagine Image 2.0 Edit is xAI's intelligent image editing model. Transform, retouch, and reimagine existing images using text prompts… | about $0.06 per call |
| [`x-ai/grok-imagine-image/2.0/text-to-image`](../models/x-ai/grok-imagine-image/2.0/text-to-image.md) | Grok Imagine Image 2.0 by xAI - generate stunning images from text prompts with state-of-the-art AI. Supports multiple aspect ratios,… | about $0.06 per call |
| [`x-ai/grok-imagine-image/edit`](../models/x-ai/grok-imagine-image/edit.md) | Grok Imagine Image Edit is xAI's intelligent image editing model. Transform, retouch, and reimagine existing images using text prompts -… | about $0.02 per call |
| [`x-ai/grok-imagine-image/quality`](../models/x-ai/grok-imagine-image/quality.md) | Grok Imagine Image Quality by xAI - generate stunning images from text prompts with state-of-the-art AI. Supports multiple aspect ratios,… | from $0.05 to $0.07 per run, depending on parameters |
| [`x-ai/grok-imagine-image/quality/edit`](../models/x-ai/grok-imagine-image/quality/edit.md) | Grok Imagine Image Quality Edit is xAI's intelligent image editing model. Transform, retouch, and reimagine existing images using text… | from $0.05 to $0.07 per run, depending on parameters |
| [`x-ai/grok-imagine-video`](../models/x-ai/grok-imagine-video.md) | Grok Imagine Video by xAI makes a 1 to 15 second video with native audio at 480p or 720p from text, a first frame or up to 7 reference… | about $0.4 per call |
| [`x-ai/grok-imagine-video-1.5`](../models/x-ai/grok-imagine-video-1.5.md) | Grok Imagine Video 1.5 by xAI makes a 1 to 15 second video with native audio, up to 1080p, from text, a first and last frame, or up to 14… | about $0.64 per call |
| [`x-ai/grok-imagine-video-1.5-lite`](../models/x-ai/grok-imagine-video-1.5-lite.md) | Grok Imagine Video 1.5 Lite by xAI makes a 1 to 15 second video with native audio, up to 1080p, from text or a first frame, from $0.02 per… | about $0.16 per call |
| [`x-ai/grok-imagine-video/1.5/image-to-video`](../models/x-ai/grok-imagine-video/1.5/image-to-video.md) | Grok Imagine Video 1.5 is xAI's image-to-video AI model. Bring static images to life with fluid animation, consistent character motion,… | about $0.85 per call |
| [`x-ai/grok-imagine-video/1.5/lite/image-to-video`](../models/x-ai/grok-imagine-video/1.5/lite/image-to-video.md) | Grok Imagine Video 1.5 Lite, the low-cost tier of xAI's video model, animates an image into a 1-15 second video with native audio. | about $0.19 per call |
| [`x-ai/grok-imagine-video/1.5/lite/text-to-video`](../models/x-ai/grok-imagine-video/1.5/lite/text-to-video.md) | Grok Imagine Video 1.5 Lite, the low-cost tier of xAI's video model, turns a text prompt into a 1-15 second video with native audio. | about $0.18 per call |
| [`x-ai/grok-imagine-video/1.5/reference-to-video`](../models/x-ai/grok-imagine-video/1.5/reference-to-video.md) | Grok Imagine Video 1.5 is xAI's image-to-video AI model. Bring static images to life with fluid animation, consistent character motion,… | about $1.13 per call |
| [`x-ai/grok-imagine-video/1.5/text-to-video`](../models/x-ai/grok-imagine-video/1.5/text-to-video.md) | Grok Imagine Video 1.5 by xAI - generate cinematic videos from text descriptions with AI. Create high-quality video content with natural… | about $0.84 per call |
| [`x-ai/grok-imagine-video/image-to-video`](../models/x-ai/grok-imagine-video/image-to-video.md) | Grok Imagine Video is xAI's image-to-video AI model. Bring static images to life with fluid animation, consistent character motion, and… | about $0.422 per call |
| [`x-ai/grok-imagine-video/reference-to-video`](../models/x-ai/grok-imagine-video/reference-to-video.md) | Grok Imagine Video is xAI's image-to-video AI model. Bring static images to life with fluid animation, consistent character motion, and… | about $0.562 per call |
| [`x-ai/grok-imagine-video/text-to-video`](../models/x-ai/grok-imagine-video/text-to-video.md) | Grok Imagine Video by xAI - generate cinematic videos from text descriptions with AI. Create high-quality video content with natural… | about $0.42 per call |
| [`x-ai/grok-imagine-video/video-edit`](../models/x-ai/grok-imagine-video/video-edit.md) | Grok Imagine Video Edit is xAI's video-to-video AI model. Transform, enhance, and edit video content using text prompts - from style… | about $0.4 per call |
| [`x-ai/grok-imagine-video/video-extend`](../models/x-ai/grok-imagine-video/video-extend.md) | Grok Imagine Video Extend is xAI's video-to-video AI model. Transform, enhance, and edit video content using text prompts - from style… | about $0.5 per call |
| [`x-ai/grok-tts`](../models/x-ai/grok-tts.md) | Grok Tts by xAI - convert text to natural-sounding speech with AI. Supports multiple voices, languages, emotions, and speaking styles for… | from $0.015 per run, depending on parameters |
| [`x-ai/grok-voice`](../models/x-ai/grok-voice.md) | Grok Voice listens to a recording of a user's speech and replies as a Grok voice agent with spoken audio and its transcript. Optional… | about $0.0249 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-4.3"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
