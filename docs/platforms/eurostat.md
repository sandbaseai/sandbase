# Eurostat API: 7 endpoints with pricing and code examples

Call 7 Eurostat endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`eurostat/city-price-parities`](../models/eurostat/city-price-parities.md) | The 'how expensive is EU city X relative to Brussels' question at half-year granularity. | about $0.01 per call |
| [`eurostat/get-dataset`](../models/eurostat/get-dataset.md) | After search_datasets, to learn which dimensions and codes a dataset accepts before calling query_data. | about $0.01 per call |
| [`eurostat/goods-trade-by-product`](../models/eurostat/goods-trade-by-product.md) | Questions like 'EU imports of HS 8541 from China by month this year' or 'German exports of HS 870380 to the US since January'. | about $0.01 per call |
| [`eurostat/industrial-production-by-product`](../models/eurostat/industrial-production-by-product.md) | Questions like 'EU production value of plastic packaging by country' or 'how many tonnes of polyethylene bags did Italy produce in 2024'. | about $0.01 per call |
| [`eurostat/price-level-indices`](../models/eurostat/price-level-indices.md) | The 'how expensive is country X relative to the EU' question. | about $0.01 per call |
| [`eurostat/query-data`](../models/eurostat/query-data.md) | Any dataset code from search_datasets once get_dataset has shown its dimensions and codes. | about $0.01 per call |
| [`eurostat/search-datasets`](../models/eurostat/search-datasets.md) | Start here to find a dataset code (for example 'price level indices' -> prc_ppp_ind_1, tec00120) before calling get_dataset or query_data. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eurostat/city-price-parities"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
