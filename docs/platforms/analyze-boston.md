# Analyze Boston API: 5 endpoints with pricing and code examples

Call 5 Analyze Boston endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-boston/building-permits-contractor-activity`](../models/data-boston/building-permits-contractor-activity.md) | Use to find the most active contractors in Boston, a ZIP or a trade (solar, roof, erect) for a period, or to size one contractor's… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-boston%2Fbuilding-permits-contractor-activity#inspect) |
| [`data-boston/building-permits-get-permit`](../models/data-boston/building-permits-get-permit.md) | After search_permits, or when you have a Boston permit number (also the parent permit number of a zoning appeal), to see every published… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-boston%2Fbuilding-permits-get-permit#inspect) |
| [`data-boston/building-permits-search-permits`](../models/data-boston/building-permits-search-permits.md) | Use for permits at a Boston address or parcel, a contractor's permits, or new permits since a date: pass issued_since (the last day you… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-boston%2Fbuilding-permits-search-permits#inspect) |
| [`data-boston/code-violations-search-violations`](../models/data-boston/code-violations-search-violations.md) | Use to check a Boston property's code-enforcement history (address, or property_id from a permit) or to watch new open violations (status… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-boston%2Fcode-violations-search-violations#inspect) |
| [`data-boston/zoning-appeals-search-zoning-appeals`](../models/data-boston/zoning-appeals-search-zoning-appeals.md) | Use for land-use decisions in Boston: upcoming hearings (hearing_since today, sort hearing_asc), decisions since a day (decided_since,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-boston%2Fzoning-appeals-search-zoning-appeals#inspect) |

## Quick start

[Preview `data-boston/building-permits-contractor-activity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-boston%2Fbuilding-permits-contractor-activity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-boston/building-permits-contractor-activity", "issued_since": "2025-01-01"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
