# Bytedance models on SandBase · Pricing and examples

Choose a category, then open an ID for pricing, inputs and code examples.

- [Video models (27)](#video-models)
- [Language models (1)](#language-models)
- [Audio models (6)](#audio-models)
- [Image models (14)](#image-models)
- [Quick start](#quick-start)

[Search Bytedance in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Bytedance%22) · Add keywords or filter by type and price. No API key required.

## Video models

| Endpoint | What it does | Price |
|---|---|---|
| [`bytedance/dreamactor/2.0`](../models/bytedance/dreamactor/2.0.md) | DreamActor 2.0 by ByteDance transfers motion, facial expressions and lip movement from a driving video to the character in a reference… | variable (reference: $0.25) |
| [`bytedance/omnihuman/1.5`](../models/bytedance/omnihuman/1.5.md) | ByteDance OmniHuman 1.5 animates the person in a single image into a talking or performing video driven by an audio track, with optional… | variable (reference: $0.8) |
| [`bytedance/omnihuman/2.0`](../models/bytedance/omnihuman/2.0.md) | OmniHuman 2.0 by ByteDance turns a single image and an audio track into a talking or performing video that follows the audio. | variable (reference: $0.525) |
| [`bytedance/seed-audio/1.5/video-translation`](../models/bytedance/seed-audio/1.5/video-translation.md) | Seed Audio 1.5 Video Translation by ByteDance translates Chinese or English speech in a video into one of 30 languages and returns the… | variable (reference: $0.9) |
| [`bytedance/seedance/2.0/fast/image-to-video`](../models/bytedance/seedance/2.0/fast/image-to-video.md) | ByteDance's most advanced image-to-video model in its fast tier delivering lower latency and cost without compromising on cinematic… | $0.4–$1.6 per run in these examples (actual price may fall outside this range) |
| [`bytedance/seedance/2.0/fast/reference-to-video`](../models/bytedance/seedance/2.0/fast/reference-to-video.md) | ByteDance's most advanced reference-to-video model in its fast tier delivering lower latency and cost without compromising on cinematic… | variable (reference: $1) |
| [`bytedance/seedance/2.0/fast/text-to-video`](../models/bytedance/seedance/2.0/fast/text-to-video.md) | ByteDance's most advanced text-to-video model in its fast tier delivering lower latency and cost without compromising on cinematic output,… | $0.4–$1.6 per run in these examples (actual price may fall outside this range) |
| [`bytedance/seedance/2.0/image-to-video`](../models/bytedance/seedance/2.0/image-to-video.md) | ByteDance's most advanced image-to-video model transforming still images into cinematic video with native audio, multi-shot editing, and… | $0.48–$9.6 per run in these examples (actual price may fall outside this range) |
| [`bytedance/seedance/2.0/mini/image-to-video`](../models/bytedance/seedance/2.0/mini/image-to-video.md) | Seedance 2.0 Mini by Bytedance - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural… | $0.24–$0.96 per run in these examples (actual price may fall outside this range) |
| [`bytedance/seedance/2.0/mini/reference-to-video`](../models/bytedance/seedance/2.0/mini/reference-to-video.md) | Seedance 2.0 Mini by Bytedance - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural… | variable (reference: $0.6) |
| [`bytedance/seedance/2.0/mini/text-to-video`](../models/bytedance/seedance/2.0/mini/text-to-video.md) | Seedance 2.0 Mini Text to Video by ByteDance, the Seedance 2.0 tier for drafts and volume, generates a 4 to 15 second clip (or auto… | $0.24–$0.96 per run in these examples (actual price may fall outside this range) |
| [`bytedance/seedance/2.0/reference-to-video`](../models/bytedance/seedance/2.0/reference-to-video.md) | ByteDance's most advanced reference-to-video model generating cinematic video guided by reference content, with native audio, multi-shot… | variable (reference: $1.2) |
| [`bytedance/seedance/2.0/text-to-video`](../models/bytedance/seedance/2.0/text-to-video.md) | ByteDance's most advanced text-to-video model delivering cinematic output, native audio, multi-shot editing, and director-level camera… | $0.48–$9.6 per run in these examples (actual price may fall outside this range) |
| [`bytedance/seedance/2.5/flash/image-to-video`](../models/bytedance/seedance/2.5/flash/image-to-video.md) | ByteDance's Seedance 2.5 Flash image-to-video model, a faster and lower-cost tier of Seedance 2.5 that animates a still (with an optional… | $0.48–$1.92 per run in these examples (actual price may fall outside this range) |
| [`bytedance/seedance/2.5/flash/reference-to-video`](../models/bytedance/seedance/2.5/flash/reference-to-video.md) | ByteDance's Seedance 2.5 Flash reference-to-video model, a faster and lower-cost tier of Seedance 2.5 that generates up to 30 seconds of… | variable (reference: $1.2) |
| [`bytedance/seedance/2.5/flash/text-to-video`](../models/bytedance/seedance/2.5/flash/text-to-video.md) | ByteDance's Seedance 2.5 Flash text-to-video model, a faster and lower-cost tier of Seedance 2.5 that generates native single-shot clips… | $0.48–$1.92 per run in these examples (actual price may fall outside this range) |
| [`bytedance/seedance/2.5/image-to-video`](../models/bytedance/seedance/2.5/image-to-video.md) | ByteDance's next-generation image-to-video model, animating a single still into a native clip up to 30 seconds at 720p with continuous,… | $0.72–$11.52 per run in these examples (actual price may fall outside this range) |
| [`bytedance/seedance/2.5/reference-to-video`](../models/bytedance/seedance/2.5/reference-to-video.md) | ByteDance's next-generation reference-to-video model, generating video from multimodal references (images, videos, audio) and locking a… | variable (reference: $1.8) |
| [`bytedance/seedance/2.5/text-to-video`](../models/bytedance/seedance/2.5/text-to-video.md) | ByteDance's next-generation text-to-video model, generating native single-shot clips up to 30 seconds at 720p with coherent motion, native… | $0.72–$11.52 per run in these examples (actual price may fall outside this range) |
| [`bytedance/seedance/2.6/flash/image-to-video`](../models/bytedance/seedance/2.6/flash/image-to-video.md) | ByteDance's Seedance 2.6 Flash, the faster and lower-cost tier of Seedance 2.6, image-to-video model animates a first frame, with an… | $0.64–$2.56 per run in these examples (actual price may fall outside this range) |
| [`bytedance/seedance/2.6/flash/reference-to-video`](../models/bytedance/seedance/2.6/flash/reference-to-video.md) | ByteDance's Seedance 2.6 Flash, the faster and lower-cost tier of Seedance 2.6, reference-to-video model generates 4 to 30 seconds of 720p… | variable (reference: $0.8) |
| [`bytedance/seedance/2.6/flash/text-to-video`](../models/bytedance/seedance/2.6/flash/text-to-video.md) | ByteDance's Seedance 2.6 Flash, the faster and lower-cost tier of Seedance 2.6, text-to-video model generates native clips of 4 to 30… | $0.64–$2.56 per run in these examples (actual price may fall outside this range) |
| [`bytedance/seedance/2.6/image-to-video`](../models/bytedance/seedance/2.6/image-to-video.md) | ByteDance's Seedance 2.6 image-to-video model animates a first frame, with an optional last frame, into a native clip of 4 to 30 seconds… | $1.52–$12.16 per run in these examples (actual price may fall outside this range) |
| [`bytedance/seedance/2.6/reference-to-video`](../models/bytedance/seedance/2.6/reference-to-video.md) | ByteDance's Seedance 2.6 reference-to-video model generates 4 to 30 seconds of 720p, 1080p, or 4K video from reference images, videos, and… | variable (reference: $1.9) |
| [`bytedance/seedance/2.6/text-to-video`](../models/bytedance/seedance/2.6/text-to-video.md) | ByteDance's Seedance 2.6 text-to-video model generates native clips of 4 to 30 seconds at 720p, 1080p, or 4K with steadier motion,… | $1.52–$12.16 per run in these examples (actual price may fall outside this range) |
| [`bytedance/seedvr/upscale/video`](../models/bytedance/seedvr/upscale/video.md) | SeedVR2 Video Upscale by ByteDance restores and enlarges a video by a factor (1× to 10×, default 2×) or to a target resolution from 720p… | variable (reference: $0.31104) |
| [`bytedance/upscaler/video`](../models/bytedance/upscaler/video.md) | Bytedance Video Upscaler upscales videos to 4K resolution with AI-powered enhancement. Supports multiple quality tiers (fast, standard,… | variable (reference: $0.036) |

## Language models

| Endpoint | What it does | Price |
|---|---|---|
| [`bytedance/seed-2.1-pro`](../models/bytedance/seed-2.1-pro.md) | Seed 2.1 Pro is the larger of the two models in ByteDance Seed's Seed2.1 family, offered as Doubao-Seed-2.1-Pro through Doubao and Volcano… | $0.890208 input / $4.451039 output per 1M tokens |

## Audio models

| Endpoint | What it does | Price |
|---|---|---|
| [`bytedance/seed-audio/1.0`](../models/bytedance/seed-audio/1.0.md) | Seed Audio 1.0 by ByteDance generates natural speech and audio from text, guided by a preset or cloned voice, up to three reference audio… | variable (reference: $0.1875) |
| [`bytedance/seed-audio/1.5/stem-separation`](../models/bytedance/seed-audio/1.5/stem-separation.md) | Seed Audio 1.5 Stem Separation by ByteDance splits an audio recording into separate tracks such as vocals, sound effects, and background… | variable (reference: $0.05) |
| [`bytedance/seed-audio/1.5/text-to-audio`](../models/bytedance/seed-audio/1.5/text-to-audio.md) | Seed Audio 1.5 Text to Audio by ByteDance generates speech, music, and sound effects together from a text prompt, with up to six reference… | variable (reference: $0.15) |
| [`bytedance/seed-audio/1.5/video-dubbing`](../models/bytedance/seed-audio/1.5/video-dubbing.md) | Seed Audio 1.5 Video Dubbing by ByteDance re-voices a video: given the full spoken text, it generates a new audio performance aligned to… | variable (reference: $0.6) |
| [`bytedance/seed-speech/tts/2.0`](../models/bytedance/seed-speech/tts/2.0.md) | Seed Speech Tts 2.0 is Bytedance's text-to-speech AI model. Generate human-like voiceovers with expressive intonation, multilingual… | $0.045 per run in this example (actual price may vary) |
| [`bytedance/seed-tts/3.0`](../models/bytedance/seed-tts/3.0.md) | Seed TTS 3.0 by ByteDance turns text into natural multilingual speech with 500+ preset voices, Chinese dialect accents, and a free-text… | $0.0011 per run in this example (actual price may vary) |

## Image models

| Endpoint | What it does | Price |
|---|---|---|
| [`bytedance/seed3d/3.0/image-to-3d`](../models/bytedance/seed3d/3.0/image-to-3d.md) | Seed3D 3.0 by ByteDance turns one front image, plus up to five optional extra views, into a 3D model with PBR textures. Five geometry… | $0.168–$2.616 per run in these examples (actual price may fall outside this range) |
| [`bytedance/seed3d/3.0/texture`](../models/bytedance/seed3d/3.0/texture.md) | Seed3D 3.0 Texture by ByteDance paints PBR textures onto an existing untextured mesh from a front image and up to five optional extra… | $0.288–$0.432 per run in these examples (actual price may fall outside this range) |
| [`bytedance/seedream/4.5`](../models/bytedance/seedream/4.5.md) | A new-generation image creation model from ByteDance, Seedream 4.5 integrates text-to-image generation and image editing into a single… | $0.04 per call |
| [`bytedance/seedream/4.5/edit`](../models/bytedance/seedream/4.5/edit.md) | A new-generation image creation model from ByteDance, Seedream 4.5 integrates text-to-image generation and image editing into a single… | $0.04 per call |
| [`bytedance/seedream/5.0/flash`](../models/bytedance/seedream/5.0/flash.md) | Seedream 5.0 Flash is ByteDance's fast, low-cost Seedream 5.0 tier for high-volume text-to-image generation, with roughly 15–20 second… | $0.018 per call |
| [`bytedance/seedream/5.0/flash/edit`](../models/bytedance/seedream/5.0/flash/edit.md) | Seedream 5.0 Flash Editing edits and fuses up to 10 reference images from a text instruction at one flat price per image, with fast 15–20… | $0.018 per call |
| [`bytedance/seedream/5.0/lite`](../models/bytedance/seedream/5.0/lite.md) | Seedream 5.0 Lite — Fast Text-to-Image API The lightweight version of Seedream 5.0, delivering high-quality, low-latency AI image… | $0.035 per call |
| [`bytedance/seedream/5.0/lite/edit`](../models/bytedance/seedream/5.0/lite/edit.md) | Seedream 5.0 Lite — Fast Text-to-Image API The lightweight version of Seedream 5.0, delivering high-quality, low-latency AI image… | $0.035 per call |
| [`bytedance/seedream/5.0/pro`](../models/bytedance/seedream/5.0/pro.md) | Seedream 5.0 Pro by Bytedance - generate stunning images from text prompts with state-of-the-art AI. Supports multiple aspect ratios,… | $0.045 per run in this example (actual price may vary) |
| [`bytedance/seedream/5.0/pro/edit`](../models/bytedance/seedream/5.0/pro/edit.md) | Seedream 5.0 Pro is Bytedance's intelligent image editing model. Transform, retouch, and reimagine existing images using text prompts -… | $0.051 per run in this example (actual price may vary) |
| [`bytedance/seedream/5.5`](../models/bytedance/seedream/5.5.md) | Seedream 5.5 by ByteDance generates photorealistic images from text prompts, with accurate small and multilingual text and native… | $0.02–$0.035 per run in these examples (actual price may fall outside this range) |
| [`bytedance/seedream/5.5/edit`](../models/bytedance/seedream/5.5/edit.md) | Seedream 5.5 Edit by ByteDance edits images with text instructions and up to 10 reference images. It keeps unedited regions stable across… | $0.028–$0.043 per run in these examples (actual price may fall outside this range) |
| [`bytedance/seedream/5.5/layer-decomposition`](../models/bytedance/seedream/5.5/layer-decomposition.md) | Seedream 5.5 Layer Decomposition by ByteDance splits one image into a base image and up to 99 transparent PNG layers. Each layer comes… | variable (reference: $1.058) |
| [`bytedance/seedvr/upscale/image`](../models/bytedance/seedvr/upscale/image.md) | Seedvr Upscale Image by Bytedance - AI-powered image editing, style transfer, and transformation. Edit photos with natural language… | $0.01 per call |

## Quick start

[Preview `bytedance/dreamactor/2.0` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bytedance%2Fdreamactor%2F2.0) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/dreamactor/2.0", "image": "https://static.sandbase.ai/examples/1668055b-f263-449e-a2b0-64ce4b82aba2/input/e2db078d-d0b4-4317-bf55-9372a99f8359.png", "video": "https://static.sandbase.ai/examples/1668055b-f263-449e-a2b0-64ce4b82aba2/input/df52f6c5-d3e1-4bd2-8348-a8f1ab03ac18.mp4"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
