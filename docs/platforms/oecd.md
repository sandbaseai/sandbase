# OECD API: 6 endpoints with pricing and code examples

Call 6 OECD endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`oecd/get-dataset`](../models/oecd/get-dataset.md) | After search_datasets, before get_observations: learn the dimension order (key_template) and the valid codes to build a key. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=oecd%2Fget-dataset#inspect) |
| [`oecd/get-observations`](../models/oecd/get-observations.md) | To read the numbers: crude steel capacity by country and year, China's exports of HS 721049 to given partners (BIMTS, values in USD… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=oecd%2Fget-observations#inspect) |
| [`oecd/list-codes`](../models/oecd/list-codes.md) | To find the exact code for a key position: the HS product code of galvanised steel in a BIMTS dataflow, the country code of a partner, a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=oecd%2Flist-codes#inspect) |
| [`oecd/search-datasets`](../models/oecd/search-datasets.md) | First step for any OECD statistics question: find the dataset (crude steel capacity, bilateral trade by HS code, economic outlook, ...)… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=oecd%2Fsearch-datasets#inspect) |
| [`oecd/search-publications`](../models/oecd/search-publications.md) | For OECD analysis and publications rather than statistics: steel excess capacity reports, Steel Outlook editions, trade policy notes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=oecd%2Fsearch-publications#inspect) |
| [`oecd/suggest`](../models/oecd/suggest.md) | To expand a partial topic into the phrases oecd.org knows, or to jump straight to a prominent publication. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=oecd%2Fsuggest#inspect) |

## Quick start

[Preview `oecd/get-dataset` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=oecd%2Fget-dataset) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oecd/get-dataset", "agency_id": "OECD.SDD.TPS", "dataflow_id": "DSD_BIMTS@DF_BIMTS_HS2017_4D"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
