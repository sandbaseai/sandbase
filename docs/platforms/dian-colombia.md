# DIAN Colombia API: 4 endpoints with pricing and code examples

Call 4 DIAN Colombia endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dian-gov/list-draft-regulations`](../models/dian-gov/list-draft-regulations.md) | Monitoring upcoming Colombian tax and customs regulatory proposals published by DIAN for public consultation. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dian-gov%2Flist-draft-regulations#inspect) |
| [`dian-gov/list-indicators`](../models/dian-gov/list-indicators.md) | Checking the current official Colombian UVT (Unidad de Valor Tributario) and other DIAN economic/tax indicators. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dian-gov%2Flist-indicators#inspect) |
| [`dian-gov/list-normativa`](../models/dian-gov/list-normativa.md) | Finding recent Colombian DIAN tax and customs resolutions, decrees, and official PDF links. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dian-gov%2Flist-normativa#inspect) |
| [`dian-gov/list-press-releases`](../models/dian-gov/list-press-releases.md) | Tracking recent official announcements, tax deadlines, enforcement actions, and auctions published by DIAN Colombia. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dian-gov%2Flist-press-releases#inspect) |

## Quick start

[Preview `dian-gov/list-draft-regulations` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dian-gov%2Flist-draft-regulations) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dian-gov/list-draft-regulations"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
