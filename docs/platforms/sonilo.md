# Sonilo models API: 4 endpoints with pricing and code examples

Call 4 Sonilo models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`sonilo/1.1/text-to-music`](../models/sonilo/1.1/text-to-music.md) | Sonilo 1.1 Text to Music generates an instrumental music track up to 10 minutes long from a text description of style, mood, and… | from $0.0025 to $1.5 per run, depending on parameters |
| [`sonilo/1.1/text-to-sound-effects`](../models/sonilo/1.1/text-to-sound-effects.md) | Sonilo 1.1 Text to Sound Effects generates a sound effect or ambience from 0.5 to 180 seconds long from a text description, in AAC, MP3,… | from $0.0018 to $0.324 per run, depending on parameters |
| [`sonilo/1.1/video-to-music`](../models/sonilo/1.1/video-to-music.md) | Sonilo 1.1 Video to Music scores a video with a matching music track that follows its pacing and scene changes, optionally steered by a… | about $0.27 per call |
| [`sonilo/1.1/video-to-sound-effects`](../models/sonilo/1.1/video-to-sound-effects.md) | Sonilo 1.1 Video to Sound Effects generates synchronized sound effects and foley that match the length of a video, scene by scene or from… | about $0.27 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sonilo/1.1/text-to-music", "duration": 30, "prompt": "A blend of R&B warmth, soul depth, neo-soul texture, gospel spirit, pop clarity, and jazz sophistication."}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
