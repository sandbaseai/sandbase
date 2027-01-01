# City of New Orleans API: 5 endpoints with pricing and code examples

Call 5 City of New Orleans endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-nola/building-permits-contractor-activity`](../models/data-nola/building-permits-contractor-activity.md) | Who builds the most in New Orleans (overall, for new construction, demolition, solar or a land use), how active a named contractor was in… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-nola%2Fbuilding-permits-contractor-activity#inspect) |
| [`data-nola/building-permits-get-permit`](../models/data-nola/building-permits-get-permit.md) | You have a New Orleans permit number (from search_permits, a code case's last_permit_number, a city page or a document) and need its full… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-nola%2Fbuilding-permits-get-permit#inspect) |
| [`data-nola/building-permits-search-permits`](../models/data-nola/building-permits-search-permits.md) | Permit questions for New Orleans: what was permitted at an address or parcel, which permits a contractor pulled or an owner filed, new… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-nola%2Fbuilding-permits-search-permits#inspect) |
| [`data-nola/code-enforcement-get-code-case`](../models/data-nola/code-enforcement-get-code-case.md) | After search_code_cases, or with a case number from a notice: what the violations are, whether the owner was found guilty or the property… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-nola%2Fcode-enforcement-get-code-case#inspect) |
| [`data-nola/code-enforcement-search-code-cases`](../models/data-nola/code-enforcement-search-code-cases.md) | Code enforcement or blight history of a New Orleans address, open cases awaiting hearing or judgment, new cases filed in a ZIP, or polling… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-nola%2Fcode-enforcement-search-code-cases#inspect) |

## Quick start

[Preview `data-nola/building-permits-contractor-activity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-nola%2Fbuilding-permits-contractor-activity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-nola/building-permits-contractor-activity", "issued_since": "2025-01-01"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
