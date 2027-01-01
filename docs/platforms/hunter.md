# Hunter API: 2 endpoints with pricing and code examples

Call 2 Hunter endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hunter/companies-find`](../models/hunter/companies-find.md) | Look up a company's full profile — industry, size, location, tech stack — from its domain. | [$0.0049 per call](https://sandbaseai.github.io/cli/?model=hunter%2Fcompanies-find#inspect) |
| [`hunter/discover-ai`](../models/hunter/discover-ai.md) | Describe target companies in plain language; an AI picks the filters and runs the search. | [$0.1 per call](https://sandbaseai.github.io/cli/?model=hunter%2Fdiscover-ai#inspect) |

## Quick start

[Preview `hunter/companies-find` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hunter%2Fcompanies-find) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hunter/companies-find", "domain": "stripe.com"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
