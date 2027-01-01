# Stability AI models API: 26 endpoints with pricing and code examples

Call 26 Stability AI models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Stability AI in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Stability%20AI%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price |
|---|---|---|
| [`stability-ai/stable-audio/2.5/audio-to-audio`](../models/stability-ai/stable-audio/2.5/audio-to-audio.md) | Stable Audio 2.5 Audio to Audio by Stability AI transforms an existing clip into new music or sound guided by a text prompt, with a… | $0.2 per call |
| [`stability-ai/stable-audio/2.5/inpaint`](../models/stability-ai/stable-audio/2.5/inpaint.md) | Stable Audio 2.5 Inpaint by Stability AI regenerates a chosen time range of an existing clip from a text prompt and keeps the rest,… | $0.2 per call |
| [`stability-ai/stable-audio/2.5/text-to-audio`](../models/stability-ai/stable-audio/2.5/text-to-audio.md) | Stable Audio 2.5 by Stability AI generates music, ambience and sound effects up to 190 seconds from a text prompt. | $0.2 per call |
| [`stability-ai/stable-audio/3/medium/audio-inpainting`](../models/stability-ai/stable-audio/3/medium/audio-inpainting.md) | Stable Audio 3 Medium by Stability AI regenerates a chosen time range inside an existing clip from a text prompt and leaves the rest… | $0.0442 per call |
| [`stability-ai/stable-audio/3/medium/audio-outpainting`](../models/stability-ai/stable-audio/3/medium/audio-outpainting.md) | Stable Audio 3 Medium by Stability AI extends an existing clip with new audio before or after it, guided by a text prompt. | $0.0446 per call |
| [`stability-ai/stable-audio/3/medium/audio-to-audio`](../models/stability-ai/stable-audio/3/medium/audio-to-audio.md) | Stable Audio 3 Medium by Stability AI transforms an existing clip into new music, ambience and sound design guided by a text prompt, with… | $0.0417 per call |
| [`stability-ai/stable-audio/3/medium/base/audio-inpainting`](../models/stability-ai/stable-audio/3/medium/base/audio-inpainting.md) | Stable Audio 3 Medium Base by Stability AI regenerates a chosen time range inside an existing clip from a text prompt and leaves the rest… | $0.0537 per call |
| [`stability-ai/stable-audio/3/medium/base/audio-outpainting`](../models/stability-ai/stable-audio/3/medium/base/audio-outpainting.md) | Stable Audio 3 Medium Base by Stability AI extends an existing clip with new audio before or after it, guided by a text prompt. It runs… | $0.0554 per call |
| [`stability-ai/stable-audio/3/medium/base/audio-to-audio`](../models/stability-ai/stable-audio/3/medium/base/audio-to-audio.md) | Stable Audio 3 Medium Base by Stability AI transforms an existing clip into new music, ambience and sound design guided by a text prompt,… | $0.0523 per call |
| [`stability-ai/stable-audio/3/medium/base/text-to-audio`](../models/stability-ai/stable-audio/3/medium/base/text-to-audio.md) | Stable Audio 3 Medium Base by Stability AI generates music, ambience and sound design up to about 6 minutes from a text prompt. It runs… | $0.0479 per call |
| [`stability-ai/stable-audio/3/small/music/audio-inpainting`](../models/stability-ai/stable-audio/3/small/music/audio-inpainting.md) | Stable Audio 3 Small Music by Stability AI regenerates a chosen time range inside an existing clip from a text prompt and leaves the rest… | $0.026 per call |
| [`stability-ai/stable-audio/3/small/music/audio-outpainting`](../models/stability-ai/stable-audio/3/small/music/audio-outpainting.md) | Stable Audio 3 Small Music by Stability AI extends an existing clip with new audio before or after it, guided by a text prompt. | $0.0265 per call |
| [`stability-ai/stable-audio/3/small/music/audio-to-audio`](../models/stability-ai/stable-audio/3/small/music/audio-to-audio.md) | Stable Audio 3 Small Music by Stability AI transforms an existing clip into new music guided by a text prompt, with an adjustable noise… | $0.0248 per call |
| [`stability-ai/stable-audio/3/small/music/base/audio-inpainting`](../models/stability-ai/stable-audio/3/small/music/base/audio-inpainting.md) | Stable Audio 3 Small Music Base by Stability AI regenerates a chosen time range inside an existing clip from a text prompt and leaves the… | $0.0333 per call |
| [`stability-ai/stable-audio/3/small/music/base/audio-outpainting`](../models/stability-ai/stable-audio/3/small/music/base/audio-outpainting.md) | Stable Audio 3 Small Music Base by Stability AI extends an existing clip with new audio before or after it, guided by a text prompt. It… | $0.0339 per call |
| [`stability-ai/stable-audio/3/small/music/base/audio-to-audio`](../models/stability-ai/stable-audio/3/small/music/base/audio-to-audio.md) | Stable Audio 3 Small Music Base by Stability AI transforms an existing clip into new music guided by a text prompt, with an adjustable… | $0.032 per call |
| [`stability-ai/stable-audio/3/small/music/base/text-to-audio`](../models/stability-ai/stable-audio/3/small/music/base/text-to-audio.md) | Stable Audio 3 Small Music Base by Stability AI generates music up to 2 minutes from a text prompt. It runs the non-distilled base… | $0.0281 per call |
| [`stability-ai/stable-audio/3/small/sfx/audio-inpainting`](../models/stability-ai/stable-audio/3/small/sfx/audio-inpainting.md) | Stable Audio 3 Small SFX by Stability AI regenerates a chosen time range inside an existing clip from a text prompt and leaves the rest… | $0.0259 per call |
| [`stability-ai/stable-audio/3/small/sfx/audio-outpainting`](../models/stability-ai/stable-audio/3/small/sfx/audio-outpainting.md) | Stable Audio 3 Small SFX by Stability AI extends an existing clip with new audio before or after it, guided by a text prompt. | $0.0271 per call |
| [`stability-ai/stable-audio/3/small/sfx/audio-to-audio`](../models/stability-ai/stable-audio/3/small/sfx/audio-to-audio.md) | Stable Audio 3 Small SFX by Stability AI transforms an existing clip into new sound effects and short sound design guided by a text… | $0.024 per call |
| [`stability-ai/stable-audio/3/small/sfx/base/audio-inpainting`](../models/stability-ai/stable-audio/3/small/sfx/base/audio-inpainting.md) | Stable Audio 3 Small SFX Base by Stability AI regenerates a chosen time range inside an existing clip from a text prompt and leaves the… | $0.0331 per call |
| [`stability-ai/stable-audio/3/small/sfx/base/audio-outpainting`](../models/stability-ai/stable-audio/3/small/sfx/base/audio-outpainting.md) | Stable Audio 3 Small SFX Base by Stability AI extends an existing clip with new audio before or after it, guided by a text prompt. It runs… | $0.0337 per call |
| [`stability-ai/stable-audio/3/small/sfx/base/audio-to-audio`](../models/stability-ai/stable-audio/3/small/sfx/base/audio-to-audio.md) | Stable Audio 3 Small SFX Base by Stability AI transforms an existing clip into new sound effects and short sound design guided by a text… | $0.0315 per call |
| [`stability-ai/stable-audio/3/small/sfx/base/text-to-audio`](../models/stability-ai/stable-audio/3/small/sfx/base/text-to-audio.md) | Stable Audio 3 Small SFX Base by Stability AI generates sound effects and short sound design up to 2 minutes from a text prompt. It runs… | $0.0283 per call |
| [`stability-ai/stable-audio/3/small/sfx/text-to-audio`](../models/stability-ai/stable-audio/3/small/sfx/text-to-audio.md) | Stable Audio 3 Small SFX by Stability AI generates sound effects and short sound design up to 2 minutes from a text prompt. | $0.0206 per call |
| [`stability-ai/stable-audio/open`](../models/stability-ai/stable-audio/open.md) | Stable Audio Open by Stability AI is an open-weight model that generates short music loops, drum beats and sound effects up to 47 seconds… | $0.02 per call |

## Quick start

[Preview `stability-ai/stable-audio/2.5/audio-to-audio` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=stability-ai%2Fstable-audio%2F2.5%2Faudio-to-audio) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stability-ai/stable-audio/2.5/audio-to-audio", "audio": "https://static.sandbase.ai/examples/8941ef1e-5a34-4335-ac57-282ce1d36048/input/772c1c3b-ee37-48ce-b0fa-ffba0f0f108f.wav", "duration": 45, "prompt": "Post rock, guitars, bass, strings, euphoric, up-lifting, moody, flowing, raw, epic"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
