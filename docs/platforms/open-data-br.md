# Open Data BR API: 4 endpoints with pricing and code examples

Call 4 Open Data BR endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-brla/building-permits-contractor-activity`](../models/data-brla/building-permits-contractor-activity.md) | Who builds the most in Baton Rouge (overall, in a ZIP or for a permit type such as new building or re-roof), how active a named contractor… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-brla%2Fbuilding-permits-contractor-activity#inspect) |
| [`data-brla/building-permits-get-permit`](../models/data-brla/building-permits-get-permit.md) | After search_permits, or when you have an East Baton Rouge permit number, to see every site and published column of one permit. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-brla%2Fbuilding-permits-get-permit#inspect) |
| [`data-brla/building-permits-search-permits`](../models/data-brla/building-permits-search-permits.md) | Use for permits at an address or in a ZIP, subdivision or community, work by a contractor, or new activity: to poll for new permits, pass… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-brla%2Fbuilding-permits-search-permits#inspect) |
| [`data-brla/code-enforcement-search-code-cases`](../models/data-brla/code-enforcement-search-code-cases.md) | Blight and condemnation history of a Baton Rouge address or ZIP, open condemnations awaiting demolition, demolition contractors'… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-brla%2Fcode-enforcement-search-code-cases#inspect) |

## Quick start

[Preview `data-brla/building-permits-contractor-activity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-brla%2Fbuilding-permits-contractor-activity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-brla/building-permits-contractor-activity", "issued_since": "2026-01-01"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
