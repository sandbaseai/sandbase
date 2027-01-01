# United States Tax Court API: 1 endpoints with pricing and code examples

Call 1 United States Tax Court endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ustaxcourt/list-judges`](../models/ustaxcourt/list-judges.md) | Finding current US Tax Court judges, their titles, and official biography profile URLs. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=ustaxcourt%2Flist-judges#inspect) |

## Quick start

[Preview `ustaxcourt/list-judges` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ustaxcourt%2Flist-judges) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ustaxcourt/list-judges"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
