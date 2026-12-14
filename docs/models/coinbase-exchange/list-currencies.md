# Coinbase Exchange List Currencies API: pricing, parameters and code examples

`coinbase-exchange/list-currencies` · data API · Coinbase Exchange · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find a currency id, or list every online crypto or fiat currency.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Returns a paginated list of all cryptocurrency and fiat currencies known to Coinbase Exchange, along with their status, precision limits, and network details. Requests accept optional parameters to filter by status, currency type, or a free-text search string across currency names and identifiers.

### Use cases

- Look up a specific currency ID by searching its name or ticker symbol.
- Filter and retrieve all currently active crypto assets supported on the exchange.
- Retrieve minimum order sizes and maximum precision constraints for transaction validation.
- Inspect default blockchain networks and total supported network counts for supported assets.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 100,
  "currencies": [
    {
      "convertible_to": [],
      "default_network": "ethereum",
      "display_name": "00",
      "id": "00",
      "max_precision": "0.00000001",
      "min_size": "0.00000001",
      "name": "00 Token",
      "network_count": 1,
      "status": "online",
      "type": "crypto",
      "url": "https://api.exchange.coinbase.com/currencies/00"
    }
  ],
  "next_offset": 100,
  "observed_at_ms": 1797196851848,
  "query": {
    "limit": 100,
    "offset": 0,
    "query": null,
    "status": "all",
    "type": null
  },
  "source_url": "https://api.exchange.coinbase.com/currencies",
  "total_count": 517
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of currency records returned in the current response page. |
| `total_count` | Total number of currencies matching the query criteria across all pages. |
| `next_offset` | The offset value to provide in the subsequent request to retrieve the next page of results, or null if no further pages exist. |
| `observed_at_ms` | Unix timestamp in milliseconds when the currency snapshot was retrieved. |
| `currencies[].id` | Unique currency identifier code, such as '1INCH' or 'BTC'. |
| `currencies[].name` | Full name of the currency. |
| `currencies[].status` | Current operational status of the currency on the exchange, such as 'online'. |
| `currencies[].type` | Asset classification, such as 'crypto' or 'fiat'. |
| `currencies[].max_precision` | Smallest fractional increment permitted for quotes and balances, represented as a decimal string. |
| `currencies[].default_network` | The default blockchain network used for transfer and settlement, such as 'ethereum'. |

### Notes

- Pagination uses `limit` and `offset`; supply the `next_offset` value from the response into the next request's `offset` parameter to fetch subsequent pages.
- The `query` parameter performs a case-insensitive substring match on `id`, `name`, and `display_name`.
- To inspect the complete breakdown of supported blockchain networks for a specific asset, use [coinbase-exchange/get-currency](/apis/coinbase-exchange/get-currency).
- Data comes from Coinbase Exchange and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coinbase-exchange/list-currencies.json`](../../../catalog/models/coinbase-exchange/list-currencies.json) · Store page: https://www.sandbase.ai/model/coinbase-exchange/list-currencies
