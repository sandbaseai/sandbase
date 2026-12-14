# Coinbase Exchange List Currencies API: pricing, parameters and code examples

`coinbase-exchange/list-currencies` · data API · Coinbase Exchange · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find a currency id, or list every online crypto or fiat currency.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coinbase-exchange/list-currencies"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coinbase-exchange/list-currencies', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("coinbase-exchange/list-currencies", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "coinbase-exchange/list-currencies", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/coinbase-exchange/list-currencies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `type` | string |  | Type.  |
| `limit` | number |  | Rows per page (client-side paging; the exchange returns the whole list).  |
| `query` | string |  | Case-insensitive substring match on the id, name or display name.  |
| `offset` | number |  | Rows to skip; use `next_offset` from the previous page.  |
| `status` | string |  | Status.  |

## Details

Currencies known to Coinbase Exchange (`GET /currencies`, ~500 crypto and fiat) with client-side filters on type, status and a free-text match on id or name, sorted by id and paged. Rows carry status, precision, default network and network count; `get_currency` has the networks.

### When to use

Find a currency id, or list every online crypto or fiat currency.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coinbase-exchange/list-currencies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Rows per page (client-side paging; the exchange returns the whole list). |
| `offset` | number | No | Rows to skip; use `next_offset` from the previous page. |
| `query` | string | No | Case-insensitive substring match on the id, name or display name. |
| `status` | string | No | Status. |
| `type` | string | No | Type. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 3,
  "currencies": [
    {
      "convertible_to": [],
      "default_network": "bitcoincash",
      "display_name": "BCH",
      "id": "BCH",
      "max_precision": "0.00000001",
      "min_size": "0.00000001",
      "name": "Bitcoin Cash",
      "network_count": 1,
      "status": "online",
      "type": "crypto",
      "url": "https://api.exchange.coinbase.com/currencies/BCH"
    }
  ],
  "next_offset": null,
  "observed_at_ms": 1790268870358,
  "query": {
    "limit": 100,
    "offset": 0,
    "query": "bitcoin",
    "status": "all",
    "type": null
  },
  "source_url": "https://api.exchange.coinbase.com/currencies",
  "total_count": 3
}
```

### Notes

- Data comes from Coinbase Exchange and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coinbase-exchange/list-currencies.json`](../../../catalog/models/coinbase-exchange/list-currencies.json) · Store page: https://www.sandbase.ai/model/coinbase-exchange/list-currencies
