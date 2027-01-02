# Minimax models API: 5 endpoints with pricing and code examples

Call 5 Minimax models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

Also listed under · 更多同名条目 · [MiniMax (35)](minimax-2.md)

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`minimax/minimax-m2.5`](../models/minimax/minimax-m2.5.md) | MiniMax-M2.5 is a MiniMax M2-series language model released in February 2026 for real-world productivity, trained with reinforcement… | [$0.3 input / $1.2 output per 1M tokens](https://sandbaseai.github.io/cli/?model=minimax%2Fminimax-m2.5#inspect) |
| [`minimax/minimax-m2.7`](../models/minimax/minimax-m2.7.md) | MiniMax-M2.7 is a MiniMax M2-series language model that MiniMax describes as its first model to take part in its own development, building… | [$0.3 input / $1.2 output per 1M tokens](https://sandbaseai.github.io/cli/?model=minimax%2Fminimax-m2.7#inspect) |
| [`minimax/minimax-m3`](../models/minimax/minimax-m3.md) | MiniMax-M3 is MiniMax's flagship multimodal foundation model, which MiniMax describes as open-weight. It is built on MiniMax Sparse… | [$0.6 input / $2.4 output per 1M tokens](https://sandbaseai.github.io/cli/?model=minimax%2Fminimax-m3#inspect) |
| [`minimax/minimax-m3.1-flash`](../models/minimax/minimax-m3.1-flash.md) | MiniMax-M3.1-Flash is the fast, cost-efficient tier of MiniMax's M3.1 generation, which MiniMax describes as an ultra-efficient… | [$0.15 input / $0.6 output per 1M tokens](https://sandbaseai.github.io/cli/?model=minimax%2Fminimax-m3.1-flash#inspect) |
| [`minimax/minimax-m4`](../models/minimax/minimax-m4.md) | MiniMax M4 is the latest generation of MiniMax models. It accepts text, image and video input, always reasons before answering with… | [$0.8 input / $3.1 output per 1M tokens](https://sandbaseai.github.io/cli/?model=minimax%2Fminimax-m4#inspect) |

## Quick start

[Preview `minimax/minimax-m2.5` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=minimax%2Fminimax-m2.5) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "minimax/minimax-m2.5", "messages": [{"role": "user", "content": "Hello"}]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
