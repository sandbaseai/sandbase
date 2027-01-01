# California CSLB API: 3 endpoints with pricing and code examples

Call 3 California CSLB endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cslb-ca/find-contractors-by-location`](../models/cslb-ca/find-contractors-by-location.md) | You need licensed contractors of a given classification (B, C-10, C-53 ...) near a California ZIP code or in a city. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cslb-ca%2Ffind-contractors-by-location#inspect) |
| [`cslb-ca/get-license`](../models/cslb-ca/get-license.md) | You have a CSLB license number (from search_contractors_by_name, find_contractors_by_location, list_license_personnel or a pasted… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cslb-ca%2Fget-license#inspect) |
| [`cslb-ca/search-contractors-by-name`](../models/cslb-ca/search-contractors-by-name.md) | You know (the start of) a California contractor's business name and need the license number(s) to look up. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cslb-ca%2Fsearch-contractors-by-name#inspect) |

## Quick start

[Preview `cslb-ca/find-contractors-by-location` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cslb-ca%2Ffind-contractors-by-location) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cslb-ca/find-contractors-by-location", "classification": "C-53"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
