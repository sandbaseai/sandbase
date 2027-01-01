# Eurostat API: 7 endpoints with pricing and code examples

Call 7 Eurostat endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`eurostat/city-price-parities`](../models/eurostat/city-price-parities.md) | The 'how expensive is EU city X relative to Brussels' question at half-year granularity. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=eurostat%2Fcity-price-parities#inspect) |
| [`eurostat/get-dataset`](../models/eurostat/get-dataset.md) | After search_datasets, to learn which dimensions and codes a dataset accepts before calling query_data. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=eurostat%2Fget-dataset#inspect) |
| [`eurostat/goods-trade-by-product`](../models/eurostat/goods-trade-by-product.md) | Questions like 'EU imports of HS 8541 from China by month this year' or 'German exports of HS 870380 to the US since January'. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=eurostat%2Fgoods-trade-by-product#inspect) |
| [`eurostat/industrial-production-by-product`](../models/eurostat/industrial-production-by-product.md) | Questions like 'EU production value of plastic packaging by country' or 'how many tonnes of polyethylene bags did Italy produce in 2024'. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=eurostat%2Findustrial-production-by-product#inspect) |
| [`eurostat/price-level-indices`](../models/eurostat/price-level-indices.md) | The 'how expensive is country X relative to the EU' question. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=eurostat%2Fprice-level-indices#inspect) |
| [`eurostat/query-data`](../models/eurostat/query-data.md) | Any dataset code from search_datasets once get_dataset has shown its dimensions and codes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=eurostat%2Fquery-data#inspect) |
| [`eurostat/search-datasets`](../models/eurostat/search-datasets.md) | Start here to find a dataset code (for example 'price level indices' -> prc_ppp_ind_1, tec00120) before calling get_dataset or query_data. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=eurostat%2Fsearch-datasets#inspect) |

## Quick start

[Preview `eurostat/city-price-parities` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=eurostat%2Fcity-price-parities) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eurostat/city-price-parities"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
