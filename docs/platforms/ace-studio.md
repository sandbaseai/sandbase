# ACE Studio models API: 5 endpoints with pricing and code examples

Call 5 ACE Studio models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ace/ace-step`](../models/ace/ace-step.md) | ACE-Step generates a complete song up to 4 minutes from genre tags and optional lyrics, with vocals or as an instrumental. | [$0.001–$0.048 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=ace%2Face-step#inspect) |
| [`ace/ace-step/audio-inpaint`](../models/ace/ace-step/audio-inpaint.md) | ACE-Step Audio Inpaint regenerates a chosen time range inside an existing song from genre tags and lyrics, keeping the surrounding audio… | [variable (reference: $0.012)](https://sandbaseai.github.io/cli/?model=ace%2Face-step%2Faudio-inpaint#inspect) |
| [`ace/ace-step/audio-outpaint`](../models/ace/ace-step/audio-outpaint.md) | ACE-Step Audio Outpaint extends an existing song before its start, after its end, or both, generating up to 107 seconds on each side from… | [variable (reference: $0.018)](https://sandbaseai.github.io/cli/?model=ace%2Face-step%2Faudio-outpaint#inspect) |
| [`ace/ace-step/audio-to-audio`](../models/ace/ace-step/audio-to-audio.md) | ACE-Step Audio to Audio remixes an existing song with new genre tags, or rewrites only its lyrics while keeping the music, guided by the… | [variable (reference: $0.012)](https://sandbaseai.github.io/cli/?model=ace%2Face-step%2Faudio-to-audio#inspect) |
| [`ace/ace-step/prompt-to-audio`](../models/ace/ace-step/prompt-to-audio.md) | ACE-Step Prompt to Audio turns a plain-language music brief into a complete song up to 4 minutes, writing the genre tags and lyrics for… | [$0.001–$0.048 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=ace%2Face-step%2Fprompt-to-audio#inspect) |

## Quick start

[Preview `ace/ace-step` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ace%2Face-step) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ace/ace-step", "tags": "lofi, hiphop, drum and bass, trap, chill"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
