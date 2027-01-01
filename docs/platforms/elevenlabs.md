# ElevenLabs models and data APIs on SandBase · Pricing and examples

17 models · 12 data APIs

Choose a category, then open an ID for pricing, inputs and code examples.

- [Audio models (16)](#audio-models)
- [Video models (1)](#video-models)
- [Data APIs (12)](#data-apis)
- [Quick start](#quick-start)

[Search ElevenLabs in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22ElevenLabs%22) · Add keywords or filter by type and price. No API key required.

## Audio models

| Endpoint | What it does | Price |
|---|---|---|
| [`elevenlabs/audio-isolation`](../models/elevenlabs/audio-isolation.md) | ElevenLabs Audio Isolation removes background noise and music from an audio or video file and returns the clean speech track. | variable (reference: $0.1) |
| [`elevenlabs/forced-alignment`](../models/elevenlabs/forced-alignment.md) | ElevenLabs Forced Alignment matches a known transcript to an audio file and returns start and end timestamps for every word and character. | variable (reference: $0.22) |
| [`elevenlabs/multilingual-v2`](../models/elevenlabs/multilingual-v2.md) | Eleven Multilingual v2 is ElevenLabs' stable, lifelike text-to-speech model for 29 languages. Choose a voice, set stability and speaking… | $0.2 per run in this example (actual price may vary) |
| [`elevenlabs/music`](../models/elevenlabs/music.md) | Music is ElevenLabs's AI audio generation model. Produce high-quality music tracks, sound effects, and audio landscapes from natural… | $0.6–$6 per run in these examples (actual price may fall outside this range) |
| [`elevenlabs/music/2`](../models/elevenlabs/music/2.md) | ElevenLabs Music v2 generates studio-quality songs and instrumentals with vocals from a text prompt, up to 10 minutes long. | $0.75–$7.5 per run in these examples (actual price may fall outside this range) |
| [`elevenlabs/music/2.5`](../models/elevenlabs/music/2.5.md) | ElevenLabs Music v2.5 generates studio-quality songs and instrumentals with vocals from a text prompt, up to 10 minutes long. | $0.75–$7.5 per run in these examples (actual price may fall outside this range) |
| [`elevenlabs/scribe-v2`](../models/elevenlabs/scribe-v2.md) | Scribe V2 is ElevenLabs's speech recognition model. Transcribe audio content with industry-leading accuracy across multiple languages and… | variable (reference: $0.008) |
| [`elevenlabs/sound-effects-v2`](../models/elevenlabs/sound-effects-v2.md) | Sound Effects V2 by ElevenLabs - generate music, sound effects, and audio from text descriptions with AI. Create original compositions,… | $0.001–$0.044 per run in these examples (actual price may fall outside this range) |
| [`elevenlabs/sound-effects-v3`](../models/elevenlabs/sound-effects-v3.md) | ElevenLabs Sound Effects v3 generates sound effects and ambiences from a text description, 0.5 to 30 seconds long, with optional seamless… | variable (reference: $0.01) |
| [`elevenlabs/speech-to-text`](../models/elevenlabs/speech-to-text.md) | ElevenLabs Speech to Text (Scribe v1) transcribes audio with word timestamps, speaker labels, and tags for non-speech events such as… | variable (reference: $0.03) |
| [`elevenlabs/text-to-dialogue`](../models/elevenlabs/text-to-dialogue.md) | ElevenLabs Text to Dialogue uses Eleven v3 to turn a list of lines into a multi-speaker conversation, with a separate voice for each line… | variable (reference: $0.2) |
| [`elevenlabs/turbo-v2.5`](../models/elevenlabs/turbo-v2.5.md) | Turbo V2.5 by ElevenLabs - convert text to natural-sounding speech with AI. Supports multiple voices, languages, emotions, and speaking… | $0.1 per run in this example (actual price may vary) |
| [`elevenlabs/v3`](../models/elevenlabs/v3.md) | Eleven v3 is ElevenLabs' expressive multilingual text-to-speech model. It follows inline audio tags such as [whispers] or [laughs] to… | $0.2 per run in this example (actual price may vary) |
| [`elevenlabs/v4`](../models/elevenlabs/v4.md) | Eleven v4 is ElevenLabs' most expressive text-to-speech model, with natural pacing, emotion and multilingual delivery. | $0.08 per run in this example (actual price may vary) |
| [`elevenlabs/v4-turbo`](../models/elevenlabs/v4-turbo.md) | Eleven v4 Turbo is the low-latency tier of ElevenLabs' v4 text-to-speech generation, for real-time and high-volume narration. | $0.04 per run in this example (actual price may vary) |
| [`elevenlabs/voice-changer`](../models/elevenlabs/voice-changer.md) | ElevenLabs Voice Changer re-voices a recording with a different voice while keeping the original timing, emotion, and delivery. | variable (reference: $0.3) |

## Video models

| Endpoint | What it does | Price |
|---|---|---|
| [`elevenlabs/dubbing`](../models/elevenlabs/dubbing.md) | ElevenLabs Dubbing translates the speech in a video into another language while preserving each speaker's voice, timing, and background… | variable (reference: $0.6) |

## Data APIs

| Endpoint | What it does | Price |
|---|---|---|
| [`elevenlabs/get-api-endpoint`](../models/elevenlabs/get-api-endpoint.md) | Get parameter schemas, request body examples, responses, and server URLs for ElevenLabs endpoints using an endpoint documentation path or… | variable (reference: $0.01) |
| [`elevenlabs/get-blog-post`](../models/elevenlabs/get-blog-post.md) | Get ElevenLabs blog post content and structured metadata in Markdown by submitting an article slug or full URL, with optional character… | variable (reference: $0.01) |
| [`elevenlabs/get-help-article`](../models/elevenlabs/get-help-article.md) | Get Markdown content, category details, and character counts for ElevenLabs Help Center articles by article ID or URL, with an optional… | variable (reference: $0.01) |
| [`elevenlabs/get-model`](../models/elevenlabs/get-model.md) | Look up supported languages, character limits, operational status, and documentation for an ElevenLabs model using its model ID and… | variable (reference: $0.01) |
| [`elevenlabs/get-page`](../models/elevenlabs/get-page.md) | To read official guidance such as the models overview, latency tips, streaming or agent setup, ideally one section at a time. | variable (reference: $0.01) |
| [`elevenlabs/get-pricing`](../models/elevenlabs/get-pricing.md) | To answer what an ElevenLabs plan costs, how many credits or agent minutes it includes, annual pricing, or the per-character and… | variable (reference: $0.01) |
| [`elevenlabs/list-blog-posts`](../models/elevenlabs/list-blog-posts.md) | To see recent ElevenLabs announcements, launches and guides, then read one with get_blog_post. | variable (reference: $0.01) |
| [`elevenlabs/list-changelog`](../models/elevenlabs/list-changelog.md) | List ElevenLabs changelog entries with publication dates and Markdown text. Filter changes by text query and release date using q, since,… | variable (reference: $0.01) |
| [`elevenlabs/list-models`](../models/elevenlabs/list-models.md) | List ElevenLabs models with IDs, language support, character limits, and latency metrics. Filter the catalog by keyword query or… | variable (reference: $0.01) |
| [`elevenlabs/list-pages`](../models/elevenlabs/list-pages.md) | List ElevenLabs developer documentation pages and API reference links. Filter entries by keyword query and section with limit and offset… | variable (reference: $0.01) |
| [`elevenlabs/search-docs`](../models/elevenlabs/search-docs.md) | Search ElevenLabs developer documentation, guides, and API endpoints by keyword query. Filter by section to retrieve relevant page titles,… | variable (reference: $0.01) |
| [`elevenlabs/search-help-articles`](../models/elevenlabs/search-help-articles.md) | To find ElevenLabs support answers about billing, credits, plans, accounts, languages, voices, Studio and product behavior; read one in… | variable (reference: $0.01) |

## Quick start

[Preview `elevenlabs/audio-isolation` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=elevenlabs%2Faudio-isolation) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "elevenlabs/audio-isolation", "audio": "https://static.sandbase.ai/examples/e03ada18-3573-498d-99e6-5d385eced84d/input/64b96f9b-a580-4e8d-ab04-63fa843f2d89.mp3"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
