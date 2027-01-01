# Alibaba models and data APIs on SandBase · Pricing and examples

105 models · 5 data APIs

Choose a category, then open an ID for pricing, inputs and code examples.

- [Data APIs (5)](#data-apis)
- [Video models (59)](#video-models)
- [Audio models (8)](#audio-models)
- [Image models (20)](#image-models)
- [Language models (17)](#language-models)
- [Embedding models (1)](#embedding-models)
- [Quick start](#quick-start)

[Search Alibaba in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Alibaba%22) · Add keywords or filter by type and price. No API key required.

## Data APIs

| Endpoint | What it does | Price |
|---|---|---|
| [`alibaba/b2b-price-tiers`](../models/alibaba/b2b-price-tiers.md) | Read advertised unit prices in USD from source dollarPrice fields: quantity tiers when the product posts a ladder, otherwise one record… | variable (reference: $0.01) |
| [`alibaba/b2b-product`](../models/alibaba/b2b-product.md) | Read an Alibaba wholesale product title, MOQ, quantity unit, supplier identity and ordered original-resolution gallery image URLs. | variable (reference: $0.01) |
| [`alibaba/b2b-search`](../models/alibaba/b2b-search.md) | Find wholesale products and suppliers in Alibaba's public keyword search (/trade/search, relevance-ranked, up to 48 offers per page with a… | variable (reference: $0.01) |
| [`alibaba/b2b-specifications`](../models/alibaba/b2b-specifications.md) | Read supplier-advertised product specifications as name/value pairs. | variable (reference: $0.01) |
| [`alibaba/b2b-supplier`](../models/alibaba/b2b-supplier.md) | Read the supplier summary attached to an Alibaba product: identity, country, business type, platform tenure and source-reported… | variable (reference: $0.01) |

## Video models

| Endpoint | What it does | Price |
|---|---|---|
| [`alibaba/flashvsr`](../models/alibaba/flashvsr.md) | FlashVSR is a video super-resolution model that upscales videos to higher resolutions (720p / 1080p / 2K / 4K) with fast inference. | variable (reference: $0.155) |
| [`alibaba/happy-horse/1.1/image-to-video`](../models/alibaba/happy-horse/1.1/image-to-video.md) | Happy Horse 1.1 by Alibaba - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion,… | $0.21–$1.44 per run in these examples (actual price may fall outside this range) |
| [`alibaba/happy-horse/1.1/reference-to-video`](../models/alibaba/happy-horse/1.1/reference-to-video.md) | Happy Horse 1.1 by Alibaba - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion,… | $0.21–$1.44 per run in these examples (actual price may fall outside this range) |
| [`alibaba/happy-horse/1.1/text-to-video`](../models/alibaba/happy-horse/1.1/text-to-video.md) | Happy Horse 1.1 Text to Video by Alibaba generates a 3 to 15 second clip from a text prompt at 480p, 720p, or 1080p, in 10 aspect ratios… | $0.21–$1.44 per run in these examples (actual price may fall outside this range) |
| [`alibaba/happy-horse/image-to-video`](../models/alibaba/happy-horse/image-to-video.md) | Alibaba's #1-ranked Happy Horse 1.0 generates stunning 1080p videos with synchronized native audio and multilingual lip-sync, transforming… | $0.42–$1.92 per run in these examples (actual price may fall outside this range) |
| [`alibaba/happy-horse/reference-to-video`](../models/alibaba/happy-horse/reference-to-video.md) | Alibaba's #1-ranked Happy Horse 1.0 generates stunning 1080p videos with synchronized native audio and multilingual lip-sync, transforming… | $0.42–$1.92 per run in these examples (actual price may fall outside this range) |
| [`alibaba/happy-horse/text-to-video`](../models/alibaba/happy-horse/text-to-video.md) | Alibaba's #1-ranked Happy Horse 1.0 generates stunning 1080p videos with synchronized native audio and multilingual lip-sync, transforming… | $0.42–$1.92 per run in these examples (actual price may fall outside this range) |
| [`alibaba/happy-horse/video-edit`](../models/alibaba/happy-horse/video-edit.md) | Happy Horse Video Edit by Alibaba changes the look, objects, or scene of a 3 to 60 second clip from a text instruction and up to 5… | variable (reference: $1.4) |
| [`alibaba/happywan/image-to-video`](../models/alibaba/happywan/image-to-video.md) | HappyWan - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion, camera movement,… | $0.1–$1.2 per run in these examples (actual price may fall outside this range) |
| [`alibaba/happywan/prime/image-to-video`](../models/alibaba/happywan/prime/image-to-video.md) | HappyWan Prime - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion, camera… | $0.28–$2.33199 per run in these examples (actual price may fall outside this range) |
| [`alibaba/happywan/prime/reference-to-video`](../models/alibaba/happywan/prime/reference-to-video.md) | HappyWan Prime generates up to 45-second videos with native audio from reference images, videos, and audio, keeping subjects, motion, and… | variable (reference: $0.7) |
| [`alibaba/happywan/prime/text-to-video`](../models/alibaba/happywan/prime/text-to-video.md) | HappyWan Prime turns a text prompt into a video of up to 45 seconds at 24fps, with native dialogue, music, and sound effects. | $0.28–$2.33199 per run in these examples (actual price may fall outside this range) |
| [`alibaba/happywan/prime/video`](../models/alibaba/happywan/prime/video.md) | HappyWan Prime Video generates videos up to 45 seconds with native audio from text, a first/last frame, or reference images, videos, and… | variable (reference: $0.7) |
| [`alibaba/happywan/prime/video-edit`](../models/alibaba/happywan/prime/video-edit.md) | HappyWan Prime Video Edit restyles or modifies an input video from a text instruction, optionally guided by reference images and audio,… | variable (reference: $1.12) |
| [`alibaba/happywan/prime/video-extend`](../models/alibaba/happywan/prime/video-extend.md) | HappyWan Prime Video Extend continues an input video forward from a text instruction, optionally guided by reference images and audio,… | variable (reference: $1.96) |
| [`alibaba/happywan/reference-to-video`](../models/alibaba/happywan/reference-to-video.md) | HappyWan generates up to 45-second videos with native audio from reference images, videos, and audio, keeping subjects, motion, and voice… | variable (reference: $0.5) |
| [`alibaba/happywan/text-to-video`](../models/alibaba/happywan/text-to-video.md) | HappyWan turns a text prompt into a video of up to 45 seconds at 24fps, with native dialogue, music, and sound effects. | $0.1–$1.2 per run in these examples (actual price may fall outside this range) |
| [`alibaba/happywan/video`](../models/alibaba/happywan/video.md) | HappyWan Video generates videos up to 45 seconds with native audio from text, a first/last frame, or reference images, videos, and audio. | variable (reference: $0.5) |
| [`alibaba/happywan/video-edit`](../models/alibaba/happywan/video-edit.md) | Wan 3.0 Video Edit restyles or modifies an input video from a text instruction, optionally guided by reference images and audio, keeping… | variable (reference: $1) |
| [`alibaba/happywan/video-extend`](../models/alibaba/happywan/video-extend.md) | Wan 3.0 Video Extend continues an input video forward from a text instruction, optionally guided by reference images and audio, with… | variable (reference: $2) |
| [`alibaba/wan/2.2/animate/move`](../models/alibaba/wan/2.2/animate/move.md) | Wan 2.2 Animate Move animates the character in the image with the motion of the reference video. | variable (reference: $0.75) |
| [`alibaba/wan/2.2/animate/replace`](../models/alibaba/wan/2.2/animate/replace.md) | Wan 2.2 Animate Replace replaces the person in the reference video with the character from the image. | variable (reference: $0.75) |
| [`alibaba/wan/2.2/speech-to-video`](../models/alibaba/wan/2.2/speech-to-video.md) | Wan 2.2 Speech to Video turns a portrait image and a speech audio into a talking video guided by a prompt. | variable (reference: $1) |
| [`alibaba/wan/2.5/image-to-video`](../models/alibaba/wan/2.5/image-to-video.md) | Wan 2.5 by Alibaba - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion, camera… | $0.25–$1.5 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/2.5/text-to-video`](../models/alibaba/wan/2.5/text-to-video.md) | Wan 2.5 Text to Video by Alibaba generates a 5 or 10 second clip from a Chinese or English text prompt at 480p, 720p, or 1080p, with an… | $0.25–$1.5 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/2.6/flash/image-to-video`](../models/alibaba/wan/2.6/flash/image-to-video.md) | Wan 2.6 Flash by Alibaba - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion,… | $0.25–$1.125 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/2.6/flash/reference-to-video`](../models/alibaba/wan/2.6/flash/reference-to-video.md) | Alibaba Wan 2.6 Flash reference-to-video model that places characters from reference images or videos into a new scene, with optional… | $0.25–$1.5 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/2.6/image-to-video`](../models/alibaba/wan/2.6/image-to-video.md) | Alibaba Wan 2.6 image-to-video model transforming still images into video. Supports first-frame-to-video only. | $0.5–$1.5 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/2.6/reference-to-video`](../models/alibaba/wan/2.6/reference-to-video.md) | Alibaba Wan 2.6 reference-to-video model generating video guided by reference content. | $1–$2.25 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/2.6/text-to-video`](../models/alibaba/wan/2.6/text-to-video.md) | Alibaba Wan 2.6 text-to-video model with cinematic visuals, configurable duration (5 or 10 seconds) and resolution. | $0.5–$1.5 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/2.7/image-to-video`](../models/alibaba/wan/2.7/image-to-video.md) | Alibaba Wan 2.7 image-to-video model transforming still images into video with native audio generation. | $0.2–$1.05 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/2.7/reference-to-video`](../models/alibaba/wan/2.7/reference-to-video.md) | Alibaba Wan 2.7 reference-to-video model generating video guided by reference content. | $0.2–$1.05 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/2.7/text-to-video`](../models/alibaba/wan/2.7/text-to-video.md) | Alibaba Wan 2.7 text-to-video model with cinematic visuals, native audio generation, and configurable duration and resolution. | $0.2–$1.05 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/2.7/video-edit`](../models/alibaba/wan/2.7/video-edit.md) | Alibaba Wan 2.7 video editing model. | variable (reference: $0.5) |
| [`alibaba/wan/2.7/video-extend`](../models/alibaba/wan/2.7/video-extend.md) | Alibaba Wan 2.7 Video Extend continues an input clip from a text instruction, optionally ending on a chosen last frame, for a total length… | $0.2–$1.05 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/3.0/image-to-video`](../models/alibaba/wan/3.0/image-to-video.md) | Wan 3.0 by Alibaba - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion, camera… | $0.1–$1.2 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/3.0/prime/image-to-video`](../models/alibaba/wan/3.0/prime/image-to-video.md) | Wan 3.0 Prime by Alibaba - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion,… | $0.136–$1.68 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/3.0/prime/reference-to-video`](../models/alibaba/wan/3.0/prime/reference-to-video.md) | Wan 3.0 Prime by Alibaba generates up to 30-second videos with native audio from reference images, videos, and audio, keeping subjects,… | variable (reference: $0.7) |
| [`alibaba/wan/3.0/prime/text-to-video`](../models/alibaba/wan/3.0/prime/text-to-video.md) | Wan 3.0 Prime by Alibaba turns a text prompt into a video of up to 30 seconds at 30fps, with native dialogue, music, and sound effects. | $0.136–$1.68 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/3.0/prime/video`](../models/alibaba/wan/3.0/prime/video.md) | Alibaba Wan 3.0 Prime Video generates videos up to 30 seconds with native audio from text, a first/last frame, or reference images,… | variable (reference: $0.7) |
| [`alibaba/wan/3.0/prime/video-edit`](../models/alibaba/wan/3.0/prime/video-edit.md) | Wan 3.0 Prime Video Edit by Alibaba restyles or modifies an input video from a text instruction, optionally guided by reference images and… | variable (reference: $1.4) |
| [`alibaba/wan/3.0/prime/video-extend`](../models/alibaba/wan/3.0/prime/video-extend.md) | Wan 3.0 Prime Video Extend by Alibaba continues an input video forward from a text instruction, optionally guided by reference images and… | variable (reference: $2.8) |
| [`alibaba/wan/3.0/pro/image-to-video`](../models/alibaba/wan/3.0/pro/image-to-video.md) | Wan 3.0 Pro by Alibaba - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion,… | $0.36–$1.38 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/3.0/pro/prime/image-to-video`](../models/alibaba/wan/3.0/pro/prime/image-to-video.md) | Wan 3.0 Pro Prime by Alibaba - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural… | $0.52–$1.86 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/3.0/pro/prime/reference-to-video`](../models/alibaba/wan/3.0/pro/prime/reference-to-video.md) | Wan 3.0 Pro Prime by Alibaba generates up to 30-second videos with native audio from reference images, videos, and audio, keeping… | variable (reference: $1.3) |
| [`alibaba/wan/3.0/pro/prime/text-to-video`](../models/alibaba/wan/3.0/pro/prime/text-to-video.md) | Wan 3.0 Pro Prime by Alibaba turns a text prompt into a video of up to 30 seconds at 30fps, with native dialogue, music, and sound… | $0.52–$1.86 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/3.0/pro/prime/video`](../models/alibaba/wan/3.0/pro/prime/video.md) | Alibaba Wan 3.0 Pro Prime Video generates videos up to 30 seconds with native audio from text, a first/last frame, or reference images,… | variable (reference: $1.3) |
| [`alibaba/wan/3.0/pro/prime/video-edit`](../models/alibaba/wan/3.0/pro/prime/video-edit.md) | Wan 3.0 Pro Prime Video Edit by Alibaba restyles or modifies an input video from a text instruction, optionally guided by reference images… | variable (reference: $2.6) |
| [`alibaba/wan/3.0/pro/prime/video-extend`](../models/alibaba/wan/3.0/pro/prime/video-extend.md) | Wan 3.0 Pro Prime Video Extend by Alibaba continues an input video forward from a text instruction, optionally guided by reference images… | variable (reference: $5.2) |
| [`alibaba/wan/3.0/pro/reference-to-video`](../models/alibaba/wan/3.0/pro/reference-to-video.md) | Wan 3.0 Pro by Alibaba generates up to 30-second videos with native audio from reference images, videos, and audio, keeping subjects,… | variable (reference: $0.9) |
| [`alibaba/wan/3.0/pro/text-to-video`](../models/alibaba/wan/3.0/pro/text-to-video.md) | Wan 3.0 Pro by Alibaba turns a text prompt into a video of up to 30 seconds at 30fps, with native dialogue, music, and sound effects,… | $0.36–$1.38 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/3.0/pro/video`](../models/alibaba/wan/3.0/pro/video.md) | Alibaba Wan 3.0 Pro Video generates videos up to 30 seconds with native audio from text, a first/last frame, or reference images, videos,… | variable (reference: $0.9) |
| [`alibaba/wan/3.0/pro/video-edit`](../models/alibaba/wan/3.0/pro/video-edit.md) | Wan 3.0 Pro Video Edit by Alibaba restyles or modifies an input video from a text instruction, optionally guided by reference images and… | variable (reference: $1.8) |
| [`alibaba/wan/3.0/pro/video-extend`](../models/alibaba/wan/3.0/pro/video-extend.md) | Wan 3.0 Pro Video Extend by Alibaba continues an input video forward from a text instruction, optionally guided by reference images and… | variable (reference: $3.6) |
| [`alibaba/wan/3.0/reference-to-video`](../models/alibaba/wan/3.0/reference-to-video.md) | Wan 3.0 by Alibaba generates up to 30-second videos with native audio from reference images, videos, and audio, keeping subjects, motion,… | variable (reference: $0.5) |
| [`alibaba/wan/3.0/text-to-video`](../models/alibaba/wan/3.0/text-to-video.md) | Wan 3.0 by Alibaba turns a text prompt into a video of up to 30 seconds at 30fps, with native dialogue, music, and sound effects. | $0.1–$1.2 per run in these examples (actual price may fall outside this range) |
| [`alibaba/wan/3.0/video`](../models/alibaba/wan/3.0/video.md) | Alibaba Wan 3.0 Video generates videos up to 30 seconds with native audio from text, a first/last frame, or reference images, videos, and… | variable (reference: $0.5) |
| [`alibaba/wan/3.0/video-edit`](../models/alibaba/wan/3.0/video-edit.md) | Wan 3.0 Video Edit by Alibaba restyles or modifies an input video from a text instruction, optionally guided by reference images and… | variable (reference: $1) |
| [`alibaba/wan/3.0/video-extend`](../models/alibaba/wan/3.0/video-extend.md) | Wan 3.0 Video Extend by Alibaba continues an input video forward from a text instruction, optionally guided by reference images and audio,… | variable (reference: $2) |

