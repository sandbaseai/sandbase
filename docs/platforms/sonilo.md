# Sonilo models on SandBase · Pricing and examples

Choose a category, then open an ID for pricing, inputs and code examples.

- [Audio models (4)](#audio-models)
- [Video models (2)](#video-models)
- [Quick start](#quick-start)

## Audio models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sonilo/1.1/text-to-music`](../models/sonilo/1.1/text-to-music.md) | Sonilo 1.1 Text to Music generates an instrumental music track up to 10 minutes long from a text description of style, mood, and… | [$0.0025–$1.5 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=sonilo%2F1.1%2Ftext-to-music#inspect) |
| [`sonilo/1.1/text-to-sound-effects`](../models/sonilo/1.1/text-to-sound-effects.md) | Sonilo 1.1 Text to Sound Effects generates a sound effect or ambience from 0.5 to 180 seconds long from a text description, in AAC, MP3,… | [$0.0018–$0.324 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=sonilo%2F1.1%2Ftext-to-sound-effects#inspect) |
| [`sonilo/1.1/video-to-music`](../models/sonilo/1.1/video-to-music.md) | Sonilo 1.1 Video to Music scores a video with a matching music track that follows its pacing and scene changes, optionally steered by a… | [variable (reference: $0.27)](https://sandbaseai.github.io/cli/?model=sonilo%2F1.1%2Fvideo-to-music#inspect) |
| [`sonilo/1.1/video-to-sound-effects`](../models/sonilo/1.1/video-to-sound-effects.md) | Sonilo 1.1 Video to Sound Effects generates synchronized sound effects and foley that match the length of a video, scene by scene or from… | [variable (reference: $0.27)](https://sandbaseai.github.io/cli/?model=sonilo%2F1.1%2Fvideo-to-sound-effects#inspect) |

## Video models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sonilo/1.1/video-to-video-music`](../models/sonilo/1.1/video-to-video-music.md) | Sonilo 1.1 Video to Video Music scores a video with a matching music track and returns the video with the new soundtrack, optionally… | [variable (reference: $0.27)](https://sandbaseai.github.io/cli/?model=sonilo%2F1.1%2Fvideo-to-video-music#inspect) |
| [`sonilo/1.1/video-to-video-sound-effects`](../models/sonilo/1.1/video-to-video-sound-effects.md) | Sonilo 1.1 Video to Video Sound Effects adds synchronized sound effects and foley to a video and returns the video with the new sound,… | [variable (reference: $0.27)](https://sandbaseai.github.io/cli/?model=sonilo%2F1.1%2Fvideo-to-video-sound-effects#inspect) |

## Quick start

[Preview `sonilo/1.1/text-to-music` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sonilo%2F1.1%2Ftext-to-music) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sonilo/1.1/text-to-music", "duration": 30, "prompt": "A blend of R&B warmth, soul depth, neo-soul texture, gospel spirit, pop clarity, and jazz sophistication."}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
