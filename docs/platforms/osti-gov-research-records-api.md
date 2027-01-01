# OSTI.GOV Research Records API API: 2 endpoints with pricing and code examples

Call 2 OSTI.GOV Research Records API endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`osti/get-record`](../models/osti/get-record.md) | Fetching detailed bibliographic metadata, abstract, authors, DOI, subjects, and links for a known OSTI ID. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=osti%2Fget-record#inspect) |
| [`osti/search-records`](../models/osti/search-records.md) | Finding US Department of Energy scientific papers, technical reports, patents, datasets, or conference proceedings. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=osti%2Fsearch-records#inspect) |

## Quick start

[Preview `osti/get-record` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=osti%2Fget-record) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "osti/get-record", "osti_id": "1800000"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