## Audio models

| Endpoint | What it does | Price |
|---|---|---|
| [`alibaba/qwen-3-tts/0.6b`](../models/alibaba/qwen-3-tts/0.6b.md) | Qwen 3 Tts 0.6b is Alibaba's text-to-speech AI model. Generate human-like voiceovers with expressive intonation, multilingual support, and… | $0.00077 per run in this example (actual price may vary) |
| [`alibaba/qwen-3-tts/1.7b`](../models/alibaba/qwen-3-tts/1.7b.md) | Qwen 3 Tts 1.7b is Alibaba's text-to-speech AI model. Generate human-like voiceovers with expressive intonation, multilingual support, and… | $0.00099 per run in this example (actual price may vary) |
| [`alibaba/qwen-3-tts/clone-voice/0.6b`](../models/alibaba/qwen-3-tts/clone-voice/0.6b.md) | Qwen 3 TTS - Clone Voice [0.6B] builds a reusable speaker embedding (safetensors file) from up to 5 minutes of reference speech. Pass the… | variable (reference: $0.0007) |
| [`alibaba/qwen-3-tts/clone-voice/1.7b`](../models/alibaba/qwen-3-tts/clone-voice/1.7b.md) | Qwen 3 TTS - Clone Voice [1.7B] builds a reusable speaker embedding (safetensors file) from up to 5 minutes of reference speech. Pass the… | variable (reference: $0.0008) |
| [`alibaba/qwen-3-tts/voice-design/1.7b`](../models/alibaba/qwen-3-tts/voice-design/1.7b.md) | Qwen 3 TTS Voice Design [1.7B] creates a new voice from a natural-language description and speaks your text with it, in 10 languages… | $0.00855 per run in this example (actual price may vary) |
| [`alibaba/qwen-audio-3-tts`](../models/alibaba/qwen-audio-3-tts.md) | Qwen Audio 3.0 TTS Flash by Alibaba converts text into natural speech in 10 languages with 45 preset voices. It is tuned for fast… | $0.0023 per run in this example (actual price may vary) |
| [`alibaba/qwen-audio-3.1-tts/flash`](../models/alibaba/qwen-audio-3.1-tts/flash.md) | Qwen Audio 3.1 TTS Flash by Alibaba turns text into speech in 37 languages and Chinese dialects with 84 preset voices. It is the… | $0 per run in this example (actual price may vary) |
| [`alibaba/qwen-audio-3.1-tts/plus`](../models/alibaba/qwen-audio-3.1-tts/plus.md) | Qwen Audio 3.1 TTS Plus by Alibaba is the high-fidelity tier for brand voices, dubbing and audio content. It reads text in 37 languages… | $0 per run in this example (actual price may vary) |

