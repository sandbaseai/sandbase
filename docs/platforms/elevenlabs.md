# ElevenLabs models API: 17 endpoints with pricing and code examples

Call 17 ElevenLabs models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`elevenlabs/audio-isolation`](../models/elevenlabs/audio-isolation.md) | ElevenLabs Audio Isolation removes background noise and music from an audio or video file and returns the clean speech track. | about $0.1 per call |
| [`elevenlabs/dubbing`](../models/elevenlabs/dubbing.md) | ElevenLabs Dubbing translates the speech in a video into another language while preserving each speaker's voice, timing, and background… | about $0.6 per call |
| [`elevenlabs/forced-alignment`](../models/elevenlabs/forced-alignment.md) | ElevenLabs Forced Alignment matches a known transcript to an audio file and returns start and end timestamps for every word and character. | about $0.22 per call |
| [`elevenlabs/multilingual-v2`](../models/elevenlabs/multilingual-v2.md) | Eleven Multilingual v2 is ElevenLabs' stable, lifelike text-to-speech model for 29 languages. Choose a voice, set stability and speaking… | from $0.2 per run, depending on parameters |
| [`elevenlabs/music`](../models/elevenlabs/music.md) | Music is ElevenLabs's AI audio generation model. Produce high-quality music tracks, sound effects, and audio landscapes from natural… | from $0.6 to $6 per run, depending on parameters |
| [`elevenlabs/music/2`](../models/elevenlabs/music/2.md) | ElevenLabs Music v2 generates studio-quality songs and instrumentals with vocals from a text prompt, up to 10 minutes long. | from $0.75 to $7.5 per run, depending on parameters |
| [`elevenlabs/music/2.5`](../models/elevenlabs/music/2.5.md) | ElevenLabs Music v2.5 generates studio-quality songs and instrumentals with vocals from a text prompt, up to 10 minutes long. | from $0.75 to $7.5 per run, depending on parameters |
| [`elevenlabs/scribe-v2`](../models/elevenlabs/scribe-v2.md) | Scribe V2 is ElevenLabs's speech recognition model. Transcribe audio content with industry-leading accuracy across multiple languages and… | about $0.008 per call |
| [`elevenlabs/sound-effects-v2`](../models/elevenlabs/sound-effects-v2.md) | Sound Effects V2 by ElevenLabs - generate music, sound effects, and audio from text descriptions with AI. Create original compositions,… | from $0.001 to $0.044 per run, depending on parameters |
| [`elevenlabs/sound-effects-v3`](../models/elevenlabs/sound-effects-v3.md) | ElevenLabs Sound Effects v3 generates sound effects and ambiences from a text description, 0.5 to 30 seconds long, with optional seamless… | about $0.01 per call |
| [`elevenlabs/speech-to-text`](../models/elevenlabs/speech-to-text.md) | ElevenLabs Speech to Text (Scribe v1) transcribes audio with word timestamps, speaker labels, and tags for non-speech events such as… | about $0.03 per call |
| [`elevenlabs/text-to-dialogue`](../models/elevenlabs/text-to-dialogue.md) | ElevenLabs Text to Dialogue uses Eleven v3 to turn a list of lines into a multi-speaker conversation, with a separate voice for each line… | about $0.2 per call |
| [`elevenlabs/turbo-v2.5`](../models/elevenlabs/turbo-v2.5.md) | Turbo V2.5 by ElevenLabs - convert text to natural-sounding speech with AI. Supports multiple voices, languages, emotions, and speaking… | from $0.1 per run, depending on parameters |
| [`elevenlabs/v3`](../models/elevenlabs/v3.md) | Eleven v3 is ElevenLabs' expressive multilingual text-to-speech model. It follows inline audio tags such as [whispers] or [laughs] to… | from $0.2 per run, depending on parameters |
| [`elevenlabs/v4`](../models/elevenlabs/v4.md) | Eleven v4 is ElevenLabs' most expressive text-to-speech model, with natural pacing, emotion and multilingual delivery. | from $0.08 per run, depending on parameters |
| [`elevenlabs/v4-turbo`](../models/elevenlabs/v4-turbo.md) | Eleven v4 Turbo is the low-latency tier of ElevenLabs' v4 text-to-speech generation, for real-time and high-volume narration. | from $0.04 per run, depending on parameters |
| [`elevenlabs/voice-changer`](../models/elevenlabs/voice-changer.md) | ElevenLabs Voice Changer re-voices a recording with a different voice while keeping the original timing, emotion, and delivery. | about $0.3 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "elevenlabs/audio-isolation", "audio": "https://static.sandbase.ai/examples/e03ada18-3573-498d-99e6-5d385eced84d/input/64b96f9b-a580-4e8d-ab04-63fa843f2d89.mp3"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
