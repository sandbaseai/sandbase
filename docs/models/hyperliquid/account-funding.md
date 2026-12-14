# Hyperliquid Account Funding API: pricing, parameters and code examples

`hyperliquid/account-funding` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Realized funding for a trader or vault.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/account-funding", "address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/account-funding', {'address_param': '0xdfc24b077bc1425ad1dea75bcb6f8158e10df303'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("hyperliquid/account-funding", {
  "address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "hyperliquid/account-funding", sandbase.Params{
	"address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303",
})
```

Same call via the path form: `POST /v1/api/hyperliquid/account-funding` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | next_cursor from the previous page: the millisecond start time of the next page. return it instead of start_time with the same other inputs. Pattern: ^[0-9]{1,16}$.  |
| `end_time` | number |  | Window end, unix milliseconds (inclusive). Defaults to now.  |
| `start_time` | number |  | Window start, unix milliseconds (inclusive). Either start_time or cursor is required.  |
| `address_param` | string | yes | 0x-prefixed 40-hex address (user, sub-account or vault). Case-insensitive; normalized to lowercase in the output. Pattern: ^0x[0-9a-fA-F]{40}$.  |

## Details

The Hyperliquid Account Funding API returns the historical funding payments an address paid or received across perpetual positions, ordered chronologically from oldest to newest. Requests require a 0x-prefixed account address and either a start timestamp in Unix milliseconds or a cursor from a previous page. You can optionally supply an end timestamp to restrict the query window.

### Use cases

- Calculating net realized funding costs or income for an account over a specific accounting period.
- Auditing vault cash flows to isolate funding fee impact from trade execution profits and losses.
- Verifying historical funding disbursements against account balance movements alongside [Hyperliquid Account Ledger](/apis/hyperliquid/account-ledger).
- Analyzing historical position carrying costs across specific perpetual market regimes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/account-funding" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303", "start_time": 1787529600000}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `address_param` | string | Yes | 0x-prefixed 40-hex address (user, sub-account or vault). Case-insensitive; normalized to lowercase in the output. Pattern: ^0x[0-9a-fA-F]{40}$. |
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
  "next_cursor": null,
  "observed_at_ms": 1797263041065,
  "rows": [],
  "start_time": 1787529600000
}
```

### Response fields

| Field | Meaning |
|---|---|
| `address` | The queried account, sub-account, or vault address normalized to lowercase 40-character hex with a 0x prefix. |
| `count` | The number of funding payment records returned in the current response page. |
| `end_time` | The inclusive end timestamp of the query window in Unix milliseconds, or null if defaulted to the current time. |
| `next_cursor` | The millisecond start time cursor to supply in the cursor parameter for the next page, or null if no further records exist. |
| `observed_at_ms` | The Unix timestamp in milliseconds when the API processed the request. |
| `rows` | A list of individual funding payment events occurring within the requested time range. |
| `start_time` | The inclusive start timestamp of the query window in Unix milliseconds. |

### Notes

- Addresses must be 40-character hex strings prefixed with 0x; inputs are case-insensitive and normalized to lowercase in the response.
- Pagination is handled by passing the string value from next_cursor as the cursor query parameter with the same address and end_time inputs.
- If no funding events occurred in the requested window, rows returns an empty array, count returns 0, and next_cursor is null.
- To track market-wide historical funding rates rather than realized account-level payments, query [Hyperliquid Funding History](/apis/hyperliquid/funding-history).
- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/account-funding.json`](../../../catalog/models/hyperliquid/account-funding.json) · Store page: https://www.sandbase.ai/model/hyperliquid/account-funding
