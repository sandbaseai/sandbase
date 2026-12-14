# CME Group API: 11 endpoints with pricing and code examples

Call 11 CME Group endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`cme-group/contract-specs`](../models/cme-group/contract-specs.md) | Use to understand a product found with product_search before reading its quotes or settlements. | about $0.01 per call |
| [`cme-group/fedwatch-meetings`](../models/cme-group/fedwatch-meetings.md) | Start here for market-implied probabilities of the next FOMC rate decision and the list of meeting dates to pass to… | about $0.01 per call |
| [`cme-group/fedwatch-probability-history`](../models/cme-group/fedwatch-probability-history.md) | Use for the probabilities of a specific meeting (take latest) or for how they evolved over time. | about $0.01 per call |
| [`cme-group/futures-quotes`](../models/cme-group/futures-quotes.md) | Use for the current futures strip behind FedWatch (product 305, 30 Day Fed Funds) or any other CME futures product id from product_search. | about $0.01 per call |
| [`cme-group/futures-settlements`](../models/cme-group/futures-settlements.md) | Use for official daily settlement prices of the Fed Funds or SOFR futures strip, or any CME futures product. | about $0.01 per call |
| [`cme-group/futures-volume`](../models/cme-group/futures-volume.md) | Use for liquidity and positioning in the Fed Funds or SOFR futures contracts FedWatch is derived from. | about $0.01 per call |
| [`cme-group/product-search`](../models/cme-group/product-search.md) | Start here to find the product_id for futures_quotes, futures_settlements, futures_volume and contract_specs. | about $0.01 per call |
| [`cme-group/sofr-rates`](../models/cme-group/sofr-rates.md) | Use for the SOFR benchmark levels alongside FedWatch probabilities. | about $0.01 per call |
| [`cme-group/trading-hours-by-product`](../models/cme-group/trading-hours-by-product.md) | When you need the open, close or reopen times of specific CME products on specific dates, including holiday schedules and historical dates. | about $0.01 per call |
| [`cme-group/trading-hours-holidays`](../models/cme-group/trading-hours-holidays.md) | To learn which dates are CME trading holidays and the asset_class_id / sub_group_id / exchange values for trading_hours_search. | about $0.01 per call |
| [`cme-group/trading-hours-search`](../models/cme-group/trading-hours-search.md) | To find CME products (including options, which product_search omits) and their trading hours for a date window in one call, or to discover… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cme-group/contract-specs", "product_id": 10}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
