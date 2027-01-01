# hyper3d models API: 5 endpoints with pricing and code examples

Call 5 hyper3d models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hyper3d/rodin/2.5/fast/image-to-3d`](../models/hyper3d/rodin/2.5/fast/image-to-3d.md) | Rodin Gen-2.5 by Hyper3D (Deemos) generates game- and production-ready 3D assets from one to five reference images, tuned for speed with… | [$0.1 per call](https://sandbaseai.github.io/cli/?model=hyper3d%2Frodin%2F2.5%2Ffast%2Fimage-to-3d#inspect) |
| [`hyper3d/rodin/2.5/fast/text-to-3d`](../models/hyper3d/rodin/2.5/fast/text-to-3d.md) | Rodin Gen-2.5 by Hyper3D (Deemos) generates game- and production-ready 3D assets from a text prompt, tuned for speed with the low tiers. | [$0.1 per call](https://sandbaseai.github.io/cli/?model=hyper3d%2Frodin%2F2.5%2Ffast%2Ftext-to-3d#inspect) |
| [`hyper3d/rodin/2.5/image-to-3d`](../models/hyper3d/rodin/2.5/image-to-3d.md) | Rodin Gen-2.5 by Hyper3D (Deemos) generates game- and production-ready 3D assets from one to five reference images. | [$1.44–$1.92 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=hyper3d%2Frodin%2F2.5%2Fimage-to-3d#inspect) |
| [`hyper3d/rodin/2.5/text-to-3d`](../models/hyper3d/rodin/2.5/text-to-3d.md) | Rodin Gen-2.5 by Hyper3D (Deemos) generates game- and production-ready 3D assets from a text prompt. | [$1.44–$1.92 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=hyper3d%2Frodin%2F2.5%2Ftext-to-3d#inspect) |
| [`hyper3d/rodin/v2`](../models/hyper3d/rodin/v2.md) | Rodin Gen-2 by Hyper3D (Deemos) generates production-ready 3D assets from one to five reference images. | [$1.2 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=hyper3d%2Frodin%2Fv2#inspect) |

## Quick start

[Preview `hyper3d/rodin/2.5/fast/image-to-3d` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hyper3d%2Frodin%2F2.5%2Ffast%2Fimage-to-3d) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyper3d/rodin/2.5/fast/image-to-3d", "images": ["https://static.sandbase.ai/examples/02943260-0e07-4cf1-bd63-e29d9dba4dde/input/6d5e76b7-018e-4da5-ad71-c9d354739c21.png"]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
