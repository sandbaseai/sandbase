# Ideogram models API: 7 endpoints with pricing and code examples

Call 7 Ideogram models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ideogram-ai/ideogram-v3`](../models/ideogram-ai/ideogram-v3.md) | 3.0 is Ideogram's advanced text-to-image AI model. Create photorealistic images, illustrations, and concept art from natural language… | [$0.03–$0.09 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=ideogram-ai%2Fideogram-v3#inspect) |
| [`ideogram-ai/ideogram-v3/edit`](../models/ideogram-ai/ideogram-v3/edit.md) | Ideogram V3 Edit by ideogram-ai - AI-powered image editing, style transfer, and transformation. Edit photos with natural language… | [$0.03–$0.09 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=ideogram-ai%2Fideogram-v3%2Fedit#inspect) |
| [`ideogram/4.5`](../models/ideogram/4.5.md) | Ideogram 4.5 generates images from a text prompt, with reliable text rendering and polished graphic design output. | [$0.03–$0.22 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=ideogram%2F4.5#inspect) |
| [`ideogram/4.5/edit`](../models/ideogram/4.5/edit.md) | Ideogram 4.5 edits an image from a text instruction, with an optional mask and style references, with reliable text rendering and polished… | [$0.008–$0.22 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=ideogram%2F4.5%2Fedit#inspect) |
| [`ideogram/4.6`](../models/ideogram/4.6.md) | Ideogram 4.6 generates images with reliable text rendering and polished graphic design, with four quality levels from very_low to high. | [$0.008–$0.1 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=ideogram%2F4.6#inspect) |
| [`ideogram/4.6/edit`](../models/ideogram/4.6/edit.md) | Ideogram 4.6 Edit changes an image from a text instruction, with optional mask and reference images, keeping text rendering sharp. | [$0.008–$0.22 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=ideogram%2F4.6%2Fedit#inspect) |
| [`ideogram/4.6/layerize`](../models/ideogram/4.6/layerize.md) | Ideogram 4.6 Layerize splits a flat image into a rebuilt background and separate transparent layers that line up with the original, so… | [$0.94 per run](https://sandbaseai.github.io/cli/?model=ideogram%2F4.6%2Flayerize#inspect) |

## Quick start

[Preview `ideogram-ai/ideogram-v3` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ideogram-ai%2Fideogram-v3) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ideogram-ai/ideogram-v3", "prompt": "The Bone Forest stretched across the horizon, its trees fashioned from the ossified remains of ancient leviathans that once swam through the sky. Shamans with antlers growing from their shoulders and eyes that revealed the true nature of any being they beheld conducted rituals to commune with the spirits that still inhabited the calcified grove. In sky writes \"Ideogram V3 in router.ai\""}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
