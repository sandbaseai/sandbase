# Microsoft models API: 12 endpoints with pricing and code examples

Call 12 Microsoft models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`microsoft/mai-image-2.5-pro/edit`](../models/microsoft/mai-image-2.5-pro/edit.md) | Mai Image 2.5 Pro Edit by Microsoft - AI-powered image editing, style transfer, and transformation. Edit photos with natural language… | from $0.29 per run, depending on parameters |
| [`microsoft/mai-image-2.5/edit`](../models/microsoft/mai-image-2.5/edit.md) | Mai Image 2.5 Edit by Microsoft - AI-powered image editing, style transfer, and transformation. Edit photos with natural language… | $0.05 per call |
| [`microsoft/mai-image-2.7`](../models/microsoft/mai-image-2.7.md) | MAI Image 2.7 by Microsoft turns a text prompt into a high-quality image, with optional transparent background. | from $0.07 per run, depending on parameters |
| [`microsoft/mai-image-2.7-flash`](../models/microsoft/mai-image-2.7-flash.md) | MAI Image 2.7 Flash by Microsoft turns a text prompt into a high-quality image, with optional transparent background. | from $0.025 per run, depending on parameters |
| [`microsoft/mai-image-2.7-flash/edit`](../models/microsoft/mai-image-2.7-flash/edit.md) | MAI Image 2.7 Flash Edit by Microsoft edits images from a text instruction, combining up to five reference images. | from $0.0129 per run, depending on parameters |
| [`microsoft/mai-image-2.7/edit`](../models/microsoft/mai-image-2.7/edit.md) | MAI Image 2.7 Edit by Microsoft edits images from a text instruction, combining up to five reference images. | from $0.0435 per run, depending on parameters |
| [`microsoft/mai-transcribe-2.5`](../models/microsoft/mai-transcribe-2.5.md) | MAI Transcribe 2.5 is Microsoft's multilingual speech-to-text model. It transcribes audio in 65 languages with automatic language… | about $0.001667 per call |
| [`microsoft/mai-voice-2.1/flash/text-to-speech`](../models/microsoft/mai-voice-2.1/flash/text-to-speech.md) | MAI Voice 2.1 Flash by Microsoft is a low-latency text-to-speech model for voice agents and real-time apps, with 97 prebuilt voices and 33… | from $0.015 per run, depending on parameters |
| [`microsoft/mai-voice-2.1/text-to-speech`](../models/microsoft/mai-voice-2.1/text-to-speech.md) | MAI Voice 2.1 by Microsoft converts text into expressive, natural speech for long-form content such as narration and audiobooks, with 97… | from $0.022 per run, depending on parameters |
| [`microsoft/vibevoice`](../models/microsoft/vibevoice.md) | VibeVoice 1.5B by Microsoft generates long-form, expressive speech with up to four speakers in one conversation, using preset voices or… | about $0.04 per call |
| [`microsoft/vibevoice/0.5b`](../models/microsoft/vibevoice/0.5b.md) | VibeVoice 0.5B by Microsoft is a fast single-speaker text-to-speech model that reads long passages with one of six preset voices. | about $0.02 per call |
| [`microsoft/vibevoice/7b`](../models/microsoft/vibevoice/7b.md) | VibeVoice 7B by Microsoft generates long-form, expressive speech with up to four speakers in one conversation, using preset voices or… | about $0.04 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "microsoft/mai-image-2.5-pro/edit", "prompt": "Turn this into a clean, futuristic product shot with soft studio lighting.", "image": "https://storage.googleapis.com/falserverless/example_inputs/nano-banana-edit-input.png"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
