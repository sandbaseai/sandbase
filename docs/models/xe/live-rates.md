# XE Currency Live Rates API: pricing, parameters and code examples

`xe/live-rates` · data API · XE · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Many rates against one base in one call.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xe/live-rates"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xe/live-rates', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("xe/live-rates", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "xe/live-rates", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/xe/live-rates` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `base` | string |  | Base currency code. Default USD.  |
| `quotes` | array |  | Only these quote currencies, in this order. Each must be a code XE posts.  |

## Details

This API returns mid-market exchange rates and their inverse values against a specified base currency. It accepts an optional base currency code and an optional list of quote currencies to filter and order the results. The response covers over 200 currency codes, including fiat, metals, and cryptocurrencies.

### Use cases

- Updating product catalog prices across multiple regional currencies from a single primary store currency.
- Displaying live multi-currency reference boards on financial dashboards.
- Converting multi-currency portfolio balances into a single accounting currency at the current mid-market rate.
- Periodically synchronizing internal exchange rate tables in ERP and billing systems.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xe/live-rates" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `base` | string | No | Base currency code. Default USD. |
| `quotes` | array<string> | No | Only these quote currencies, in this order. Each must be a code XE posts. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "base": "USD",
  "count": 226,
  "observed_at_ms": 1797197077339,
  "rate_timestamp": "2026-12-13T15:32:00Z",
  "rate_timestamp_ms": 1797175920000,
  "rates": [
    {
      "currency": "ADA",
      "inverse": 0.12380144970653281,
      "rate": 8.077449839
    }
  ],
  "source_url": "https://www.xe.com/en-us/currencyconverter/convert/?Amount=1&From=USD&To=EUR"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `base` | The currency code against which all quoted exchange rates are calculated. |
| `count` | The total number of currency rate objects returned in the rates array. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the rates were fetched. |
| `rate_timestamp` | The ISO 8601 UTC timestamp indicating when the mid-market rate was recorded. |
| `rate_timestamp_ms` | The publication timestamp of the rates represented as a Unix epoch in milliseconds. |
| `rates[].currency` | The identifier or code of the quote currency, metal, or cryptocurrency. |
| `rates[].rate` | The units of the quote currency equivalent to one unit of the base currency. |
| `rates[].inverse` | The units of the base currency equivalent to one unit of the quote currency. |
| `source_url` | The reference URL corresponding to the base rate conversion lookup. |

### Notes

- The base parameter defaults to USD if not provided in the request.
- Supply an array of currency codes in the quotes parameter to limit the response to specific currencies in that explicit order.
- For converting a single currency pair with additional spread or range statistics, use [xe/convert](/apis/xe/convert).
- To look up the full list of supported fiat, cryptocurrency, and metal identifiers, refer to [xe/list-currencies](/apis/xe/list-currencies).
- Data comes from XE Currency and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xe/live-rates.json`](../../../catalog/models/xe/live-rates.json) · Store page: https://www.sandbase.ai/model/xe/live-rates
