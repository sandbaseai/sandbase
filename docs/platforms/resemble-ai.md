# Resemble AI models API: 5 endpoints with pricing and code examples

Call 5 Resemble AI models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`resemble-ai/chatterbox-hd/speech-to-speech`](../models/resemble-ai/chatterbox-hd/speech-to-speech.md) | Chatterbox HD Speech to Speech by Resemble AI converts a speech recording into one of nine preset voices or a voice from a sample, with… | [variable (reference: $0.02)](https://sandbaseai.github.io/cli/?model=resemble-ai%2Fchatterbox-hd%2Fspeech-to-speech#inspect) |
| [`resemble-ai/chatterbox-hd/text-to-speech`](../models/resemble-ai/chatterbox-hd/text-to-speech.md) | Chatterbox HD by Resemble AI generates expressive speech from text with nine preset voices or zero-shot voice cloning, an emotion… | [$0.00296 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=resemble-ai%2Fchatterbox-hd%2Ftext-to-speech#inspect) |
| [`resemble-ai/chatterbox/speech-to-speech`](../models/resemble-ai/chatterbox/speech-to-speech.md) | Chatterbox Speech to Speech by Resemble AI converts a speech recording into another voice while keeping the words and timing, using a… | [variable (reference: $0.015)](https://sandbaseai.github.io/cli/?model=resemble-ai%2Fchatterbox%2Fspeech-to-speech#inspect) |
| [`resemble-ai/chatterbox/text-to-speech`](../models/resemble-ai/chatterbox/text-to-speech.md) | Chatterbox by Resemble AI turns English text into expressive speech, with emotive tags such as <laugh> and <sigh>, an exaggeration… | [$0.001525 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=resemble-ai%2Fchatterbox%2Ftext-to-speech#inspect) |
| [`resemble-ai/chatterbox/text-to-speech/multilingual`](../models/resemble-ai/chatterbox/text-to-speech/multilingual.md) | Chatterbox Multilingual by Resemble AI speaks short text in 23 languages with a default voice per language or a cloned voice from a… | [$0.002125 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=resemble-ai%2Fchatterbox%2Ftext-to-speech%2Fmultilingual#inspect) |

## Quick start

[Preview `resemble-ai/chatterbox-hd/speech-to-speech` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=resemble-ai%2Fchatterbox-hd%2Fspeech-to-speech) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resemble-ai/chatterbox-hd/speech-to-speech", "audio": "https://static.sandbase.ai/examples/3fa47a46-7f9e-421a-9047-e9f028f6392a/input/5fb6e6a0-e664-4125-ad8b-22226237b968.wav", "reference_audio": "https://static.sandbase.ai/examples/3fa47a46-7f9e-421a-9047-e9f028f6392a/input/0228569a-2e7e-4eed-a4eb-a1a13778b043.wav"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
