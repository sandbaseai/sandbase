# SoundBible API: 2 endpoints with pricing and code examples

Call 2 SoundBible endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`soundbible/get-sound`](../models/soundbible/get-sound.md) | Get audio metadata, licensing terms, and MP3 or WAV download links for any sound effect by providing a SoundBible clip ID or page URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=soundbible%2Fget-sound#inspect) |
| [`soundbible/search-sounds`](../models/soundbible/search-sounds.md) | "public domain dog bark sounds", "CC BY doorbell effect with author", "SoundBible thunder sounds", or a pasted soundbible.com search, tag… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=soundbible%2Fsearch-sounds#inspect) |

## Quick start

[Preview `soundbible/get-sound` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=soundbible%2Fget-sound) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundbible/get-sound", "id": 2219}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
