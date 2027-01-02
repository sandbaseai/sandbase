# OSHA API: 4 endpoints with pricing and code examples

Call 4 OSHA endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`osha/accidents`](../models/osha/accidents.md) | Fatality and injury history behind an inspection, typically an Accident or Fatality/catastrophe type. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=osha%2Faccidents#inspect) |
| [`osha/citations`](../models/osha/citations.md) | Penalty and violation history for an activity number from establishment_search or inspection. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=osha%2Fcitations#inspect) |
| [`osha/establishment-search`](../models/osha/establishment-search.md) | Safety record of a plant, company or supplier: list its OSHA inspections in each state it operates in, then read citations and penalties… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=osha%2Festablishment-search#inspect) |
| [`osha/inspection`](../models/osha/inspection.md) | A known activity number or IMIS link; then citations for item-level detail and accidents for linked investigations. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=osha%2Finspection#inspect) |

## Quick start

[Preview `osha/accidents` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=osha%2Faccidents) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "osha/accidents", "activity_nr": "1794117.015"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
