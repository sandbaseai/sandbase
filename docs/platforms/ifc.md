# IFC API: 3 endpoints with pricing and code examples

Call 3 IFC endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ifc/get-latest-disclosures`](../models/ifc/get-latest-disclosures.md) | Monitoring newly disclosed World Bank IFC investment and advisory projects. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ifc%2Fget-latest-disclosures#inspect) |
| [`ifc/get-project-disclosure`](../models/ifc/get-project-disclosure.md) | Inspecting complete details, sponsor, budget, ESG categorization, and description for a known IFC project number. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ifc%2Fget-project-disclosure#inspect) |
| [`ifc/search-disclosures`](../models/ifc/search-disclosures.md) | Finding IFC private-sector investments, climate/energy financings, advisory projects, or ESG disclosure documents by keyword or geography. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ifc%2Fsearch-disclosures#inspect) |

## Quick start

[Preview `ifc/get-latest-disclosures` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ifc%2Fget-latest-disclosures) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ifc/get-latest-disclosures"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
