# ONS API: 8 endpoints with pricing and code examples

Call 8 ONS endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ons-gov-uk/dataset`](../models/ons-gov-uk/dataset.md) | Before `dimension_options` and `observations`: to learn the edition, version and dimension names of a dataset such as cpih01. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ons-gov-uk%2Fdataset#inspect) |
| [`ons-gov-uk/datasets`](../models/ons-gov-uk/datasets.md) | To discover which filterable datasets exist before querying observations by dimension codes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ons-gov-uk%2Fdatasets#inspect) |
| [`ons-gov-uk/dimension-options`](../models/ons-gov-uk/dimension-options.md) | To look up valid codes for a dimension before calling `observations`; an unknown code there yields zero observations, not an error. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ons-gov-uk%2Fdimension-options#inspect) |
| [`ons-gov-uk/observation`](../models/ons-gov-uk/observation.md) | "UK CPI annual inflation rate for August 2026" -> cdid D7G7, dataset_id MM23, year 2026, month August. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ons-gov-uk%2Fobservation#inspect) |
| [`ons-gov-uk/release`](../models/ons-gov-uk/release.md) | After `search_releases`, for the full record of a release and the links to its outputs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ons-gov-uk%2Frelease#inspect) |
| [`ons-gov-uk/search`](../models/ons-gov-uk/search.md) | To find the CDID and dataset of a series ("CPI annual rate" -> D7G7 in MM23), to resolve a CDID to its page, or to list bulletins and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ons-gov-uk%2Fsearch#inspect) |
| [`ons-gov-uk/search-releases`](../models/ons-gov-uk/search-releases.md) | "When is the next CPI release?" -> query "consumer price inflation", release_type upcoming, sort release_date_asc. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ons-gov-uk%2Fsearch-releases#inspect) |
| [`ons-gov-uk/timeseries`](../models/ons-gov-uk/timeseries.md) | For official UK series values over time: CPI annual rate (D7G7 in MM23), CPI index (D7BT), CPIH (L55O), RPI (CZBH), GDP growth (IHYQ in… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ons-gov-uk%2Ftimeseries#inspect) |

## Quick start

[Preview `ons-gov-uk/dataset` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ons-gov-uk%2Fdataset) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ons-gov-uk/dataset", "dataset_id": "cpih01"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
