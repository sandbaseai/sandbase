# Coinbase Exchange Get Ticker API: pricing, parameters and code examples

`coinbase-exchange/get-ticker` · data API · Coinbase Exchange · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Current price and 24h range of a pair; poll it instead of the order book when you only need best bid/ask.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coinbase-exchange/get-ticker", "product_id": "BASE-QUOTE"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coinbase-exchange/get-ticker', {'product_id': 'BASE-QUOTE'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("coinbase-exchange/get-ticker", {
  "product_id": "BASE-QUOTE"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "coinbase-exchange/get-ticker", sandbase.Params{
	"product_id": "BASE-QUOTE",
})
```

Same call via the path form: `POST /v1/api/coinbase-exchange/get-ticker` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `product_id` | string | yes | Trading pair id `BASE-QUOTE` as listed by `list_products`, e.g. `BTC-USD`, `USELESS-USD`. Case-insensitive; the canonical upper-case id is returned. Pattern: ^[A-Za-z0-9]{1,20}-[A-Za-z0-9]{1,20}$.  |

## Details

Market snapshot for one trading pair: last trade price, size, id and time, best bid and ask and 24h volume (`GET /products/{product_id}/ticker`) together with the 24h/30d statistics (`GET /products/{product_id}/stats`: open, high, low, last, volume). Prices and sizes are decimal strings in the pair's quote and base currency.

### When to use

Current price and 24h range of a pair; poll it instead of the order book when you only need best bid/ask.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coinbase-exchange/get-ticker" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "BASE-QUOTE"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | Yes | Trading pair id `BASE-QUOTE` as listed by `list_products`, e.g. `BTC-USD`, `USELESS-USD`. Case-insensitive; the canonical upper-case id is returned. Pattern: ^[A-Za-z0-9]{1,20}-[A-Za-z0-9]{1,20}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ask": "84528.11",
  "bid": "84525.99",
  "observed_at_ms": 1790268797121,
  "price": "84525.99",
  "product_id": "BTC-USD",
  "rfq_volume": "44.427295",
  "size": "0.00000054",
  "source_url": "https://api.exchange.coinbase.com/products/BTC-USD/ticker",
  "stats": {
    "high": "84929.78",
    "last": "84510.6",
    "low": "82708.96",
    "open": "84030.1",
    "rfq_volume_24hour": "44.406101",
    "rfq_volume_30day": "3072.450663",
    "volume": "7401.34907045",
    "volume_30day": "192387.3321936"
  },
  "stats_url": "https://api.exchange.coinbase.com/products/BTC-USD/stats",
  "time": "2026-09-24T16:53:16.482700292Z",
  "trade_id": 1097948756,
  "volume": "7384.66321691"
}
```

### Notes

- Data comes from Coinbase Exchange and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coinbase-exchange/get-ticker.json`](../../../catalog/models/coinbase-exchange/get-ticker.json) · Store page: https://www.sandbase.ai/model/coinbase-exchange/get-ticker
