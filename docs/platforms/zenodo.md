# Zenodo API: 3 endpoints with pricing and code examples

Call 3 Zenodo endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`zenodo/record`](../models/zenodo/record.md) | Read a Zenodo record a user linked or cited (zenodo.org/records/123, 10.5281/zenodo.123): who made it, how to cite it, its licence, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=zenodo%2Frecord#inspect) |
| [`zenodo/record-versions`](../models/zenodo/record-versions.md) | See the release history of a dataset or software deposit, find the latest version of a cited record, or pick the version matching a paper. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=zenodo%2Frecord-versions#inspect) |
| [`zenodo/search-records`](../models/zenodo/search-records.md) | Find datasets, software releases, preprints or posters on Zenodo: "COVID-19 datasets published in 2024", "software in the inspire… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=zenodo%2Fsearch-records#inspect) |

## Quick start

[Preview `zenodo/record` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=zenodo%2Frecord) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zenodo/record", "id": "10470033"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
