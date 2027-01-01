# Microsoft models on SandBase · Pricing and examples

Choose a category, then open an ID for pricing, inputs and code examples.

- [Image models (6)](#image-models)
- [Audio models (6)](#audio-models)
- [Quick start](#quick-start)

## Image models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`microsoft/mai-image-2.5-pro/edit`](../models/microsoft/mai-image-2.5-pro/edit.md) | Mai Image 2.5 Pro Edit by Microsoft - AI-powered image editing, style transfer, and transformation. Edit photos with natural language… | [$0.29 per run](https://sandbaseai.github.io/cli/?model=microsoft%2Fmai-image-2.5-pro%2Fedit#inspect) |
| [`microsoft/mai-image-2.5/edit`](../models/microsoft/mai-image-2.5/edit.md) | Mai Image 2.5 Edit by Microsoft - AI-powered image editing, style transfer, and transformation. Edit photos with natural language… | [$0.05 per call](https://sandbaseai.github.io/cli/?model=microsoft%2Fmai-image-2.5%2Fedit#inspect) |
| [`microsoft/mai-image-2.7`](../models/microsoft/mai-image-2.7.md) | MAI Image 2.7 by Microsoft turns a text prompt into a high-quality image, with optional transparent background. | [$0.07 per run](https://sandbaseai.github.io/cli/?model=microsoft%2Fmai-image-2.7#inspect) |
| [`microsoft/mai-image-2.7-flash`](../models/microsoft/mai-image-2.7-flash.md) | MAI Image 2.7 Flash by Microsoft turns a text prompt into a high-quality image, with optional transparent background. | [$0.025 per run](https://sandbaseai.github.io/cli/?model=microsoft%2Fmai-image-2.7-flash#inspect) |
| [`microsoft/mai-image-2.7-flash/edit`](../models/microsoft/mai-image-2.7-flash/edit.md) | MAI Image 2.7 Flash Edit by Microsoft edits images from a text instruction, combining up to five reference images. | [$0.0129 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=microsoft%2Fmai-image-2.7-flash%2Fedit#inspect) |
| [`microsoft/mai-image-2.7/edit`](../models/microsoft/mai-image-2.7/edit.md) | MAI Image 2.7 Edit by Microsoft edits images from a text instruction, combining up to five reference images. | [$0.0435 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=microsoft%2Fmai-image-2.7%2Fedit#inspect) |

## Audio models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`microsoft/mai-transcribe-2.5`](../models/microsoft/mai-transcribe-2.5.md) | MAI Transcribe 2.5 is Microsoft's multilingual speech-to-text model. It transcribes audio in 65 languages with automatic language… | [variable (reference: $0.001667)](https://sandbaseai.github.io/cli/?model=microsoft%2Fmai-transcribe-2.5#inspect) |
| [`microsoft/mai-voice-2.1/flash/text-to-speech`](../models/microsoft/mai-voice-2.1/flash/text-to-speech.md) | MAI Voice 2.1 Flash by Microsoft is a low-latency text-to-speech model for voice agents and real-time apps, with 97 prebuilt voices and 33… | [$0.015 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=microsoft%2Fmai-voice-2.1%2Fflash%2Ftext-to-speech#inspect) |
| [`microsoft/mai-voice-2.1/text-to-speech`](../models/microsoft/mai-voice-2.1/text-to-speech.md) | MAI Voice 2.1 by Microsoft converts text into expressive, natural speech for long-form content such as narration and audiobooks, with 97… | [$0.022 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=microsoft%2Fmai-voice-2.1%2Ftext-to-speech#inspect) |
| [`microsoft/vibevoice`](../models/microsoft/vibevoice.md) | VibeVoice 1.5B by Microsoft generates long-form, expressive speech with up to four speakers in one conversation, using preset voices or… | [variable (reference: $0.04)](https://sandbaseai.github.io/cli/?model=microsoft%2Fvibevoice#inspect) |
| [`microsoft/vibevoice/0.5b`](../models/microsoft/vibevoice/0.5b.md) | VibeVoice 0.5B by Microsoft is a fast single-speaker text-to-speech model that reads long passages with one of six preset voices. | [variable (reference: $0.02)](https://sandbaseai.github.io/cli/?model=microsoft%2Fvibevoice%2F0.5b#inspect) |
| [`microsoft/vibevoice/7b`](../models/microsoft/vibevoice/7b.md) | VibeVoice 7B by Microsoft generates long-form, expressive speech with up to four speakers in one conversation, using preset voices or… | [variable (reference: $0.04)](https://sandbaseai.github.io/cli/?model=microsoft%2Fvibevoice%2F7b#inspect) |

## Quick start

[Preview `microsoft/mai-image-2.5-pro/edit` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=microsoft%2Fmai-image-2.5-pro%2Fedit) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "microsoft/mai-image-2.5-pro/edit", "prompt": "Turn this into a clean, futuristic product shot with soft studio lighting.", "image": "https://storage.googleapis.com/falserverless/example_inputs/nano-banana-edit-input.png"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
