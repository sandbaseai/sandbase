# USACE National Inventory of Dams API: 4 endpoints with pricing and code examples

Call 4 USACE National Inventory of Dams endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nid-sec-usace-army-mil/dams-get-dam`](../models/nid-sec-usace-army-mil/dams-get-dam.md) | Get engineering, operational, and safety records for a dam using its federal_id. Inspect structural dimensions, reservoir volumes, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nid-sec-usace-army-mil%2Fdams-get-dam#inspect) |
| [`nid-sec-usace-army-mil/dams-list-dams`](../models/nid-sec-usace-army-mil/dams-list-dams.md) | Search dams by state code, county, name, or hazard level. Access coordinates, structural heights, owner names, and emergency action plan… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nid-sec-usace-army-mil%2Fdams-list-dams#inspect) |
| [`nid-sec-usace-army-mil/dams-suggest-dams`](../models/nid-sec-usace-army-mil/dams-suggest-dams.md) | Look up a dam's Federal ID or internal ID from its name, or discover matching geographic contexts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nid-sec-usace-army-mil%2Fdams-suggest-dams#inspect) |
| [`nid-sec-usace-army-mil/summaries-context-summary`](../models/nid-sec-usace-army-mil/summaries-context-summary.md) | Get high-level dam counts, hazard percentages, and ownership breakdowns for a US state (context_type: state) or the entire United States… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=nid-sec-usace-army-mil%2Fsummaries-context-summary#inspect) |

## Quick start

[Preview `nid-sec-usace-army-mil/dams-get-dam` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nid-sec-usace-army-mil%2Fdams-get-dam) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nid-sec-usace-army-mil/dams-get-dam", "federal_id": "NV10122"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
