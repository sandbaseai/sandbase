# SandBase AI models on SandBase · Pricing and examples

Choose a category, then open an ID for pricing, inputs and code examples.

- [Audio models (16)](#audio-models)
- [Video models (1)](#video-models)
- [Quick start](#quick-start)

[Search SandBase AI in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22SandBase%20AI%22) · Add keywords or filter by type and price. No API key required.

## Audio models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sandbase-ai/audio-understanding`](../models/sandbase-ai/audio-understanding.md) | Analyzes an audio recording and answers a question about it in text, such as what is being discussed, who is speaking or what emotions are… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Faudio-understanding#inspect) |
| [`sandbase-ai/deepfilternet-3`](../models/sandbase-ai/deepfilternet-3.md) | DeepFilterNet 3 enhances speech recordings by removing background noise and upsampling the result to 48 kHz. It suits voice-overs,… | [variable (reference: $0.06)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fdeepfilternet-3#inspect) |
| [`sandbase-ai/f5-tts`](../models/sandbase-ai/f5-tts.md) | F5 TTS clones a voice from a reference clip and speaks new text in it, using the F5-TTS or E2-TTS flow-matching model, with optional… | [$0.0081 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Ff5-tts#inspect) |
| [`sandbase-ai/kokoro-tts`](../models/sandbase-ai/kokoro-tts.md) | Kokoro TTS American English is a lightweight, fast text-to-speech model that reads American English text with natural intonation using 20… | [$0.00232 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fkokoro-tts#inspect) |
| [`sandbase-ai/kokoro-tts/brazilian-portuguese`](../models/sandbase-ai/kokoro-tts/brazilian-portuguese.md) | Kokoro TTS Brazilian Portuguese is a lightweight, fast text-to-speech model that reads Brazilian Portuguese text with natural intonation… | [$0.00138 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fkokoro-tts%2Fbrazilian-portuguese#inspect) |
| [`sandbase-ai/kokoro-tts/british-english`](../models/sandbase-ai/kokoro-tts/british-english.md) | Kokoro TTS British English is a lightweight, fast text-to-speech model that reads British English text with natural intonation using 8… | [$0.00268 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fkokoro-tts%2Fbritish-english#inspect) |
| [`sandbase-ai/kokoro-tts/french`](../models/sandbase-ai/kokoro-tts/french.md) | Kokoro TTS French is a lightweight, fast text-to-speech model that reads French text with natural intonation using 1 preset voice and… | [$0.00158 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fkokoro-tts%2Ffrench#inspect) |
| [`sandbase-ai/kokoro-tts/hindi`](../models/sandbase-ai/kokoro-tts/hindi.md) | Kokoro TTS Hindi is a lightweight, fast text-to-speech model that reads Hindi text with natural intonation using 4 preset voices and… | [$0.00148 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fkokoro-tts%2Fhindi#inspect) |
| [`sandbase-ai/kokoro-tts/italian`](../models/sandbase-ai/kokoro-tts/italian.md) | Kokoro TTS Italian is a lightweight, fast text-to-speech model that reads Italian text with natural intonation using 2 preset voices and… | [$0.00172 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fkokoro-tts%2Fitalian#inspect) |
| [`sandbase-ai/kokoro-tts/japanese`](../models/sandbase-ai/kokoro-tts/japanese.md) | Kokoro TTS Japanese is a lightweight, fast text-to-speech model that reads Japanese text with natural intonation using 5 preset voices and… | [$0.0007 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fkokoro-tts%2Fjapanese#inspect) |
| [`sandbase-ai/kokoro-tts/mandarin-chinese`](../models/sandbase-ai/kokoro-tts/mandarin-chinese.md) | Kokoro TTS Mandarin Chinese is a lightweight, fast text-to-speech model that reads Mandarin Chinese text with natural intonation using 8… | [$0.0006 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fkokoro-tts%2Fmandarin-chinese#inspect) |
| [`sandbase-ai/kokoro-tts/spanish`](../models/sandbase-ai/kokoro-tts/spanish.md) | Kokoro TTS Spanish is a lightweight, fast text-to-speech model that reads Spanish text with natural intonation using 3 preset voices and… | [$0.00172 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fkokoro-tts%2Fspanish#inspect) |
| [`sandbase-ai/mmaudio-v2/text-to-audio`](../models/sandbase-ai/mmaudio-v2/text-to-audio.md) | MMAudio V2 generates sound effects and ambient audio from a text prompt, up to 30 seconds long. A negative prompt steers the result away… | [$0.001–$0.03 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fmmaudio-v2%2Ftext-to-audio#inspect) |
| [`sandbase-ai/speech-to-text`](../models/sandbase-ai/speech-to-text.md) | Transcribes long audio recordings with the NVIDIA Canary speech recognition model. It returns the transcript with built-in punctuation and… | [variable (reference: $0.048)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fspeech-to-text#inspect) |
| [`sandbase-ai/speech-to-text/turbo`](../models/sandbase-ai/speech-to-text/turbo.md) | A faster variant of the NVIDIA Canary speech-to-text model for long recordings. It returns the transcript with built-in punctuation and… | [variable (reference: $0.048)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fspeech-to-text%2Fturbo#inspect) |
| [`sandbase-ai/zonos-2`](../models/sandbase-ai/zonos-2.md) | Zonos 2 by Zyphra clones a voice from a short reference clip and speaks new text in that voice across many languages, with a switch… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fzonos-2#inspect) |

## Video models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sandbase-ai/video-upscaler`](../models/sandbase-ai/video-upscaler.md) | Video Upscaler by SandBase AI enlarges an input video by a scale factor from 1× to 8× (default 2×) and returns the higher-resolution clip. | [variable (reference: $0.249)](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fvideo-upscaler#inspect) |

## Quick start

[Preview `sandbase-ai/audio-understanding` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sandbase-ai%2Faudio-understanding) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/audio-understanding", "audio": "https://static.sandbase.ai/examples/e7689774-e5a2-470c-b0ef-6616c9d25d86/input/c135d046-fb4d-4a12-b396-8f852d6bd1bf.mp3", "prompt": "What is being discussed in this audio?"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
