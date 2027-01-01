# pixal3d models API: 1 endpoints with pricing and code examples

Call 1 pixal3d models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`pixal3d/pixal3d`](../models/pixal3d/pixal3d.md) | Pixal3D generates a high-fidelity textured 3D model (GLB) from a single image. | [$0.3–$0.42 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=pixal3d%2Fpixal3d#inspect) |

## Quick start

[Preview `pixal3d/pixal3d` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=pixal3d%2Fpixal3d) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixal3d/pixal3d", "image": "https://static.sandbase.ai/examples/0aae330f-ad5f-4988-8393-79047a49cd88/input/d0c53122-f929-4cd4-9073-2a48d77f2859.png"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
