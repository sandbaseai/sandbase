# Oregon Open Data Portal API: 2 endpoints with pricing and code examples

Call 2 Oregon Open Data Portal endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-oregon/get-license`](../models/data-oregon/get-license.md) | Check that an Oregon contractor is currently licensed and read its endorsements, bonds, insurance and expiration dates. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-oregon%2Fget-license#inspect) |
| [`data-oregon/search-contractors`](../models/data-oregon/search-contractors.md) | Find an Oregon contractor by business or person name, licence number, city, ZIP, county or licence type, or poll CCB for licences and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-oregon%2Fsearch-contractors#inspect) |

## Quick start

[Preview `data-oregon/get-license` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-oregon%2Fget-license) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-oregon/get-license", "license_number": "28417"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
