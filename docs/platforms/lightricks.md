# Lightricks models API: 11 endpoints with pricing and code examples

Call 11 Lightricks models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`lightricks/ltx-2.3-fast/image-to-video`](../models/lightricks/ltx-2.3-fast/image-to-video.md) | LTX 2.3 Fast Image to Video by Lightricks animates a first-frame image, with an optional last frame, into a 6 to 20 second clip from a… | from $0.36 to $3.84 per run, depending on parameters |
| [`lightricks/ltx-2.3-fast/text-to-video`](../models/lightricks/ltx-2.3-fast/text-to-video.md) | Ltx 2.3 Fast by Lightricks - generate cinematic videos from text descriptions with AI. Create high-quality video content with natural… | from $0.36 to $3.84 per run, depending on parameters |
| [`lightricks/ltx-2.3-pro/audio-to-video`](../models/lightricks/ltx-2.3-pro/audio-to-video.md) | Ltx 2.3 Pro Audio To Video by Lightricks - advanced AI model for audio-to-video. Delivers high-quality results with fast inference,… | about $0.5 per call |
| [`lightricks/ltx-2.3-pro/image-to-video`](../models/lightricks/ltx-2.3-pro/image-to-video.md) | Ltx 2.3 Pro by Lightricks - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion,… | from $0.48 to $3.2 per run, depending on parameters |
| [`lightricks/ltx-2.3-pro/retake`](../models/lightricks/ltx-2.3-pro/retake.md) | LTX 2.3 Pro Retake by Lightricks regenerates a 2 to 20 second section of an existing clip from a text prompt while keeping the rest of the… | from $0.2 to $2 per run, depending on parameters |
| [`lightricks/ltx-2.3-pro/text-to-video`](../models/lightricks/ltx-2.3-pro/text-to-video.md) | LTX 2.3 Pro Text to Video by Lightricks generates a 6, 8, or 10 second clip from a text prompt at 1080p, 1440p, or 2160p in 16:9 or 9:16,… | from $0.48 to $3.2 per run, depending on parameters |
| [`lightricks/ltx-2.3-pro/video-extend`](../models/lightricks/ltx-2.3-pro/video-extend.md) | LTX 2.3 Pro Video Extend by Lightricks continues an existing clip with 2 to 20 seconds of new footage (default 5), following a text prompt… | from $0.2 to $2 per run, depending on parameters |
| [`lightricks/ltx-2.5/audio-to-video/fast`](../models/lightricks/ltx-2.5/audio-to-video/fast.md) | LTX 2.5 Audio to Video Fast by Lightricks generates a 1080p video driven by a 2 to 20 second audio clip, starting from an optional… | about $2.6 per call |
| [`lightricks/ltx-2.5/audio-to-video/pro`](../models/lightricks/ltx-2.5/audio-to-video/pro.md) | LTX 2.5 Audio to Video Pro by Lightricks generates a 1080p video driven by a 2 to 20 second audio clip, starting from an optional… | about $3.4 per call |
| [`lightricks/ltx-2.5/layout-to-render`](../models/lightricks/ltx-2.5/layout-to-render.md) | LTX 2.5 Layout to Render by Lightricks renders a rough 3D layout video, such as a clay render or viewport playblast, in the look of a… | about $1 per call |
| [`lightricks/ltx-2.5/upscale`](../models/lightricks/ltx-2.5/upscale.md) | Ltx 2.5 Upscale by Lightricks upscales an H.264 or HEVC video of up to 200 MB, with a short side of at least 480 pixels, to a target… | about $0.4 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lightricks/ltx-2.3-fast/image-to-video", "image": "https://static.sandbase.ai/examples/78072a01-7219-4993-a8f3-089836e6ad15/input/cc432447-c109-463d-a28b-0e4b21c66923.png", "prompt": "Snorkel lens ground-scraping tracking shot following a barefoot Ethiopian long-distance runner training on a dirt road at dawn, camera inches from the ground racing alongside, her feet kicking up red dust in slow motion at 240fps, Rift Valley landscape blurred in the background, the texture of earth and callused skin in hyper-detail, 40mm snorkel lens at ground height, Nike Running documentary meets Lu'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
