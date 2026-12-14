# StockX Get Price Levels API: pricing, parameters and code examples

`stockx/get-price-levels` · data API · StockX · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Market depth for a product or one size variant.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stockx/get-price-levels", "id": "019f14f1-e446-70d3-b6e6-ab3eda37e02e"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stockx/get-price-levels', {'id': '019f14f1-e446-70d3-b6e6-ab3eda37e02e'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("stockx/get-price-levels", {
  "id": "019f14f1-e446-70d3-b6e6-ab3eda37e02e"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "stockx/get-price-levels", sandbase.Params{
	"id": "019f14f1-e446-70d3-b6e6-ab3eda37e02e",
})
```

Same call via the path form: `POST /v1/api/stockx/get-price-levels` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Product urlKey (the slug in https://stockx.com/{urlKey}) or product UUID. Pattern: ^[a-z0-9][a-z0-9-]{1,199}$.  |
| `page` | number |  | 1-based page index.  |
| `limit` | number |  | Levels per page (the web app asks for 20).  |
| `country` | string |  | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified.  |
| `variant_id` | string |  | Size variant UUID from get_product; restricts the levels to that size. Pattern: ^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$.  |
| `transaction_type` | string |  | Transaction type.  |

## Details

The StockX Get Price Levels API retrieves the active order book for a product or specific size variant, detailing open asks (sell offers) or bids (buy offers) along with order counts at each tier. It requires a product identifier (UUID or URL slug) and supports optional filters for transaction type, country market, and size variant UUID.

### Use cases

- Analyzing market depth and order concentration across different price points for a product.
- Evaluating supply liquidity for a specific shoe or apparel size prior to setting listing prices.
- Tracking open buy bids to identify immediate liquidity and calculate potential margins.
- Identifying how many units at each price level qualify for expedited StockX Flex fulfillment.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stockx/get-price-levels" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "019f14f1-e446-70d3-b6e6-ab3eda37e02e"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified. |
| `id` | string | Yes | Product urlKey (the slug in https://stockx.com/{urlKey}) or product UUID. Pattern: ^[a-z0-9][a-z0-9-]{1,199}$. |
| `limit` | number | No | Levels per page (the web app asks for 20). |
| `page` | number | No | 1-based page index. |
| `transaction_type` | string | No | Transaction type. |
| `variant_id` | string | No | Size variant UUID from get_product; restricts the levels to that size. Pattern: ^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "country": "US",
  "currency": "USD",
  "levels": [
    {
      "amount": 249,
      "available_for_flex": true,
      "count": 4,
      "size": "8",
      "variant_id": "019f14f2-199c-70dc-af3f-15b4ba10571e"
    }
  ],
  "limit": 20,
  "next_page": 2,
  "observed_at_ms": 1797262258740,
  "page": 1,
  "product_id": "019f14f1-e446-70d3-b6e6-ab3eda37e02e",
  "resolved_id": "019f14f1-e446-70d3-b6e6-ab3eda37e02e",
  "transaction_type": "ASK",
  "variant_id": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `country` | Two-letter market country code determining the regional catalog and currency (e.g., US). |
| `currency` | Three-letter ISO currency code corresponding to the price amounts (e.g., USD). |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the price level snapshot was taken. |
| `transaction_type` | Order book side displayed, either ASK for sell orders or BID for buy orders. |
| `levels[].amount` | The listing or bidding price at this specific order book level in the returned currency. |
| `levels[].count` | Number of open orders available at this exact price level and size. |
| `levels[].size` | The product size label associated with this price level. |
| `levels[].variant_id` | UUID identifying the specific product size variant. |
| `levels[].available_for_flex` | Boolean indicating whether items at this price level qualify for StockX Flex fulfillment. |
| `next_page` | 1-based index for the subsequent page of price levels, or null if on the final page. |

### Notes

- Pass a product UUID or URL slug in id; to limit results to one size, supply variant_id retrieved from [stockx/get-product](/apis/stockx/get-product).
- Set transaction_type to ASK for listing/sell depth or BID for offer/buy depth.
- Paginate using the page parameter and continue requesting while next_page is non-null.
- The country parameter defaults to US (pricing in USD), with GB supported for GBP pricing.
- Data comes from StockX and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stockx/get-price-levels.json`](../../../catalog/models/stockx/get-price-levels.json) · Store page: https://www.sandbase.ai/model/stockx/get-price-levels
