# DataCite API: 3 endpoints with pricing and code examples

Call 3 DataCite endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`datacite/get-client`](../models/datacite/get-client.md) | Inspect a DataCite repository client's name, symbol, type, active status, and domains. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=datacite%2Fget-client#inspect) |
| [`datacite/get-doi`](../models/datacite/get-doi.md) | Inspect a known DataCite DOI such as a Zenodo or Figshare dataset. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=datacite%2Fget-doi#inspect) |
| [`datacite/search-dois`](../models/datacite/search-dois.md) | Find research datasets, software releases, or repositories registered with DataCite DOIs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=datacite%2Fsearch-dois#inspect) |

## Quick start

[Preview `datacite/get-client` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=datacite%2Fget-client) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "datacite/get-client", "id": "cern.zenodo"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
