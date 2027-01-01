# Z-Ai models API: availability and pricing

6 available · 1 coming soon

Upcoming listings cannot be called yet. Open a listing to check its status.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`z-ai/glm-4.5-air`](../models/z-ai/glm-4.5-air.md) | GLM-4.5-Air is the lightweight member of Z.ai's GLM-4.5 family, a mixture-of-experts model with 106B total and 12B active parameters built… | [$0.2 input / $1.1 output per 1M tokens](https://sandbaseai.github.io/cli/?model=z-ai%2Fglm-4.5-air#inspect) |
| [`z-ai/glm-5.2`](../models/z-ai/glm-5.2.md) | GLM-5.2 is Z.ai's open-weight flagship text model released in June 2026 for long-horizon tasks, and the first GLM model to deliver that… | [$1.4 input / $4.4 output per 1M tokens](https://sandbaseai.github.io/cli/?model=z-ai%2Fglm-5.2#inspect) |
| [`z-ai/glm-5.3`](../models/z-ai/glm-5.3.md) | GLM-5.3 is Z.ai's flagship text model for complex software engineering and long-horizon agent work, built on the same base model as… | [$1.4 input / $4.4 output per 1M tokens](https://sandbaseai.github.io/cli/?model=z-ai%2Fglm-5.3#inspect) |
| [`z-ai/glm-5.3-flash`](../models/z-ai/glm-5.3-flash.md) | GLM-5.3-Flash is the first native multimodal model in Z.ai's GLM-5 series, a 320B-parameter mixture-of-experts model with 18B active… | [$0.15 input / $0.5 output per 1M tokens](https://sandbaseai.github.io/cli/?model=z-ai%2Fglm-5.3-flash#inspect) |
| [`z-ai/glm-5.3-flashx`](../models/z-ai/glm-5.3-flashx.md) | GLM-5.3-FlashX is the high-speed tier of Z.ai's GLM-5.3-Flash, documented together with Flash and delivering inference speeds of up to 200… | [$0.37 input / $1.25 output per 1M tokens](https://sandbaseai.github.io/cli/?model=z-ai%2Fglm-5.3-flashx#inspect) |
| [`z-ai/glm-5.4`](../models/z-ai/glm-5.4.md) | GLM-5.4 is Z.ai's flagship model for complex software engineering, long-horizon agent work and code-driven tasks such as game building,… | [$1.4 input / $4.4 output per 1M tokens](https://sandbaseai.github.io/cli/?model=z-ai%2Fglm-5.4#inspect) |
| [`z-ai/glm-5.5`](../models/z-ai/glm-5.5.md) | GLM 5.5 is listed on SandBase as an upcoming model in Z.ai's GLM series and is not yet available on SandBase. As of early October 2026,… | **Coming soon** |

## Quick start

[Preview `z-ai/glm-4.5-air` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=z-ai%2Fglm-4.5-air) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "z-ai/glm-4.5-air", "messages": [{"role": "user", "content": "Hello"}]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
