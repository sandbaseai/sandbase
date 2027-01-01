# BigSoundBank API: 2 endpoints with pricing and code examples

Call 2 BigSoundBank endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bigsoundbank/get-sound`](../models/bigsoundbank/get-sound.md) | After search_sounds, or with a pasted bigsoundbank.com sound URL, when you need the download links, the creator and recording details, or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bigsoundbank%2Fget-sound#inspect) |
| [`bigsoundbank/search-sounds`](../models/bigsoundbank/search-sounds.md) | Find free, no-attribution sound effects for a video, game or podcast: "car door slam", "city street ambience", the newest uploads, or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bigsoundbank%2Fsearch-sounds#inspect) |

## Quick start

[Preview `bigsoundbank/get-sound` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bigsoundbank%2Fget-sound) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bigsoundbank/get-sound", "id": 1}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
