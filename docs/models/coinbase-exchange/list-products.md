# Coinbase Exchange List Products API: pricing, parameters and code examples

`coinbase-exchange/list-products` · data API · Coinbase Exchange · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find the `product_id` (e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coinbase-exchange/list-products"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coinbase-exchange/list-products', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("coinbase-exchange/list-products", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "coinbase-exchange/list-products", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/coinbase-exchange/list-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Rows per page (client-side paging; the exchange returns the whole list).  |
| `query` | string |  | Case-insensitive substring match on the id, display name, base or quote currency.  |
| `offset` | number |  | Rows to skip; use `next_offset` from the previous page.  |
| `status` | string |  | Filter on the exchange status; `all` includes delisted pairs.  |
| `base_currency` | string |  | Currency code, e.g. `USD`, `BTC`. Case-insensitive. Pattern: ^[A-Za-z0-9]{1,20}$.  |
| `quote_currency` | string |  | Currency code, e.g. `USD`, `BTC`. Case-insensitive. Pattern: ^[A-Za-z0-9]{1,20}$.  |

## Details

This API lists all trading pairs available on Coinbase Exchange along with their order book rules, tick increments, and trading statuses. It accepts optional filter parameters such as base currency, quote currency, trading status, a free-text search query, and pagination controls. Use this endpoint to discover valid market identifiers needed to query other market data endpoints.

### Use cases

- Look up valid product identifiers like BTC-USD to query ticker and order book endpoints.
- Filter markets by quote currency to find all pairs denominated in EUR or USD.
- Check order sizing rules like base increment, quote increment, and minimum market funds before placing trades.
- Identify active versus delisted pairs by filtering on the trading status field.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coinbase-exchange/list-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `base_currency` | string | No | Currency code, e.g. `USD`, `BTC`. Case-insensitive. Pattern: ^[A-Za-z0-9]{1,20}$. |
| `limit` | number | No | Rows per page (client-side paging; the exchange returns the whole list). |
| `offset` | number | No | Rows to skip; use `next_offset` from the previous page. |
| `query` | string | No | Case-insensitive substring match on the id, display name, base or quote currency. |
| `quote_currency` | string | No | Currency code, e.g. `USD`, `BTC`. Case-insensitive. Pattern: ^[A-Za-z0-9]{1,20}$. |
| `status` | string | No | Filter on the exchange status; `all` includes delisted pairs. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 100,
  "next_offset": 100,
  "observed_at_ms": 1797196851441,
  "products": [
    {
      "auction_mode": false,
      "base_currency": "00",
      "base_increment": "0.01",
      "cancel_only": false,
      "display_name": "00-USD",
      "fx_stablecoin": false,
      "high_bid_limit_percentage": null,
      "id": "00-USD",
      "limit_only": true,
      "margin_enabled": false,
      "max_slippage_percentage": "0.03000000",
      "min_market_funds": "1",
      "post_only": false,
      "quote_currency": "USD",
      "quote_increment": "0.00000001",
      "status": "online",
      "status_message": null,
      "trading_disabled": false,
      "url": "https://api.exchange.coinbase.com/products/00-USD"
    }
  ],
  "query": {
    "base_currency": null,
    "limit": 100,
    "offset": 0,
    "query": null,
    "quote_currency": null,
    "status": "all"
  },
  "source_url": "https://api.exchange.coinbase.com/products",
  "total_count": 847
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of product records returned in the current page. |
| `next_offset` | The offset value to pass into the next request to retrieve the subsequent page of results. |
| `total_count` | The total number of products matching the applied filter criteria. |
| `products[].id` | The unique product trading pair identifier, such as '1INCH-EUR'. |
| `products[].base_increment` | The minimum order size unit for the base currency as a decimal string. |
| `products[].quote_increment` | The smallest price tick size for the quote currency as a decimal string. |
| `products[].min_market_funds` | The minimum order value required in quote currency funds to place a market order. |
| `products[].status` | The operational state of the product, such as 'online' or 'delisted'. |
| `products[].trading_disabled` | A boolean indicating whether active trading is currently suspended for this pair. |

### Notes

- Use the returned `id` values with endpoints like [coinbase-exchange/get-ticker](/apis/coinbase-exchange/get-ticker) or [coinbase-exchange/get-order-book](/apis/coinbase-exchange/get-order-book).
- Pagination uses `limit` and `offset`; supply the `next_offset` value from the response to fetch subsequent pages.
- Set the `status` filter parameter to `all` to include inactive and delisted markets in the output.
- Data comes from Coinbase Exchange and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coinbase-exchange/list-products.json`](../../../catalog/models/coinbase-exchange/list-products.json) · Store page: https://www.sandbase.ai/model/coinbase-exchange/list-products
