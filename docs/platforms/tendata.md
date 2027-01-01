# Tendata API: 12 endpoints with pricing and code examples

Call 12 Tendata endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tendata/company/search`](../models/tendata/company/search.md) | Fuzzy-match a company name to trade company IDs, optionally filtered by ISO3 country code, for use in other customs trade queries. | [$0 per run](https://sandbaseai.github.io/cli/?model=tendata%2Fcompany%2Fsearch#inspect) |
| [`tendata/trade/destination-countries`](../models/tendata/trade/destination-countries.md) | Break down the customs records that match a trade query by destination country, with weight, USD value and shipment count for each country. | [variable (reference: $0.016)](https://sandbaseai.github.io/cli/?model=tendata%2Ftrade%2Fdestination-countries#inspect) |
| [`tendata/trade/exporter-names`](../models/tendata/trade/exporter-names.md) | List the names of exporters that match a customs trade query, without aggregates, as a low-cost way to build a supplier list. | [variable (reference: $0.0016)](https://sandbaseai.github.io/cli/?model=tendata%2Ftrade%2Fexporter-names#inspect) |
| [`tendata/trade/exporters`](../models/tendata/trade/exporters.md) | Rank exporters that match a customs trade query (HS code, product, countries, ports, date window), with aggregated weight, USD value and… | [variable (reference: $0.019)](https://sandbaseai.github.io/cli/?model=tendata%2Ftrade%2Fexporters#inspect) |
| [`tendata/trade/exporters-summary`](../models/tendata/trade/exporters-summary.md) | Get one aggregate summary of the exporters that match a customs trade query: exporter count, total weight, USD value and shipments. | [variable (reference: $0.064)](https://sandbaseai.github.io/cli/?model=tendata%2Ftrade%2Fexporters-summary#inspect) |
| [`tendata/trade/hs-codes`](../models/tendata/trade/hs-codes.md) | Break down the customs records that match a trade query by HS code, with weight, USD value and shipment count for each code. | [variable (reference: $0.016)](https://sandbaseai.github.io/cli/?model=tendata%2Ftrade%2Fhs-codes#inspect) |
| [`tendata/trade/importer-names`](../models/tendata/trade/importer-names.md) | List the names of importers that match a customs trade query, without aggregates, as a low-cost way to build a prospect list. | [variable (reference: $0.0016)](https://sandbaseai.github.io/cli/?model=tendata%2Ftrade%2Fimporter-names#inspect) |
| [`tendata/trade/importers`](../models/tendata/trade/importers.md) | Rank importers that match a customs trade query (HS code, product, countries, ports, date window), with aggregated weight, USD value and… | [variable (reference: $0.019)](https://sandbaseai.github.io/cli/?model=tendata%2Ftrade%2Fimporters#inspect) |
| [`tendata/trade/importers-summary`](../models/tendata/trade/importers-summary.md) | Get one aggregate summary of the importers that match a customs trade query: importer count, total weight, USD value and shipments. | [variable (reference: $0.064)](https://sandbaseai.github.io/cli/?model=tendata%2Ftrade%2Fimporters-summary#inspect) |
| [`tendata/trade/origin-countries`](../models/tendata/trade/origin-countries.md) | Break down the customs records that match a trade query by country of origin, with weight, USD value and shipment count for each country. | [variable (reference: $0.016)](https://sandbaseai.github.io/cli/?model=tendata%2Ftrade%2Forigin-countries#inspect) |
| [`tendata/trade/record-count`](../models/tendata/trade/record-count.md) | Count the customs records that match a trade query before paying for rows, to check that filters are narrow enough. | [$0 per run](https://sandbaseai.github.io/cli/?model=tendata%2Ftrade%2Frecord-count#inspect) |
| [`tendata/trade/volume-trend`](../models/tendata/trade/volume-trend.md) | Get the weight, USD value and shipment count of the customs records that match a trade query for each month or year in the date window. | [variable (reference: $0.019)](https://sandbaseai.github.io/cli/?model=tendata%2Ftrade%2Fvolume-trend#inspect) |

## Quick start

[Preview `tendata/company/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tendata%2Fcompany%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tendata/company/search", "name": "apple", "pageNo": 1, "pageSize": 3}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
