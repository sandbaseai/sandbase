# Meta models on SandBase · Pricing and examples

Choose a category, then open an ID for pricing, inputs and code examples.

- [Audio models (4)](#audio-models)
- [Language models (2)](#language-models)
- [Image models (6)](#image-models)
- [Video models (5)](#video-models)
- [Quick start](#quick-start)

[Search Meta in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Meta%22) · Add keywords or filter by type and price. No API key required.

## Audio models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`meta/demucs`](../models/meta/demucs.md) | Demucs by Meta separates a song into vocals, drums, bass, and other stems, plus guitar and piano with the 6-stem htdemucs_6s model, and… | [variable (reference: $0.042)](https://sandbaseai.github.io/cli/?model=meta%2Fdemucs#inspect) |
| [`meta/sam-audio/separate`](../models/meta/sam-audio/separate.md) | SAM Audio by Meta isolates any sound in a recording from a text description, such as a voice, an instrument or a dog barking. It returns… | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=meta%2Fsam-audio%2Fseparate#inspect) |
| [`meta/sam-audio/span-separate`](../models/meta/sam-audio/span-separate.md) | SAM Audio by Meta isolates a sound using time spans that mark where it occurs, optionally guided by a text description. It returns the… | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=meta%2Fsam-audio%2Fspan-separate#inspect) |
| [`meta/sam-audio/visual-separate`](../models/meta/sam-audio/visual-separate.md) | SAM Audio by Meta isolates the sound of an object or person in a video, guided by an optional mask video and text description. It returns… | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=meta%2Fsam-audio%2Fvisual-separate#inspect) |

## Language models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`meta/llama-3.3-70b-instruct`](../models/meta/llama-3.3-70b-instruct.md) | Llama 3.3 70B Instruct is Meta's instruction-tuned, text-only multilingual model released on December 6, 2024, built on an optimized… | [$0.1 input / $0.32 output per 1M tokens](https://sandbaseai.github.io/cli/?model=meta%2Fllama-3.3-70b-instruct#inspect) |
| [`meta/llama-guard-4-12b`](../models/meta/llama-guard-4-12b.md) | Llama Guard 4 is a Llama 4 Scout-derived multimodal pretrained model, fine-tuned for content safety classification. Similar to previous… | [$0.18 input / $0.18 output per 1M tokens](https://sandbaseai.github.io/cli/?model=meta%2Fllama-guard-4-12b#inspect) |

## Image models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`meta/muse-image-2/edit`](../models/meta/muse-image-2/edit.md) | Edit or combine up to 10 reference images with a text prompt using Meta Muse Image 2. | [$0.01–$0.1 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=meta%2Fmuse-image-2%2Fedit#inspect) |
| [`meta/muse-image-2/text-to-image`](../models/meta/muse-image-2/text-to-image.md) | Generate images from text prompts with Meta Muse Image 2, Meta's latest image model with strong prompt following and legible in-image text. | [$0.01–$0.1 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=meta%2Fmuse-image-2%2Ftext-to-image#inspect) |
| [`meta/sam-3/3d-align`](../models/meta/sam-3/3d-align.md) | SAM 3D Align by Meta places a SAM 3D Body mesh into the scene of its source image, optionally combining it with a SAM 3D Objects mesh into… | [$0.024 per call](https://sandbaseai.github.io/cli/?model=meta%2Fsam-3%2F3d-align#inspect) |
| [`meta/sam-3/3d-body`](../models/meta/sam-3/3d-body.md) | SAM 3D Body by Meta reconstructs the 3D shape and pose of the people in a single image and returns them as a GLB mesh. | [$0.024 per call](https://sandbaseai.github.io/cli/?model=meta%2Fsam-3%2F3d-body#inspect) |
| [`meta/sam-3/3d-objects`](../models/meta/sam-3/3d-objects.md) | Sam 3 3d Objects by Meta - convert 2D images into 3D models with AI. Generate textured 3D assets from single photos for games, AR/VR,… | [$0.024 per run](https://sandbaseai.github.io/cli/?model=meta%2Fsam-3%2F3d-objects#inspect) |
| [`meta/sam-3/image`](../models/meta/sam-3/image.md) | SAM 3 Image is Meta's segmentation model. It finds objects in an image from a text, point, or box prompt and returns masks and the masked… | [$0.005 per call](https://sandbaseai.github.io/cli/?model=meta%2Fsam-3%2Fimage#inspect) |

## Video models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`meta/muse-video-2/continue-video`](../models/meta/muse-video-2/continue-video.md) | Continue an existing clip with a new 4-30 second 720p shot with native audio that picks up from its last frame, using Meta Muse Video 2. | [variable (reference: $2.8)](https://sandbaseai.github.io/cli/?model=meta%2Fmuse-video-2%2Fcontinue-video#inspect) |
| [`meta/muse-video-2/image-to-video`](../models/meta/muse-video-2/image-to-video.md) | Animate an image into a 4-30 second 720p video with synchronized native audio using Meta Muse Video 2. | [$0.32–$2.4 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=meta%2Fmuse-video-2%2Fimage-to-video#inspect) |
| [`meta/muse-video-2/reference-to-video`](../models/meta/muse-video-2/reference-to-video.md) | Generate 4-30 second 720p videos with native audio that keep characters, products, places, and voices consistent with up to 20 reference… | [$0.32–$2.4 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=meta%2Fmuse-video-2%2Freference-to-video#inspect) |
| [`meta/muse-video-2/text-to-video`](../models/meta/muse-video-2/text-to-video.md) | Generate 4-30 second 720p videos with synchronized native audio from a text prompt using Meta Muse Video 2. | [$0.32–$2.4 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=meta%2Fmuse-video-2%2Ftext-to-video#inspect) |
| [`meta/muse-video-2/video-to-video`](../models/meta/muse-video-2/video-to-video.md) | Edit or restyle up to 5 input videos with a text prompt, adding, removing, or replacing objects and characters or changing the camera,… | [variable (reference: $2.8)](https://sandbaseai.github.io/cli/?model=meta%2Fmuse-video-2%2Fvideo-to-video#inspect) |

## Quick start

[Preview `meta/demucs` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=meta%2Fdemucs) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meta/demucs", "audio": "https://static.sandbase.ai/examples/0a0d0297-def8-4c83-b0ea-7c85683384e5/input/495c75cc-ee64-4e72-920b-adf2cee5a542.mp3"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
