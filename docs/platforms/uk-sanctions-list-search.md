# UK Sanctions List Search API: 3 endpoints with pricing and code examples

Call 3 UK Sanctions List Search endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`search-uk-sanctions-list-service-gov-uk/get-designation`](../models/search-uk-sanctions-list-service-gov-uk/get-designation.md) | After search_designations, with hits[].document_key; or with a Unique ID or a pasted designation URL… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=search-uk-sanctions-list-service-gov-uk%2Fget-designation#inspect) |
| [`search-uk-sanctions-list-service-gov-uk/list-filters`](../models/search-uk-sanctions-list-service-gov-uk/list-filters.md) | Before a filtered search_designations call, to pick valid regime or measure values. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=search-uk-sanctions-list-service-gov-uk%2Flist-filters#inspect) |
| [`search-uk-sanctions-list-service-gov-uk/search-designations`](../models/search-uk-sanctions-list-service-gov-uk/search-designations.md) | To find designations by name, alias or identifier, or to enumerate designations under a regime or filter. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=search-uk-sanctions-list-service-gov-uk%2Fsearch-designations#inspect) |

## Quick start

[Preview `search-uk-sanctions-list-service-gov-uk/get-designation` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=search-uk-sanctions-list-service-gov-uk%2Fget-designation) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "search-uk-sanctions-list-service-gov-uk/get-designation", "document_key": "RUS3064"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
