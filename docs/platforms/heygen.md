# HeyGen models on SandBase · Pricing and examples

Choose a category, then open an ID for pricing, inputs and code examples.

- [Video models (14)](#video-models)
- [Audio models (4)](#audio-models)
- [Quick start](#quick-start)

[Search HeyGen in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22HeyGen%22) · Add keywords or filter by type and price. No API key required.

## Video models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`heygen/avatar5/digital-twin`](../models/heygen/avatar5/digital-twin.md) | Avatar5 Digital Twin by HeyGen - generate cinematic videos from text descriptions with AI. Create high-quality video content with natural… | [variable (reference: $0.6)](https://sandbaseai.github.io/cli/?model=heygen%2Favatar5%2Fdigital-twin#inspect) |
| [`heygen/avatar6-turbo/identity-to-video`](../models/heygen/avatar6-turbo/identity-to-video.md) | HeyGen Avatar 6 Turbo by HeyGen creates a talking video with a public HeyGen avatar from a script or speech audio. Turbo is the faster,… | [variable (reference: $0.3)](https://sandbaseai.github.io/cli/?model=heygen%2Favatar6-turbo%2Fidentity-to-video#inspect) |
| [`heygen/avatar6-turbo/image-to-video`](../models/heygen/avatar6-turbo/image-to-video.md) | HeyGen Avatar 6 Turbo by HeyGen turns a photo of a person and a speech track into a lifelike talking video. Turbo is the faster,… | [variable (reference: $0.3)](https://sandbaseai.github.io/cli/?model=heygen%2Favatar6-turbo%2Fimage-to-video#inspect) |
| [`heygen/avatar6-turbo/ref-video-to-video`](../models/heygen/avatar6-turbo/ref-video-to-video.md) | HeyGen Avatar 6 Turbo by HeyGen animates an illustrated or animated character from a reference video, lip-synced to speech audio. Turbo is… | [variable (reference: $0.3)](https://sandbaseai.github.io/cli/?model=heygen%2Favatar6-turbo%2Fref-video-to-video#inspect) |
| [`heygen/avatar6/identity-to-video`](../models/heygen/avatar6/identity-to-video.md) | HeyGen Avatar 6 by HeyGen creates a talking video with a public HeyGen avatar from a script or speech audio. | [variable (reference: $0.6)](https://sandbaseai.github.io/cli/?model=heygen%2Favatar6%2Fidentity-to-video#inspect) |
| [`heygen/avatar6/image-to-video`](../models/heygen/avatar6/image-to-video.md) | HeyGen Avatar 6 by HeyGen turns a photo of a person and a speech track into a lifelike talking video. | [variable (reference: $0.6)](https://sandbaseai.github.io/cli/?model=heygen%2Favatar6%2Fimage-to-video#inspect) |
| [`heygen/avatar6/ref-video-to-video`](../models/heygen/avatar6/ref-video-to-video.md) | HeyGen Avatar 6 by HeyGen animates an illustrated or animated character from a reference video, lip-synced to speech audio. | [variable (reference: $0.6)](https://sandbaseai.github.io/cli/?model=heygen%2Favatar6%2Fref-video-to-video#inspect) |
| [`heygen/heygen-avatar4/image-to-video`](../models/heygen/heygen-avatar4/image-to-video.md) | HeyGen Avatar 4 Image to Video turns a photo with a clear face into a talking presenter that speaks a text script in a chosen voice or… | [variable (reference: $0.5)](https://sandbaseai.github.io/cli/?model=heygen%2Fheygen-avatar4%2Fimage-to-video#inspect) |
| [`heygen/heygen-video/image-to-video`](../models/heygen/heygen-video/image-to-video.md) | HeyGen Video Image to Video animates a first-frame image into a 5-15 second video at up to 2K resolution. | [$0.1–$1.5 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=heygen%2Fheygen-video%2Fimage-to-video#inspect) |
| [`heygen/heygen-video/reference-to-video`](../models/heygen/heygen-video/reference-to-video.md) | HeyGen Video Reference to Video generates a 5-15 second video guided by reference images, videos and audio. | [$0.35–$2.7 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=heygen%2Fheygen-video%2Freference-to-video#inspect) |
| [`heygen/heygen-video/text-to-video`](../models/heygen/heygen-video/text-to-video.md) | HeyGen Video Text to Video turns a text prompt into a 5-15 second video at up to 2K resolution. | [$0.1–$0.9 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=heygen%2Fheygen-video%2Ftext-to-video#inspect) |
| [`heygen/lipsync/precision`](../models/heygen/lipsync/precision.md) | HeyGen v3 Lipsync (precision) replaces the speech in a video and re-syncs the speaker's lips to the new audio. | [variable (reference: $0.5)](https://sandbaseai.github.io/cli/?model=heygen%2Flipsync%2Fprecision#inspect) |
| [`heygen/lipsync/speed`](../models/heygen/lipsync/speed.md) | HeyGen v3 Lipsync (speed) replaces the speech in a video and re-syncs the speaker's lips to the new audio. | [variable (reference: $0.25)](https://sandbaseai.github.io/cli/?model=heygen%2Flipsync%2Fspeed#inspect) |
| [`heygen/video-agent/v3`](../models/heygen/video-agent/v3.md) | HeyGen Video Agent V3 turns one text prompt describing topic, audience, length, and tone into a complete presenter video, choosing the… | [variable (reference: $1.02)](https://sandbaseai.github.io/cli/?model=heygen%2Fvideo-agent%2Fv3#inspect) |

## Audio models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`heygen/heygen-voice`](../models/heygen/heygen-voice.md) | HeyGen Voice turns text into natural speech in 39 languages, with 24 public voices or a cloned voice from a reference recording. | [$0.03 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=heygen%2Fheygen-voice#inspect) |
| [`heygen/heygen-voice/turbo`](../models/heygen/heygen-voice/turbo.md) | HeyGen Voice Turbo is the faster, lower-cost HeyGen text-to-speech model, with the same voices, languages and voice cloning. | [$0.004 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=heygen%2Fheygen-voice%2Fturbo#inspect) |
| [`heygen/voice`](../models/heygen/voice.md) | HeyGen Voice turns text into natural, expressive speech in 39 languages with 24 public voices or an instant voice clone from a reference… | [$0.00423 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=heygen%2Fvoice#inspect) |
| [`heygen/voice/turbo`](../models/heygen/voice/turbo.md) | HeyGen Voice Turbo turns text into natural, expressive speech in 39 languages with 24 public voices or an instant voice clone from a… | [$0.000544 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=heygen%2Fvoice%2Fturbo#inspect) |

## Quick start

[Preview `heygen/avatar5/digital-twin` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=heygen%2Favatar5%2Fdigital-twin) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "heygen/avatar5/digital-twin", "prompt": "Hello and welcome to this demonstration of HeyGen Avatar V."}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
