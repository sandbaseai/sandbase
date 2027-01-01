# NJ Construction Permit Data API: 3 endpoints with pricing and code examples

Call 3 NJ Construction Permit Data endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-nj/get-permit`](../models/data-nj/get-permit.md) | After search_permits, to see every published column of one record, or when you have a NJ permit number and the town. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-nj%2Fget-permit#inspect) |
| [`data-nj/municipalities`](../models/data-nj/municipalities.md) | Use first when a town name is ambiguous (six municipalities contain Washington) or to get comu for search_permits; also to rank or compare… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-nj%2Fmunicipalities#inspect) |
| [`data-nj/search-permits`](../models/data-nj/search-permits.md) | Use for permits in a New Jersey town or on a parcel, new construction or demolition activity, or to poll for what changed: pass… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-nj%2Fsearch-permits#inspect) |

## Quick start

[Preview `data-nj/get-permit` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-nj%2Fget-permit) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-nj/get-permit", "record_key": "090540013684"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
