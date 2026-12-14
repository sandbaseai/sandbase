# XE Currency Convert API: pricing, parameters and code examples

`xe/convert` · data API · XE · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

A single pair's current rate or a converted amount.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xe/convert", "from": "USD", "to": "BRL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xe/convert', {'from': 'USD', 'to': 'BRL'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("xe/convert", {
  "from": "USD",
  "to": "BRL"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "xe/convert", sandbase.Params{
	"from": "USD",
	"to": "BRL",
})
```

Same call via the path form: `POST /v1/api/xe/convert` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string | yes | Target currency code.  |
| `from` | string | yes | Source currency code (USD, EUR, BTC). Case-insensitive.  |
| `amount` | number |  | Amount of `from` to convert. Default 1.  |

## Details

Convert an amount between two currencies at XE's live mid-market rate. Returns the rate (units of `to` per 1 `from`), its inverse, the converted amount, the rate's timestamp, and XE's 7/30/90-day statistics for the pair (high, low, average, standard deviation, volatility, data points); `stats` is null when the page carries none for the pair. Codes are ISO 4217 or XE's crypto/metal tickers (BTC, XAU).

### When to use

A single pair's current rate or a converted amount. For many quotes against one base use live_rates; for a past date use historical_table.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xe/convert" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"from": "USD", "to": "BRL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `amount` | number | No | Amount of `from` to convert. Default 1. |
| `from` | string | Yes | Source currency code (USD, EUR, BTC). Case-insensitive. |
| `to` | string | Yes | Target currency code. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "amount": 1000,
  "converted_amount": 5219.963208,
  "from": "USD",
  "inverse_rate": 0.19157223147998861,
  "observed_at_ms": 1791138120798,
  "rate": 5.219963208,
  "rate_timestamp": "2026-10-04T14:45:00Z",
  "rate_timestamp_ms": 1791125100000,
  "source_url": "https://www.xe.com/en-us/currencyconverter/convert/?Amount=1000&From=USD&To=BRL",
  "stats": {
    "last_30_days": {
      "average": 5.1503407151,
      "data_points": 31,
      "high": 5.2246094836,
      "high_at": "2026-10-02T00:00:00Z",
      "low": 5.0869593613,
      "low_at": "2026-09-09T00:00:00Z",
      "standard_deviation": 0.0406625445,
      "volatility": 0.4324101861
    },
    "last_7_days": {
      "average": 5.2050907415,
      "data_points": 8,
      "high": 5.2246094836,
      "high_at": "2026-10-02T00:00:00Z",
      "low": 5.1805939821,
      "low_at": "2026-10-01T00:00:00Z",
      "standard_deviation": 0.0182912784,
      "volatility": 0.5016835735
    },
    "last_90_days": {
      "average": 5.140225995,
      "data_points": 91,
      "high": 5.2246094836,
      "high_at": "2026-10-02T00:00:00Z",
      "low": 5.0671002363,
      "low_at": "2026-07-23T00:00:00Z",
      "standard_deviation": 0.0434592205,
      "volatility": 0.4746809046
    }
  },
  "to": "BRL"
}
```

### Notes

- Data comes from XE Currency and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xe/convert.json`](../../../catalog/models/xe/convert.json) · Store page: https://www.sandbase.ai/model/xe/convert
