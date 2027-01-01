# eCourts API: 5 endpoints with pricing and code examples

Call 5 eCourts endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`services-ecourts-gov-in/get-case-by-cnr`](../models/services-ecourts-gov-in/get-case-by-cnr.md) | Get district court case stages, parties, advocate details, hearing logs, and judicial orders by providing a 16-character Case Number… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=services-ecourts-gov-in%2Fget-case-by-cnr#inspect) |
| [`services-ecourts-gov-in/list-court-complexes`](../models/services-ecourts-gov-in/list-court-complexes.md) | You have state_code and dist_code and need a court_complex_code for list_establishments or to scope a case. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=services-ecourts-gov-in%2Flist-court-complexes#inspect) |
| [`services-ecourts-gov-in/list-districts`](../models/services-ecourts-gov-in/list-districts.md) | You have a state_code from list_states and need a dist_code for list_court_complexes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=services-ecourts-gov-in%2Flist-districts#inspect) |
| [`services-ecourts-gov-in/list-establishments`](../models/services-ecourts-gov-in/list-establishments.md) | You have state_code, dist_code and court_complex_code and need the establishments in the complex. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=services-ecourts-gov-in%2Flist-establishments#inspect) |
| [`services-ecourts-gov-in/list-states`](../models/services-ecourts-gov-in/list-states.md) | You need a state_code for list_districts, or want to know which states/UTs the portal serves. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=services-ecourts-gov-in%2Flist-states#inspect) |

## Quick start

[Preview `services-ecourts-gov-in/get-case-by-cnr` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=services-ecourts-gov-in%2Fget-case-by-cnr) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "services-ecourts-gov-in/get-case-by-cnr", "cnr": "DLND010000012024"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
