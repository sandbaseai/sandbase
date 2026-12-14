# Coinbase Exchange List Trades API: pricing, parameters and code examples

`coinbase-exchange/list-trades` · data API · Coinbase Exchange · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Tick-level trade history; walk `next_after` backwards for a backfill, or poll with `before` set to the newest trade id you have.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coinbase-exchange/list-trades", "product_id": "BASE-QUOTE"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coinbase-exchange/list-trades', {'product_id': 'BASE-QUOTE'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("coinbase-exchange/list-trades", {
  "product_id": "BASE-QUOTE"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "coinbase-exchange/list-trades", sandbase.Params{
	"product_id": "BASE-QUOTE",
})
```

Same call via the path form: `POST /v1/api/coinbase-exchange/list-trades` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `after` | number |  | Return trades with an id lower than this (older). Use `next_after` from the previous page. Mutually exclusive with `before`.  |
| `limit` | number |  | Trades per page.  |
| `before` | number |  | Return trades with an id higher than this (newer). Mutually exclusive with `after`.  |
| `product_id` | string | yes | Trading pair id `BASE-QUOTE` as listed by `list_products`, e.g. `BTC-USD`, `USELESS-USD`. Case-insensitive; the canonical upper-case id is returned. Pattern: ^[A-Za-z0-9]{1,20}-[A-Za-z0-9]{1,20}$.  |

## Details

Recent trades for one trading pair (`GET /products/{product_id}/trades`), newest first, up to 1000 per page. Cursor pagination follows the exchange's `cb-after`/`cb-before` headers: pass `after` (a trade id) to get older trades, `before` to get newer ones. `next_after` is the cursor for the next older page.

### When to use

Tick-level trade history; walk `next_after` backwards for a backfill, or poll with `before` set to the newest trade id you have.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coinbase-exchange/list-trades" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "BASE-QUOTE"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `after` | number | No | Return trades with an id lower than this (older). Use `next_after` from the previous page. Mutually exclusive with `before`. |
| `before` | number | No | Return trades with an id higher than this (newer). Mutually exclusive with `after`. |
| `limit` | number | No | Trades per page. |
| `product_id` | string | Yes | Trading pair id `BASE-QUOTE` as listed by `list_products`, e.g. `BTC-USD`, `USELESS-USD`. Case-insensitive; the canonical upper-case id is returned. Pattern: ^[A-Za-z0-9]{1,20}-[A-Za-z0-9]{1,20}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "after": null,
  "before": null,
  "count": 5,
  "limit": 5,
  "newest_before": 1097948935,
  "next_after": 1097948931,
  "observed_at_ms": 1790268831436,
  "product_id": "BTC-USD",
  "source_url": "https://api.exchange.coinbase.com/products/BTC-USD/trades?limit=5",
  "trades": [
    {
      "price": "84497.16000000",
      "side": "buy",
      "size": "0.00000024",
      "time": "2026-09-24T16:53:46.462964Z",
      "trade_id": 1097948935
    }
  ]
}
```

### Notes

- Data comes from Coinbase Exchange and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coinbase-exchange/list-trades.json`](../../../catalog/models/coinbase-exchange/list-trades.json) · Store page: https://www.sandbase.ai/model/coinbase-exchange/list-trades
