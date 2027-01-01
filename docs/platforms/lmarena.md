# LMArena API: 1 endpoints with pricing and code examples

Call 1 LMArena endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`lmarena/list-available-models`](../models/lmarena/list-available-models.md) | List all models available for direct interaction on LMArena, including their capabilities (input/output modalities), organization,… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=lmarena%2Flist-available-models#inspect) |

## Quick start

[Preview `lmarena/list-available-models` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=lmarena%2Flist-available-models) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lmarena/list-available-models"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
