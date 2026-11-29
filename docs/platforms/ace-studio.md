# ACE Studio models API: 5 endpoints with pricing and code examples

Call 5 ACE Studio models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`ace/ace-step`](../models/ace/ace-step.md) | ACE-Step generates a complete song up to 4 minutes from genre tags and optional lyrics, with vocals or as an instrumental. | from $0.001 to $0.048 per run, depending on parameters |
| [`ace/ace-step/audio-inpaint`](../models/ace/ace-step/audio-inpaint.md) | ACE-Step Audio Inpaint regenerates a chosen time range inside an existing song from genre tags and lyrics, keeping the surrounding audio… | about $0.012 per call |
| [`ace/ace-step/audio-outpaint`](../models/ace/ace-step/audio-outpaint.md) | ACE-Step Audio Outpaint extends an existing song before its start, after its end, or both, generating up to 107 seconds on each side from… | about $0.018 per call |
| [`ace/ace-step/audio-to-audio`](../models/ace/ace-step/audio-to-audio.md) | ACE-Step Audio to Audio remixes an existing song with new genre tags, or rewrites only its lyrics while keeping the music, guided by the… | about $0.012 per call |
| [`ace/ace-step/prompt-to-audio`](../models/ace/ace-step/prompt-to-audio.md) | ACE-Step Prompt to Audio turns a plain-language music brief into a complete song up to 4 minutes, writing the genre tags and lyrics for… | from $0.001 to $0.048 per run, depending on parameters |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ace/ace-step", "tags": "lofi, hiphop, drum and bass, trap, chill"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