## Image models

| Endpoint | What it does | Price |
|---|---|---|
| [`alibaba/qwen-image-2`](../models/alibaba/qwen-image-2.md) | Alibaba Qwen Image 2 text-to-image model with high-quality generation and configurable output format. | $0.035 per run |
| [`alibaba/qwen-image-3.5/edit`](../models/alibaba/qwen-image-3.5/edit.md) | Qwen Image 3.5 by Alibaba edits images from a text instruction, using one to ten reference images. | $0.018374–$0.074909 per run in these examples (actual price may fall outside this range) |
| [`alibaba/qwen-image-3.5/text-to-image`](../models/alibaba/qwen-image-3.5/text-to-image.md) | Qwen Image 3.5 by Alibaba generates images from Chinese or English text prompts, with preset aspect ratios and up to six images per request. | $0.011307–$0.067842 per run in these examples (actual price may fall outside this range) |
| [`alibaba/qwen-image-3/edit`](../models/alibaba/qwen-image-3/edit.md) | Alibaba Qwen Image 3 image editing model with support for up to three reference images. | $0.033 per run in this example (actual price may vary) |
| [`alibaba/qwen-image-3/pro/edit`](../models/alibaba/qwen-image-3/pro/edit.md) | Alibaba Qwen Image 3 Pro image editing model with support for up to three reference images. | $0.043 per run in this example (actual price may vary) |
| [`alibaba/qwen-image-3/pro/text-to-image`](../models/alibaba/qwen-image-3/pro/text-to-image.md) | Qwen Image 3 Pro by Alibaba - the highest-fidelity Qwen Image 3 tier for photorealistic images and dense, text-heavy layouts, with 1K and… | $0.04–$0.45 per run in these examples (actual price may fall outside this range) |
| [`alibaba/qwen-image-3/text-to-image`](../models/alibaba/qwen-image-3/text-to-image.md) | Qwen Image 3 by Alibaba - generate stunning images from text prompts with state-of-the-art AI. Supports multiple aspect ratios, styles,… | $0.03–$0.18 per run in these examples (actual price may fall outside this range) |
| [`alibaba/qwen-image-edit`](../models/alibaba/qwen-image-edit.md) | Qwen Image Edit is Alibaba's intelligent image editing model. Transform, retouch, and reimagine existing images using text prompts - from… | $0.045 per call |
| [`alibaba/qwen-image-edit/2511`](../models/alibaba/qwen-image-edit/2511.md) | Qwen Image Edit 2511 by Alibaba - AI-powered image editing, style transfer, and transformation. Edit photos with natural language… | $0.03 per call |
| [`alibaba/qwen-image-edit/2511/multiple-angles`](../models/alibaba/qwen-image-edit/2511/multiple-angles.md) | Qwen Image Edit 2511 Multiple Angles by Alibaba - AI-powered image editing, style transfer, and transformation. Edit photos with natural… | $0.035 per call |
| [`alibaba/wan/2.5/image-to-image`](../models/alibaba/wan/2.5/image-to-image.md) | Alibaba Wan 2.5 image-to-image model that edits one or more input images from a natural-language instruction, with selectable output… | $0.05 per run |
| [`alibaba/wan/2.5/text-to-image`](../models/alibaba/wan/2.5/text-to-image.md) | Wan 2.5 is Alibaba's advanced text-to-image AI model. Create photorealistic images, illustrations, and concept art from natural language… | $0.05 per run |
| [`alibaba/wan/2.6/image-to-image`](../models/alibaba/wan/2.6/image-to-image.md) | Alibaba Wan 2.6 image-to-image model that edits images from a natural-language instruction, with multi-reference support and selectable… | $0.03 per run |
| [`alibaba/wan/2.6/text-to-image`](../models/alibaba/wan/2.6/text-to-image.md) | Alibaba Wan 2.6 text-to-image model with high-quality generation and selectable aspect ratio. | $0.03 per run |
| [`alibaba/wan/2.7/image-to-image`](../models/alibaba/wan/2.7/image-to-image.md) | Alibaba Wan 2.7 image-to-image model that edits images from a natural-language instruction, with multi-reference support and selectable… | $0.03 per run |
| [`alibaba/wan/2.7/pro/image-to-image`](../models/alibaba/wan/2.7/pro/image-to-image.md) | Alibaba Wan 2.7 Pro image-to-image model that edits images from a natural-language instruction, with multi-reference support and… | $0.075 per run |
| [`alibaba/wan/2.7/pro/text-to-image`](../models/alibaba/wan/2.7/pro/text-to-image.md) | Alibaba Wan 2.7 Pro text-to-image model with enhanced quality and selectable aspect ratio. | $0.075 per run |
| [`alibaba/wan/2.7/text-to-image`](../models/alibaba/wan/2.7/text-to-image.md) | Alibaba Wan 2.7 text-to-image model with high-quality generation and selectable aspect ratio. | $0.03 per run |
| [`alibaba/z-image/base`](../models/alibaba/z-image/base.md) | Z Image Base by Alibaba - generate stunning images from text prompts with state-of-the-art AI. Supports multiple aspect ratios, styles,… | $0.01 per call |
| [`alibaba/z-image/turbo/edit`](../models/alibaba/z-image/turbo/edit.md) | Z Image Turbo Edit by Alibaba - AI-powered image editing, style transfer, and transformation. Edit photos with natural language… | $0.005 per call |

