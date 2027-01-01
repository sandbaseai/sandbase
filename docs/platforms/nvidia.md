# NVIDIA models API: 1 endpoints with pricing and code examples

Call 1 NVIDIA models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nvidia/nemotron-3-nano-omni/audio`](../models/nvidia/nemotron-3-nano-omni/audio.md) | Nemotron 3 Nano Omni Audio by NVIDIA listens to up to 50 minutes of audio and answers an English prompt about it in text, for… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nvidia%2Fnemotron-3-nano-omni%2Faudio#inspect) |

## Quick start

[Preview `nvidia/nemotron-3-nano-omni/audio` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nvidia%2Fnemotron-3-nano-omni%2Faudio) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nvidia/nemotron-3-nano-omni/audio", "audio": "https://static.sandbase.ai/examples/1cf99969-e18a-4724-8430-7882f44c81b1/input/1f7e307e-a69a-4b1c-969a-3f692538e203.mp3", "prompt": "Summarize what the people in this conversation are talking about."}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
