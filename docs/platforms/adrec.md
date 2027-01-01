# ADREC API: 6 endpoints with pricing and code examples

Call 6 ADREC endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`adrec-gov-ae/list-lookup`](../models/adrec-gov-ae/list-lookup.md) | Get exact filter values before calling search_sales, sales_statistics, rent_statistics or price_index; district, community, project and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=adrec-gov-ae%2Flist-lookup#inspect) |
| [`adrec-gov-ae/market-headline`](../models/adrec-gov-ae/market-headline.md) | A quick market snapshot before drilling into search_sales, sales_statistics, rent_statistics or price_index. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=adrec-gov-ae%2Fmarket-headline#inspect) |
| [`adrec-gov-ae/price-index`](../models/adrec-gov-ae/price-index.md) | Price-level trends for an area rather than individual transactions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=adrec-gov-ae%2Fprice-index#inspect) |
| [`adrec-gov-ae/rent-statistics`](../models/adrec-gov-ae/rent-statistics.md) | Rental market trends and rent-vs-sale comparisons for an area or segment. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=adrec-gov-ae%2Frent-statistics#inspect) |
| [`adrec-gov-ae/sales-statistics`](../models/adrec-gov-ae/sales-statistics.md) | Market-level trends over time. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=adrec-gov-ae%2Fsales-statistics#inspect) |
| [`adrec-gov-ae/search-sales`](../models/adrec-gov-ae/search-sales.md) | Transaction-level sales evidence for an area, project or property segment. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=adrec-gov-ae%2Fsearch-sales#inspect) |

## Quick start

[Preview `adrec-gov-ae/list-lookup` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=adrec-gov-ae%2Flist-lookup) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adrec-gov-ae/list-lookup", "lookup": "municipalities"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