## Language models

| Endpoint | What it does | Price |
|---|---|---|
| [`alibaba/qwen3-32b`](../models/alibaba/qwen3-32b.md) | Qwen3 32B is the largest dense model in Alibaba's open-weight Qwen3 family, released in April 2025 with 32.8 billion parameters. One model… | $0.16 input / $0.64 output per 1M tokens |
| [`alibaba/qwen3-vl-235b-a22b-instruct`](../models/alibaba/qwen3-vl-235b-a22b-instruct.md) | Qwen3-VL 235B A22B Instruct is the largest Mixture-of-Experts model in Alibaba's open-weight Qwen3-VL vision-language family, in its… | $0.4 input / $1.6 output per 1M tokens |
| [`alibaba/qwen3-vl-30b-a3b-instruct`](../models/alibaba/qwen3-vl-30b-a3b-instruct.md) | Qwen3-VL 30B A3B Instruct is the mid-size Mixture-of-Experts, non-thinking edition of Alibaba's open-weight Qwen3-VL vision-language… | $0.13 input / $0.52 output per 1M tokens |
| [`alibaba/qwen3.5-35b-a3b`](../models/alibaba/qwen3.5-35b-a3b.md) | Qwen3.5 35B A3B is an open-weight native vision-language model from Alibaba's Qwen3.5 series, released in February 2026, pairing linear… | $0.25 input / $2 output per 1M tokens |
| [`alibaba/qwen3.6-27b`](../models/alibaba/qwen3.6-27b.md) | Qwen3.6 27B is an open-weight dense 27-billion-parameter vision-language model in Alibaba's Qwen3.6 family, released in April 2026 with… | $0.6 input / $3.6 output per 1M tokens |
| [`alibaba/qwen3.6-plus`](../models/alibaba/qwen3.6-plus.md) | Qwen3.6 Plus is the Plus tier of Alibaba's Qwen3.6 series, a hosted native vision-language reasoning model released in April 2026. Alibaba… | $0.5 input / $3 output per 1M tokens |
| [`alibaba/qwen3.7-flash`](../models/alibaba/qwen3.7-flash.md) | Qwen3.7 Flash is the Flash tier of Alibaba's Qwen3.7 series, a native vision-language reasoning model that accepts text, images and video,… | $0.03 input / $0.13 output per 1M tokens |
| [`alibaba/qwen3.7-max`](../models/alibaba/qwen3.7-max.md) | Qwen3.7 Max is the largest and most capable model in Alibaba's Qwen3.7 series as of its May 2026 release, a reasoning model built for… | $2.5 input / $7.5 output per 1M tokens |
| [`alibaba/qwen3.7-plus`](../models/alibaba/qwen3.7-plus.md) | Qwen3.7 Plus is the balanced Plus tier of Alibaba's Qwen3.7 series, a reasoning model with text and image input released in June 2026.… | $0.4 input / $1.6 output per 1M tokens |
| [`alibaba/qwen3.8-2.4t-a95b`](../models/alibaba/qwen3.8-2.4t-a95b.md) | Qwen3.8 2.4T A95B is the open-weight release of Alibaba's Qwen3.8 Max-class model, a sparse Mixture-of-Experts with 2.4 trillion total and… | $2 input / $6 output per 1M tokens |
| [`alibaba/qwen3.8-27b`](../models/alibaba/qwen3.8-27b.md) | Qwen3.8 27B is the compact dense member of Alibaba's Qwen3.8 family, an open-weight native vision-language model that understands images… | $0.5 input / $3 output per 1M tokens |
| [`alibaba/qwen3.8-max`](../models/alibaba/qwen3.8-max.md) | Qwen3.8 Max is Alibaba's flagship Qwen3.8 model, a 2.4-trillion-parameter Mixture-of-Experts reasoning model with native vision… | $2 input / $6 output per 1M tokens |
| [`alibaba/qwen3.8-max-0902`](../models/alibaba/qwen3.8-max-0902.md) | Qwen3.8 Max (0902) is the pinned snapshot of Alibaba's Qwen3.8 Max dated September 2, 2026, intended for workloads that need a fixed… | $2 input / $6 output per 1M tokens |
| [`alibaba/qwen3.8-max-prime`](../models/alibaba/qwen3.8-max-prime.md) | Qwen3.8 Max Prime is the Fast mode (Prime) serving option for Alibaba's Qwen3.8 Max: the same model with the same vision input and… | $4 input / $12 output per 1M tokens |
| [`alibaba/qwen3.8-omni-flash`](../models/alibaba/qwen3.8-omni-flash.md) | Qwen3.8 Omni Flash is Alibaba's omni-modal reasoning model in the Qwen3.8 family, accepting text, image, audio and video input and… | $0.15 input / $0.47 output per 1M tokens |
| [`alibaba/qwen4-35b-a3b`](../models/alibaba/qwen4-35b-a3b.md) | Qwen4 35B A3B is the first open-weight model of Alibaba's Qwen4 generation, released in December 2026 on the same architecture as Qwen4… | $0.06 input / $0.36 output per 1M tokens |
| [`alibaba/qwen4-max`](../models/alibaba/qwen4-max.md) | Qwen4 Max is the flagship of Alibaba's Qwen 4 generation, released in November 2026. It is a multimodal reasoning model that takes text,… | $1.5 input / $4.5 output per 1M tokens |

## Embedding models

| Endpoint | What it does | Price |
|---|---|---|
| [`alibaba/text-embedding-v4`](../models/alibaba/text-embedding-v4.md) | Alibaba Cloud Model Studio text-embedding-v4 is a Qwen3-Embedding series text embedding model for semantic search, retrieval-augmented… | $0.1 per 1M input tokens |

## Quick start

[Preview `alibaba/b2b-price-tiers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=alibaba%2Fb2b-price-tiers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/b2b-price-tiers", "url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
