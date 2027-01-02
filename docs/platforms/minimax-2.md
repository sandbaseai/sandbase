# MiniMax models on SandBase · Pricing and examples

Choose a category, then open an ID for pricing, inputs and code examples.

- [Image models (4)](#image-models)
- [Video models (15)](#video-models)
- [Audio models (16)](#audio-models)
- [Quick start](#quick-start)

Also listed under · 更多同名条目 · [Minimax (5)](minimax.md)

[Search MiniMax in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22MiniMax%22) · Add keywords or filter by type and price. No API key required.

## Image models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`minimax/h3-image`](../models/minimax/h3-image.md) | MiniMax H3 Image is MiniMax's flagship image generation model from the H3 family, turning text prompts into detailed, photorealistic… | [$0.023–$0.07 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=minimax%2Fh3-image#inspect) |
| [`minimax/h3-image-highspeed`](../models/minimax/h3-image-highspeed.md) | MiniMax H3 Image Highspeed is the faster version of MiniMax's H3 image generation model, with the same prompt enhancement, aspect ratios… | [$0.039–$0.13 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=minimax%2Fh3-image-highspeed#inspect) |
| [`minimax/h3-image-highspeed/edit`](../models/minimax/h3-image-highspeed/edit.md) | MiniMax H3 Image Highspeed Edit is the faster version of MiniMax H3 Image Edit, editing and composing images from 1 to 16 reference images… | [$0.051–$0.142 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=minimax%2Fh3-image-highspeed%2Fedit#inspect) |
| [`minimax/h3-image/edit`](../models/minimax/h3-image/edit.md) | MiniMax H3 Image Edit edits and composes images from 1 to 16 reference images with MiniMax's H3 image model, following the instruction… | [$0.029–$0.076 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=minimax%2Fh3-image%2Fedit#inspect) |

## Video models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`minimax/h3-max-turbo/image-to-video`](../models/minimax/h3-max-turbo/image-to-video.md) | MiniMax H3 Max Turbo, the fastest tier of the H3 family, animates a first frame (and optional last frame) into a 5-15 second video with… | [$0.125–$1.2 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=minimax%2Fh3-max-turbo%2Fimage-to-video#inspect) |
| [`minimax/h3-max-turbo/text-to-video`](../models/minimax/h3-max-turbo/text-to-video.md) | MiniMax H3 Max Turbo, the fastest tier of the H3 family, turns a text prompt into a 5-15 second video with native audio. | [$0.125–$1.2 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=minimax%2Fh3-max-turbo%2Ftext-to-video#inspect) |
| [`minimax/h3-max-turbo/video-extend`](../models/minimax/h3-max-turbo/video-extend.md) | MiniMax H3 Max Turbo, the fastest tier of the H3 family, continues an existing video with 1-15 seconds of new footage with native audio. | [$0.025–$2.4 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=minimax%2Fh3-max-turbo%2Fvideo-extend#inspect) |
| [`minimax/h3-max/image-to-video`](../models/minimax/h3-max/image-to-video.md) | MiniMax H3 Max by MiniMax animates a first frame, optionally toward a last frame, into a 5-15 second video with native audio at 480P or… | [$0.25–$1.2 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=minimax%2Fh3-max%2Fimage-to-video#inspect) |
| [`minimax/h3-max/reference-to-video`](../models/minimax/h3-max/reference-to-video.md) | MiniMax H3 Max by MiniMax generates a 5-15 second video with native audio at 480P or 768P that keeps subjects, motion, and voice… | [variable (reference: $0.4)](https://sandbaseai.github.io/cli/?model=minimax%2Fh3-max%2Freference-to-video#inspect) |
| [`minimax/h3-max/text-to-video`](../models/minimax/h3-max/text-to-video.md) | MiniMax H3 Max by MiniMax turns a text prompt into a 5-15 second video with native audio at 480P or 768P, generating faster than MiniMax H3. | [$0.25–$1.2 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=minimax%2Fh3-max%2Ftext-to-video#inspect) |
| [`minimax/h3/image-to-video`](../models/minimax/h3/image-to-video.md) | Generate native-stereo 2K video from a first frame and optional last frame with MiniMax H3. | [variable (reference: $0.65)](https://sandbaseai.github.io/cli/?model=minimax%2Fh3%2Fimage-to-video#inspect) |
| [`minimax/h3/reference-to-video`](../models/minimax/h3/reference-to-video.md) | Generate native-stereo 2K video guided by image, video, and audio references with MiniMax H3. | [variable (reference: $0.65)](https://sandbaseai.github.io/cli/?model=minimax%2Fh3%2Freference-to-video#inspect) |
| [`minimax/h3/text-to-video`](../models/minimax/h3/text-to-video.md) | Generate native-stereo 2K video from text with MiniMax H3. | [variable (reference: $0.65)](https://sandbaseai.github.io/cli/?model=minimax%2Fh3%2Ftext-to-video#inspect) |
| [`minimax/hailuo/2.3-fast/pro/image-to-video`](../models/minimax/hailuo/2.3-fast/pro/image-to-video.md) | MiniMax Hailuo 2.3 Fast Pro by MiniMax animates a still image into a 6-second 1080P video at lower cost and latency than Hailuo 2.3 Pro. | [$0.33 per call](https://sandbaseai.github.io/cli/?model=minimax%2Fhailuo%2F2.3-fast%2Fpro%2Fimage-to-video#inspect) |
| [`minimax/hailuo/2.3-fast/standard/image-to-video`](../models/minimax/hailuo/2.3-fast/standard/image-to-video.md) | MiniMax Hailuo 2.3 Fast Standard by MiniMax animates a still image into a 6 or 10 second 768P video at lower cost and latency than Hailuo… | [$0.19–$0.32 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=minimax%2Fhailuo%2F2.3-fast%2Fstandard%2Fimage-to-video#inspect) |
| [`minimax/hailuo/2.3/pro/image-to-video`](../models/minimax/hailuo/2.3/pro/image-to-video.md) | MiniMax Hailuo 2.3 Pro by MiniMax animates a still image into a 6-second 1080P video with realistic motion and expressive characters. | [$0.49 per call](https://sandbaseai.github.io/cli/?model=minimax%2Fhailuo%2F2.3%2Fpro%2Fimage-to-video#inspect) |
| [`minimax/hailuo/2.3/pro/text-to-video`](../models/minimax/hailuo/2.3/pro/text-to-video.md) | MiniMax Hailuo 2.3 Pro by MiniMax turns a text prompt into a 6-second 1080P video with realistic motion and strong prompt following. | [$0.49 per call](https://sandbaseai.github.io/cli/?model=minimax%2Fhailuo%2F2.3%2Fpro%2Ftext-to-video#inspect) |
| [`minimax/hailuo/2.3/standard/image-to-video`](../models/minimax/hailuo/2.3/standard/image-to-video.md) | MiniMax Hailuo 2.3 Standard by MiniMax animates a still image into a 6 or 10 second 768P video with realistic motion. | [$0.28–$0.56 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=minimax%2Fhailuo%2F2.3%2Fstandard%2Fimage-to-video#inspect) |
| [`minimax/hailuo/2.3/standard/text-to-video`](../models/minimax/hailuo/2.3/standard/text-to-video.md) | MiniMax Hailuo 2.3 Standard by MiniMax turns a text prompt into a 6 or 10 second 768P video with realistic motion. | [$0.28–$0.56 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=minimax%2Fhailuo%2F2.3%2Fstandard%2Ftext-to-video#inspect) |

## Audio models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`minimax/minimax-music`](../models/minimax/minimax-music.md) | MiniMax Music 01 generates a full song with vocals and accompaniment from your lyrics, following the style and voice of a reference song… | [$0.035 per run](https://sandbaseai.github.io/cli/?model=minimax%2Fminimax-music#inspect) |
| [`minimax/music/2.5`](../models/minimax/music/2.5.md) | MiniMax Music 2.5 composes a full song with vocals and accompaniment from a style prompt and lyrics, or an instrumental track without… | [$0.15 per run](https://sandbaseai.github.io/cli/?model=minimax%2Fmusic%2F2.5#inspect) |
| [`minimax/music/2.6`](../models/minimax/music/2.6.md) | MiniMax Music 2.6 by MiniMax composes a full song with vocals and accompaniment from a style prompt and lyrics, or an instrumental track… | [$0.15 per run](https://sandbaseai.github.io/cli/?model=minimax%2Fmusic%2F2.6#inspect) |
| [`minimax/music/3`](../models/minimax/music/3.md) | MiniMax Music 3 by MiniMax composes a complete song up to five minutes long with expressive vocals and evolving arrangements from a style… | [$0.002–$0.6 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=minimax%2Fmusic%2F3#inspect) |
| [`minimax/music/v1.5`](../models/minimax/music/v1.5.md) | MiniMax Music 1.5 composes a full song with vocals and accompaniment from a style prompt and structured lyrics, with selectable sample… | [$0.03 per run](https://sandbaseai.github.io/cli/?model=minimax%2Fmusic%2Fv1.5#inspect) |
| [`minimax/music/v2`](../models/minimax/music/v2.md) | MiniMax Music 2.0 composes a full song with vocals and accompaniment from a style prompt and structured lyrics, with selectable sample… | [$0.03 per run](https://sandbaseai.github.io/cli/?model=minimax%2Fmusic%2Fv2#inspect) |
| [`minimax/preview/speech-2.5-hd`](../models/minimax/preview/speech-2.5-hd.md) | MiniMax Speech 2.5 HD Preview converts text into high-fidelity speech in 40 languages with system or cloned voices, emotion control, and… | [$0.0057 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=minimax%2Fpreview%2Fspeech-2.5-hd#inspect) |
| [`minimax/preview/speech-2.5-turbo`](../models/minimax/preview/speech-2.5-turbo.md) | MiniMax Speech 2.5 Turbo Preview converts text into natural, low-latency speech in 40 languages with system or cloned voices, emotion… | [$0.00342 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=minimax%2Fpreview%2Fspeech-2.5-turbo#inspect) |
| [`minimax/speech/02-hd`](../models/minimax/speech/02-hd.md) | MiniMax Speech 02 HD converts text into high-fidelity speech in 37 languages with system or cloned voices, emotion control, and pitch,… | [$0.0057 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=minimax%2Fspeech%2F02-hd#inspect) |
| [`minimax/speech/02-turbo`](../models/minimax/speech/02-turbo.md) | MiniMax Speech 02 Turbo converts text into natural, low-latency speech in 37 languages with system or cloned voices, emotion control, and… | [$0.00342 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=minimax%2Fspeech%2F02-turbo#inspect) |
| [`minimax/speech/2.6/hd`](../models/minimax/speech/2.6/hd.md) | MiniMax Speech 2.6 HD by MiniMax converts text into natural, high-fidelity speech in 40+ languages with system or cloned voices and… | [$0.0107 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=minimax%2Fspeech%2F2.6%2Fhd#inspect) |
| [`minimax/speech/2.6/turbo`](../models/minimax/speech/2.6/turbo.md) | MiniMax Speech 2.6 Turbo by MiniMax converts text into natural speech in 40+ languages with low latency, system or cloned voices, and… | [$0.00864 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=minimax%2Fspeech%2F2.6%2Fturbo#inspect) |
| [`minimax/speech/2.8/hd`](../models/minimax/speech/2.8/hd.md) | MiniMax Speech 2.8 HD by MiniMax converts text into expressive, high-fidelity speech in 40+ languages with system or cloned voices and… | [$0.0053 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=minimax%2Fspeech%2F2.8%2Fhd#inspect) |
| [`minimax/speech/2.8/turbo`](../models/minimax/speech/2.8/turbo.md) | MiniMax Speech 2.8 Turbo by MiniMax converts text into expressive speech in 40+ languages with low latency, system or cloned voices, and… | [$0.01056 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=minimax%2Fspeech%2F2.8%2Fturbo#inspect) |
| [`minimax/voice-clone`](../models/minimax/voice-clone.md) | MiniMax Voice Clone by MiniMax creates a reusable custom voice from a reference recording of at least 10 seconds and returns a short… | [$1.8 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=minimax%2Fvoice-clone#inspect) |
| [`minimax/voice-design`](../models/minimax/voice-design.md) | MiniMax Voice Design by MiniMax creates a new reusable voice from a text description of its timbre, age, and style, and returns a spoken… | [$3.03 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=minimax%2Fvoice-design#inspect) |

## Quick start

[Preview `minimax/h3-image` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=minimax%2Fh3-image) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "minimax/h3-image", "aspect_ratio": "16:9", "prompt": "A rustic farm-to-table feast on a weathered wooden table, overhead food photograph, warm side light", "resolution": "1K"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
