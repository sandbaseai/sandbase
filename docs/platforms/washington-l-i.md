# Washington L&I API: 2 endpoints with pricing and code examples

Call 2 Washington L&I endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-wa/get-license`](../models/data-wa/get-license.md) | Verify a contractor before hiring or before trusting a permit's contractor: status, expiry, insurance and who owns or signs for the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-wa%2Fget-license#inspect) |
| [`data-wa/search-contractors`](../models/data-wa/search-contractors.md) | Find or verify a Washington contractor, list contractors by trade and place, or poll for new registrations (effective_after) and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-wa%2Fsearch-contractors#inspect) |

## Quick start

[Preview `data-wa/get-license` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-wa%2Fget-license) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-wa/get-license", "license_number": "MCKINCL942DW"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
