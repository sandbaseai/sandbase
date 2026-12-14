# Coinbase Exchange List Volume Summary API: pricing, parameters and code examples

`coinbase-exchange/list-volume-summary` · data API · Coinbase Exchange · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Rank or screen markets by volume, or check whether a pair trades on the spot book, RFQ or conversions.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coinbase-exchange/list-volume-summary"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coinbase-exchange/list-volume-summary', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("coinbase-exchange/list-volume-summary", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "coinbase-exchange/list-volume-summary", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/coinbase-exchange/list-volume-summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Rows per page (client-side paging; the exchange returns the whole list).  |
| `query` | string |  | Case-insensitive substring match on the id, display name, base or quote currency.  |
| `offset` | number |  | Rows to skip; use `next_offset` from the previous page.  |
| `market_type` | string |  | Keep only markets whose `market_types` include this value.  |
| `base_currency` | string |  | Currency code, e.g. `USD`, `BTC`. Case-insensitive. Pattern: ^[A-Za-z0-9]{1,20}$.  |
| `quote_currency` | string |  | Currency code, e.g. `USD`, `BTC`. Case-insensitive. Pattern: ^[A-Za-z0-9]{1,20}$.  |

## Details

Returns 24-hour and 30-day trading volumes across all Coinbase Exchange markets, broken down by order book, RFQ, and conversion channels. All query parameters are optional, allowing client-side filtering by market type, currency pair, or text search, with offset-based pagination.

### Use cases

- Screen for high-liquidity trading pairs across 24-hour or 30-day trading windows.
- Verify whether a specific asset pair supports central limit order book spot trading or only RFQ conversions.
- Monitor shifts in trading activity between institutional RFQ blocks and standard spot order books.
- Filter active markets for a specific base or quote asset such as USD or BTC.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coinbase-exchange/list-volume-summary" \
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
| `market_type` | string | No | Keep only markets whose `market_types` include this value. |
| `offset` | number | No | Rows to skip; use `next_offset` from the previous page. |
| `query` | string | No | Case-insensitive substring match on the id, display name, base or quote currency. |
| `quote_currency` | string | No | Currency code, e.g. `USD`, `BTC`. Case-insensitive. Pattern: ^[A-Za-z0-9]{1,20}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 100,
  "markets": [
    {
      "base_currency": "00",
      "conversion_volume_24hour": "0",
      "conversion_volume_30day": "0",
      "display_name": "00-ACS",
      "id": "00-ACS",
      "market_types": [
        "rfq"
      ],
      "quote_currency": "ACS",
      "rfq_volume_24hour": "0",
      "rfq_volume_30day": "60.842693",
      "spot_volume_24hour": null,
      "spot_volume_30day": null
    }
  ],
  "next_offset": 100,
  "observed_at_ms": 1797196853490,
  "query": {
    "base_currency": null,
    "limit": 100,
    "market_type": null,
    "offset": 0,
    "query": null,
    "quote_currency": null
  },
  "source_url": "https://api.exchange.coinbase.com/products/volume-summary",
  "total_count": 3412
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of market records returned in the current response page. |
| `total_count` | The total number of available markets matching the requested filter criteria. |
| `next_offset` | The row offset value to pass into the next request to fetch the following page of results. |
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the volume snapshot was captured. |
| `markets[].id` | The unique market product identifier, formatted as base currency and quote currency separated by a hyphen. |
| `markets[].market_types[]` | Trading mechanisms supported by the market, such as rfq or spot. |
| `markets[].spot_volume_24hour` | Total trading volume on the central order book over the trailing 24 hours, or null if the market does not support spot trading. |
| `markets[].rfq_volume_30day` | Total request-for-quote volume executed over the trailing 30 days, represented as a numeric string. |
| `markets[].conversion_volume_24hour` | Total conversion trade volume executed over the trailing 24 hours, represented as a numeric string. |

### Notes

- Pagination uses `limit` and `offset`; supply the returned `next_offset` value to fetch subsequent pages.
- Volume fields return numeric strings or `null` when a specific execution channel (like spot order book) is unavailable for that pair.
- Currency parameters (`base_currency` and `quote_currency`) accept alphanumeric codes up to 20 characters and are case-insensitive.
- To retrieve order book state or individual trades for a discovered spot pair, use [coinbase-exchange/get-order-book](/apis/coinbase-exchange/get-order-book) or [coinbase-exchange/list-trades](/apis/coinbase-exchange/list-trades).
- Data comes from Coinbase Exchange and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coinbase-exchange/list-volume-summary.json`](../../../catalog/models/coinbase-exchange/list-volume-summary.json) · Store page: https://www.sandbase.ai/model/coinbase-exchange/list-volume-summary
