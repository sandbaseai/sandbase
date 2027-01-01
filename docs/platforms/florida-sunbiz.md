# Florida Sunbiz API: 6 endpoints with pricing and code examples

Call 6 Florida Sunbiz endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sunbiz/entity`](../models/sunbiz/entity.md) | Look up a Florida corporate registration by document number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sunbiz%2Fentity#inspect) |
| [`sunbiz/fictitious-name`](../models/sunbiz/fictitious-name.md) | Resolve a DBA registration number from fictitious_names or fictitious_names_by_owner to its owning entity or individual. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sunbiz%2Ffictitious-name#inspect) |
| [`sunbiz/fictitious-name-events`](../models/sunbiz/fictitious-name-events.md) | Inspect the amendments filed against a DBA registration; the detail function's events_filed says whether any exist. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sunbiz%2Ffictitious-name-events#inspect) |
| [`sunbiz/fictitious-names`](../models/sunbiz/fictitious-names.md) | Find a Florida trade name / DBA and the registration number behind it; then call fictitious_name for the owner entity. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sunbiz%2Ffictitious-names#inspect) |
| [`sunbiz/fictitious-names-by-owner`](../models/sunbiz/fictitious-names-by-owner.md) | Reverse lookup: from a Florida entity (document number or FEI/EIN) to the trade names it operates under. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sunbiz%2Ffictitious-names-by-owner#inspect) |
| [`sunbiz/search`](../models/sunbiz/search.md) | Browse the official alphabetical entity name list from a query. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sunbiz%2Fsearch#inspect) |

## Quick start

[Preview `sunbiz/entity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sunbiz%2Fentity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sunbiz/entity", "document_number": "P01000027088"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
