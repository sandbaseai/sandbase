# San José Open Data API: 4 endpoints with pricing and code examples

Call 4 San José Open Data endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-sanjoseca/building-permits-contractor-activity`](../models/data-sanjoseca/building-permits-contractor-activity.md) | Use to find the most active contractors in San José, a ZIP or a trade (Solar, ReRoof, New Construction) for a period, or to size one… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-sanjoseca%2Fbuilding-permits-contractor-activity#inspect) |
| [`data-sanjoseca/building-permits-get-permit`](../models/data-sanjoseca/building-permits-get-permit.md) | After search_permits, or when you have a San José building permit number, to read every published column and its current state. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-sanjoseca%2Fbuilding-permits-get-permit#inspect) |
| [`data-sanjoseca/building-permits-search-permits`](../models/data-sanjoseca/building-permits-search-permits.md) | Use for permits at a San José address or parcel, a contractor's permits, large or new-construction projects, or new permits since a day:… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-sanjoseca%2Fbuilding-permits-search-permits#inspect) |
| [`data-sanjoseca/planning-permits-search-planning-permits`](../models/data-sanjoseca/planning-permits-search-planning-permits.md) | Use for land-use decisions in San José: what the city approved recently (issued_since the last day you checked, period last_30_days),… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-sanjoseca%2Fplanning-permits-search-planning-permits#inspect) |

## Quick start

[Preview `data-sanjoseca/building-permits-contractor-activity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-sanjoseca%2Fbuilding-permits-contractor-activity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-sanjoseca/building-permits-contractor-activity", "issued_since": "2017-01-01"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
