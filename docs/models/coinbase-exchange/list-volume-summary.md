# Coinbase Exchange List Volume Summary API: pricing, parameters and code examples

`coinbase-exchange/list-volume-summary` · data API · Coinbase Exchange · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Rank or screen markets by volume, or check whether a pair trades on the spot book, RFQ or conversions.

## Pricing

- **$0.01 per call** (USD)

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

24-hour and 30-day traded volume for every Coinbase Exchange market (`GET /products/volume-summary`, ~3100 rows including RFQ-only and conversion markets), with client-side filters on market type, base/quote currency and a free-text match, sorted by id and paged.

### When to use

Rank or screen markets by volume, or check whether a pair trades on the spot book, RFQ or conversions.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 5,
  "markets": [
    {
      "base_currency": "BTC",
      "conversion_volume_24hour": "0",
      "conversion_volume_30day": "0",
      "display_name": "BTC-EUR",
      "id": "BTC-EUR",
      "market_types": [
        "spot"
      ],
      "quote_currency": "EUR",
      "rfq_volume_24hour": "6.386197",
      "rfq_volume_30day": "226.455482",
      "spot_volume_24hour": "206.26514919",
      "spot_volume_30day": "7280.79231347"
    }
  ],
  "next_offset": null,
  "observed_at_ms": 1790268854011,
  "query": {
    "base_currency": "BTC",
    "limit": 10,
    "market_type": "spot",
    "offset": 0,
    "query": null,
    "quote_currency": null
  },
  "source_url": "https://api.exchange.coinbase.com/products/volume-summary",
  "total_count": 5
}
```

### Notes

- Data comes from Coinbase Exchange and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coinbase-exchange/list-volume-summary.json`](../../../catalog/models/coinbase-exchange/list-volume-summary.json) · Store page: https://www.sandbase.ai/model/coinbase-exchange/list-volume-summary
