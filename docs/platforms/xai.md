# xAI models and data APIs on SandBase · Pricing and examples

26 models · 14 data APIs

Choose a category, then open an ID for pricing, inputs and code examples.

- [Data APIs (14)](#data-apis)
- [Language models (4)](#language-models)
- [Image models (7)](#image-models)
- [Video models (13)](#video-models)
- [Audio models (2)](#audio-models)
- [Quick start](#quick-start)

[Search xAI in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22xAI%22) · Add keywords or filter by type and price. No API key required.

## Data APIs

| Endpoint | What it does | Price |
|---|---|---|
| [`x-ai/consumer-plans`](../models/x-ai/consumer-plans.md) | To compare SuperGrok and X plans, find what a plan includes (Grok Bot, Imagine video, API access, usage multiple) or its price. | variable (reference: $0.01) |
| [`x-ai/get-bot-listing`](../models/x-ai/get-bot-listing.md) | To read what a marketplace bot does and how to import it, or check a Grok Bot plugin's publisher, marketplace link and terms. | variable (reference: $0.01) |
| [`x-ai/get-model`](../models/x-ai/get-model.md) | To answer what a specific Grok model supports (modalities, tools, reasoning, context, regions, rate limits) or costs. | variable (reference: $0.01) |
| [`x-ai/get-news-post`](../models/x-ai/get-news-post.md) | To read an xAI announcement such as a model launch, a compute partnership or a Grok Bot change, with its exact date. | variable (reference: $0.01) |
| [`x-ai/get-page`](../models/x-ai/get-page.md) | To read official Grok API guidance such as rate limit tiers, prompt caching rules, structured outputs or the REST API reference, ideally… | variable (reference: $0.01) |
| [`x-ai/get-site-page`](../models/x-ai/get-site-page.md) | Get page titles, outlines, links, and stripped Markdown content from x.ai, grok.com, and spacexsi.com by providing a relative path or full… | variable (reference: $0.01) |
| [`x-ai/list-changelog`](../models/x-ai/list-changelog.md) | To see what shipped in a Grok Bot or Grok Build release, when a feature landed, or what changed recently. | variable (reference: $0.01) |
| [`x-ai/list-marketplace-bots`](../models/x-ai/list-marketplace-bots.md) | To find ready-made Grok Bots for a job or browse a marketplace category before reading one with get_bot_listing. | variable (reference: $0.01) |
| [`x-ai/list-models`](../models/x-ai/list-models.md) | To list current Grok API models, compare context windows and prices, or find which model xAI recommends for a task. | variable (reference: $0.01) |
| [`x-ai/list-news`](../models/x-ai/list-news.md) | To find xAI announcements (model launches, Grok Bot, compute partnerships, Colossus) and their dates before reading one with get_news_post. | variable (reference: $0.01) |
| [`x-ai/list-pages`](../models/x-ai/list-pages.md) | To browse what the docs cover, list every Grok Bot or Grok Build page, or find the model-capabilities guides, before reading one with… | variable (reference: $0.01) |
| [`x-ai/model-pricing`](../models/x-ai/model-pricing.md) | To answer what a Grok model, tool call, batch request or storage costs. | variable (reference: $0.01) |
| [`x-ai/release-notes`](../models/x-ai/release-notes.md) | To find when a Grok model, API feature, price or deprecation shipped, or what changed recently. | variable (reference: $0.01) |
| [`x-ai/search-docs`](../models/x-ai/search-docs.md) | To find the docs.grok.com page for a Grok API topic (prompt caching, function calling, structured outputs, Batch API, rate limits, voice,… | variable (reference: $0.01) |

## Language models

| Endpoint | What it does | Price |
|---|---|---|
| [`x-ai/grok-4.3`](../models/x-ai/grok-4.3.md) | Grok 4.3 is an xAI reasoning model that xAI describes as fast and reliable, with strong tool calling and instruction following. It accepts… | $1.25 input / $2.5 output per 1M tokens |
| [`x-ai/grok-4.5`](../models/x-ai/grok-4.5.md) | Grok 4.5 is an xAI reasoning model for coding, agentic tasks and knowledge work, released on the xAI API in July 2026 and trained… | $2 input / $6 output per 1M tokens |
| [`x-ai/grok-4.6`](../models/x-ai/grok-4.6.md) | Grok 4.6 is xAI's frontier reasoning model for coding, agentic tasks and knowledge work, released in August 2026 as the successor to Grok… | $2 input / $6 output per 1M tokens |
| [`x-ai/grok-4.7`](../models/x-ai/grok-4.7.md) | Grok 4.7 is xAI's flagship reasoning model for coding, agentic tasks and knowledge work, released on the xAI API in September 2026 as the… | $2 input / $6 output per 1M tokens |

## Image models

| Endpoint | What it does | Price |
|---|---|---|
| [`x-ai/grok-imagine-image`](../models/x-ai/grok-imagine-image.md) | Grok Imagine Image by xAI generates images from a prompt or edits up to 5 input images, at $0.02 per image. Call it from this page,… | variable (reference: $0.02) |
| [`x-ai/grok-imagine-image-2.0`](../models/x-ai/grok-imagine-image-2.0.md) | Grok Imagine Image 2.0 by xAI generates images from a prompt or edits up to 5 input images at 1K, 1.5K or 2K. Call it from this page,… | variable (reference: $0.04) |
| [`x-ai/grok-imagine-image/2.0/edit`](../models/x-ai/grok-imagine-image/2.0/edit.md) | Grok Imagine Image 2.0 Edit is xAI's intelligent image editing model. Transform, retouch, and reimagine existing images using text prompts… | variable (reference: $0.07) |
| [`x-ai/grok-imagine-image/2.0/text-to-image`](../models/x-ai/grok-imagine-image/2.0/text-to-image.md) | Grok Imagine Image 2.0 by xAI - generate stunning images from text prompts with state-of-the-art AI. Supports multiple aspect ratios,… | variable (reference: $0.06) |
| [`x-ai/grok-imagine-image/edit`](../models/x-ai/grok-imagine-image/edit.md) | Grok Imagine Image Edit is xAI's intelligent image editing model. Transform, retouch, and reimagine existing images using text prompts -… | variable (reference: $0.022) |
| [`x-ai/grok-imagine-image/quality`](../models/x-ai/grok-imagine-image/quality.md) | Grok Imagine Image Quality by xAI - generate stunning images from text prompts with state-of-the-art AI. Supports multiple aspect ratios,… | variable (reference: $0.06) |
| [`x-ai/grok-imagine-image/quality/edit`](../models/x-ai/grok-imagine-image/quality/edit.md) | Grok Imagine Image Quality Edit is xAI's intelligent image editing model. Transform, retouch, and reimagine existing images using text… | variable (reference: $0.07) |

## Video models

| Endpoint | What it does | Price |
|---|---|---|
| [`x-ai/grok-imagine-video`](../models/x-ai/grok-imagine-video.md) | Grok Imagine Video by xAI makes a 1 to 15 second video with native audio at 480p or 720p from text, a first frame or up to 7 reference… | variable (reference: $0.4) |
| [`x-ai/grok-imagine-video-1.5`](../models/x-ai/grok-imagine-video-1.5.md) | Grok Imagine Video 1.5 by xAI makes a 1 to 15 second video with native audio, up to 1080p, from text, a first and last frame, or up to 14… | variable (reference: $0.64) |
| [`x-ai/grok-imagine-video-1.5-lite`](../models/x-ai/grok-imagine-video-1.5-lite.md) | Grok Imagine Video 1.5 Lite by xAI makes a 1 to 15 second video with native audio, up to 1080p, from text or a first frame, from $0.02 per… | variable (reference: $0.16) |
| [`x-ai/grok-imagine-video/1.5/image-to-video`](../models/x-ai/grok-imagine-video/1.5/image-to-video.md) | Grok Imagine Video 1.5 is xAI's image-to-video AI model. Bring static images to life with fluid animation, consistent character motion,… | variable (reference: $0.85) |
| [`x-ai/grok-imagine-video/1.5/lite/image-to-video`](../models/x-ai/grok-imagine-video/1.5/lite/image-to-video.md) | Grok Imagine Video 1.5 Lite, the low-cost tier of xAI's video model, animates an image into a 1-15 second video with native audio. | variable (reference: $0.19) |
| [`x-ai/grok-imagine-video/1.5/lite/text-to-video`](../models/x-ai/grok-imagine-video/1.5/lite/text-to-video.md) | Grok Imagine Video 1.5 Lite, the low-cost tier of xAI's video model, turns a text prompt into a 1-15 second video with native audio. | variable (reference: $0.18) |
| [`x-ai/grok-imagine-video/1.5/reference-to-video`](../models/x-ai/grok-imagine-video/1.5/reference-to-video.md) | Grok Imagine Video 1.5 is xAI's image-to-video AI model. Bring static images to life with fluid animation, consistent character motion,… | variable (reference: $1.13) |
| [`x-ai/grok-imagine-video/1.5/text-to-video`](../models/x-ai/grok-imagine-video/1.5/text-to-video.md) | Grok Imagine Video 1.5 by xAI - generate cinematic videos from text descriptions with AI. Create high-quality video content with natural… | variable (reference: $0.84) |
| [`x-ai/grok-imagine-video/image-to-video`](../models/x-ai/grok-imagine-video/image-to-video.md) | Grok Imagine Video is xAI's image-to-video AI model. Bring static images to life with fluid animation, consistent character motion, and… | variable (reference: $0.422) |
| [`x-ai/grok-imagine-video/reference-to-video`](../models/x-ai/grok-imagine-video/reference-to-video.md) | Grok Imagine Video is xAI's image-to-video AI model. Bring static images to life with fluid animation, consistent character motion, and… | variable (reference: $0.562) |
| [`x-ai/grok-imagine-video/text-to-video`](../models/x-ai/grok-imagine-video/text-to-video.md) | Grok Imagine Video by xAI - generate cinematic videos from text descriptions with AI. Create high-quality video content with natural… | variable (reference: $0.42) |
| [`x-ai/grok-imagine-video/video-edit`](../models/x-ai/grok-imagine-video/video-edit.md) | Grok Imagine Video Edit is xAI's video-to-video AI model. Transform, enhance, and edit video content using text prompts - from style… | variable (reference: $0.4) |
| [`x-ai/grok-imagine-video/video-extend`](../models/x-ai/grok-imagine-video/video-extend.md) | Grok Imagine Video Extend is xAI's video-to-video AI model. Transform, enhance, and edit video content using text prompts - from style… | variable (reference: $0.5) |

## Audio models

| Endpoint | What it does | Price |
|---|---|---|
| [`x-ai/grok-tts`](../models/x-ai/grok-tts.md) | Grok Tts by xAI - convert text to natural-sounding speech with AI. Supports multiple voices, languages, emotions, and speaking styles for… | $0.015 per run in this example (actual price may vary) |
| [`x-ai/grok-voice`](../models/x-ai/grok-voice.md) | Grok Voice listens to a recording of a user's speech and replies as a Grok voice agent with spoken audio and its transcript. Optional… | variable (reference: $0.04) |

## Quick start

[Preview `x-ai/consumer-plans` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=x-ai%2Fconsumer-plans) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/consumer-plans"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
