# DeepSeek models API: 13 endpoints with pricing and code examples

Call 13 DeepSeek models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`deepseek/deepseek-chat`](../models/deepseek/deepseek-chat.md) | DeepSeek Chat is the non-thinking mode of DeepSeek's current Flash model, matching DeepSeek's own `deepseek-chat` API alias. On SandBase… | [$0.3 input / $1.2 output per 1M tokens](https://sandbaseai.github.io/cli/?model=deepseek%2Fdeepseek-chat#inspect) |
| [`deepseek/deepseek-v3.2`](../models/deepseek/deepseek-v3.2.md) | DeepSeek-V3.2 is DeepSeek's open-weight, reasoning-first model released in December 2025 as the official successor to V3.2-Exp. It… | [$0.252 input / $0.378 output per 1M tokens](https://sandbaseai.github.io/cli/?model=deepseek%2Fdeepseek-v3.2#inspect) |
| [`deepseek/deepseek-v4-flash`](../models/deepseek/deepseek-v4-flash.md) | DeepSeek V4 Flash is an efficiency-optimized Mixture-of-Experts model from DeepSeek with 284B total parameters and 13B activated… | [$0.3 input / $1.2 output per 1M tokens](https://sandbaseai.github.io/cli/?model=deepseek%2Fdeepseek-v4-flash#inspect) |
| [`deepseek/deepseek-v4-flash-0731`](../models/deepseek/deepseek-v4-flash-0731.md) | DeepSeek V4 Flash 0731 is a sparse mixture-of-experts model from DeepSeek, with 13B active parameters out of 284B total. This… | [$0.3 input / $1.2 output per 1M tokens](https://sandbaseai.github.io/cli/?model=deepseek%2Fdeepseek-v4-flash-0731#inspect) |
| [`deepseek/deepseek-v4-flash-vision-exp`](../models/deepseek/deepseek-v4-flash-vision-exp.md) | DeepSeek V4 Flash Vision Exp is an experimental multimodal understanding model that accepts mixed text and image input and produces text… | [$0.3 input / $1.2 output per 1M tokens](https://sandbaseai.github.io/cli/?model=deepseek%2Fdeepseek-v4-flash-vision-exp#inspect) |
| [`deepseek/deepseek-v4-pro`](../models/deepseek/deepseek-v4-pro.md) | DeepSeek V4 Pro is the large tier of DeepSeek's V4 family, a 1.6T-parameter mixture-of-experts model with 49B active parameters,… | [$1.32 input / $3.96 output per 1M tokens](https://sandbaseai.github.io/cli/?model=deepseek%2Fdeepseek-v4-pro#inspect) |
| [`deepseek/deepseek-v4-pro-0813`](../models/deepseek/deepseek-v4-pro-0813.md) | DeepSeek V4 Pro 0813 is the pinned GA release of DeepSeek V4 Pro from August 2026, for workloads that need a fixed version. It keeps V4… | [$1.32 input / $3.96 output per 1M tokens](https://sandbaseai.github.io/cli/?model=deepseek%2Fdeepseek-v4-pro-0813#inspect) |
| [`deepseek/deepseek-v4.1-flash`](../models/deepseek/deepseek-v4.1-flash.md) | DeepSeek V4.1 Flash is the smallest model in DeepSeek's V4.1 architecture family, released in September 2026 with native visual… | [$0.3 input / $1.2 output per 1M tokens](https://sandbaseai.github.io/cli/?model=deepseek%2Fdeepseek-v4.1-flash#inspect) |
| [`deepseek/deepseek-v4.1-flash-1017`](../models/deepseek/deepseek-v4.1-flash-1017.md) | DeepSeek V4.1 Flash 1017 is the October 17, 2026 snapshot of DeepSeek V4.1 Flash, keeping the same 552B-parameter mixture-of-experts… | [$0.3 input / $1.2 output per 1M tokens](https://sandbaseai.github.io/cli/?model=deepseek%2Fdeepseek-v4.1-flash-1017#inspect) |
| [`deepseek/deepseek-v4.1-flash-1214`](../models/deepseek/deepseek-v4.1-flash-1214.md) | DeepSeek V4.1 Flash 1214 is the December 14, 2026 checkpoint of DeepSeek V4.1 Flash, keeping the same 552B-parameter mixture-of-experts… | [$0.3 input / $1.2 output per 1M tokens](https://sandbaseai.github.io/cli/?model=deepseek%2Fdeepseek-v4.1-flash-1214#inspect) |
| [`deepseek/deepseek-v4.1-flash-1214:free`](../models/deepseek/deepseek-v4.1-flash-1214~3Afree.md) | DeepSeek V4.1 Flash 1214 is the December 14, 2026 checkpoint of DeepSeek V4.1 Flash, keeping the same 552B-parameter mixture-of-experts… | [$0 input / $0 output per 1M tokens](https://sandbaseai.github.io/cli/?model=deepseek%2Fdeepseek-v4.1-flash-1214%3Afree#inspect) |
| [`deepseek/deepseek-v4.1-flash-economy`](../models/deepseek/deepseek-v4.1-flash-economy.md) | DeepSeek V4.1 Flash Economy is a lower-cost service tier of the October 17, 2026 snapshot of DeepSeek V4.1 Flash, served through… | [$0.3 input / $1.2 output per 1M tokens](https://sandbaseai.github.io/cli/?model=deepseek%2Fdeepseek-v4.1-flash-economy#inspect) |
| [`deepseek/deepseek-v4.1-flash:free`](../models/deepseek/deepseek-v4.1-flash~3Afree.md) | DeepSeek V4.1 Flash is the smallest model in DeepSeek's V4.1 architecture family, released in September 2026 with native visual… | [$0 input / $0 output per 1M tokens](https://sandbaseai.github.io/cli/?model=deepseek%2Fdeepseek-v4.1-flash%3Afree#inspect) |

## Quick start

[Preview `deepseek/deepseek-chat` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=deepseek%2Fdeepseek-chat) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deepseek/deepseek-chat", "messages": [{"role": "user", "content": "Hello"}]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
