# Hyperliquid Account Fills API: pricing, parameters and code examples

`hyperliquid/account-fills` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Trade and liquidation history for an address.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/account-fills", "address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/account-fills', {'address_param': '0xdfc24b077bc1425ad1dea75bcb6f8158e10df303'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("hyperliquid/account-fills", {
  "address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "hyperliquid/account-fills", sandbase.Params{
	"address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303",
})
```

Same call via the path form: `POST /v1/api/hyperliquid/account-fills` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | next_cursor from the previous page: the millisecond start time of the next page. return it instead of start_time with the same other inputs. Pattern: ^[0-9]{1,16}$.  |
| `end_time` | number |  | Window end, unix milliseconds (inclusive). Defaults to now.  |
| `start_time` | number |  | Window start, unix milliseconds (inclusive). Either start_time or cursor is required.  |
| `address_param` | string | yes | 0x-prefixed 40-hex address (user, sub-account or vault). Case-insensitive; normalized to lowercase in the output. Pattern: ^0x[0-9a-fA-F]{40}$.  |
| `aggregate_by_time` | boolean |  | Combine partial fills of one order at the same time into one row, as the API offers.  |

## Details

This API returns trade execution history and per-event liquidation records for a Hyperliquid account, sub-account, or vault across a designated time window. It requires a 40-hex address (`address_param`) and either a starting Unix millisecond timestamp (`start_time`) or a pagination `cursor`. Results are sorted in chronological order with up to 2,000 fills per page.

### Use cases

- Auditing historical fill prices, quantities, and execution timestamps for an individual account or vault.
- Tracking liquidation events to extract liquidation mark prices and execution methods for a targeted address.
- Reconciling filled trade history against balance changes tracked in [hyperliquid/account-ledger](/apis/hyperliquid/account-ledger).
- Calculating trade volume and realized trading performance over customized historical intervals.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/account-fills" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303", "start_time": 1797100000000}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `address_param` | string | Yes | 0x-prefixed 40-hex address (user, sub-account or vault). Case-insensitive; normalized to lowercase in the output. Pattern: ^0x[0-9a-fA-F]{40}$. |
| `aggregate_by_time` | boolean | No | Combine partial fills of one order at the same time into one row, as the API offers. |
| `cursor` | string | No | next_cursor from the previous page: the millisecond start time of the next page. return it instead of start_time with the same other inputs. Pattern: ^[0-9]{1,16}$. |
| `end_time` | number | No | Window end, unix milliseconds (inclusive). Defaults to now. |
| `start_time` | number | No | Window start, unix milliseconds (inclusive). Either start_time or cursor is required. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "address": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303",
  "count": 0,
  "end_time": null,
  "fills": [],
  "liquidation_count": 0,
  "next_cursor": null,
  "observed_at_ms": 1797263043466,
  "start_time": 1797100000000
}
```

### Response fields

| Field | Meaning |
|---|---|
| `address` | The 40-hex account, sub-account, or vault address evaluated in the query, normalized to lowercase. |
| `count` | The total number of fill records returned in the current response page. |
| `end_time` | The upper boundary of the query time window in Unix milliseconds, or null if defaulted to the current time. |
| `liquidation_count` | The number of fills in the current response page that resulted from a liquidation event. |
| `next_cursor` | The millisecond start timestamp to pass as the cursor parameter for the next page, or null if no further records exist. |
| `observed_at_ms` | The Unix millisecond timestamp when the query was processed by the server. |
| `start_time` | The lower boundary of the query time window in Unix milliseconds. |

### Notes

- Queries require either `start_time` (Unix milliseconds) or `cursor` to define the start of the window; `end_time` is optional and defaults to the present time.
- To paginate through results, pass the string value from `next_cursor` into the `cursor` parameter on the subsequent request while maintaining the same query parameters.
- Setting `aggregate_by_time` to true consolidates multiple partial fills for the same order occurring at the exact same millisecond into a single row.
- To inspect open positions and asset balances rather than historical trade executions, refer to [hyperliquid/account](/apis/hyperliquid/account).
- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/account-fills.json`](../../../catalog/models/hyperliquid/account-fills.json) · Store page: https://www.sandbase.ai/model/hyperliquid/account-fills
