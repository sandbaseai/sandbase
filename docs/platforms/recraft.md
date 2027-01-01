# Recraft models API: 3 endpoints with pricing and code examples

Call 3 Recraft models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`recraft/recraft/v4.1`](../models/recraft/recraft/v4.1.md) | Recraft V4.1 by Recraft - generate stunning images from text prompts with state-of-the-art AI. Supports multiple aspect ratios, styles,… | [$0.035 per call](https://sandbaseai.github.io/cli/?model=recraft%2Frecraft%2Fv4.1#inspect) |
| [`recraft/recraft/v4.1/utility`](../models/recraft/recraft/v4.1/utility.md) | Recraft V4.1 Utility by Recraft - generate stunning images from text prompts with state-of-the-art AI. Supports multiple aspect ratios,… | [$0.04 per run](https://sandbaseai.github.io/cli/?model=recraft%2Frecraft%2Fv4.1%2Futility#inspect) |
| [`recraft/remove-background`](../models/recraft/remove-background.md) | Recraft Remove Background cuts the subject out of a raster or vector image and returns it on a transparent background. It accepts PNG,… | [$0.01 per run](https://sandbaseai.github.io/cli/?model=recraft%2Fremove-background#inspect) |

## Quick start

[Preview `recraft/recraft/v4.1` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=recraft%2Frecraft%2Fv4.1) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "recraft/recraft/v4.1", "prompt": "Tilt-shift miniature effect on a real Portuguese fishing village at golden hour, colorful boats in the harbor appearing toy-like, selective focus band across the middle, saturated primary colors of blue red and yellow boats against white buildings, 90mm tilt-shift lens, the familiar made fantastical, Wes Anderson color sensibility"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
