# CME Group Sofr Rates API: pricing, parameters and code examples

`cme-group/sofr-rates` · data API · CME Group · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use for the SOFR benchmark levels alongside FedWatch probabilities.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cme-group/sofr-rates"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cme-group/sofr-rates', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cme-group/sofr-rates", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cme-group/sofr-rates", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/cme-group/sofr-rates` with the body above minus `model`.

## Details

This API provides Secured Overnight Financing Rate (SOFR) benchmark data, including CME Term SOFR fixings, compounded averages (30, 90, and 180 days), the daily SOFR index, and SOFR swap and SOFR-Fed Funds basis curves. It requires no request parameters and returns a set of recent business day observations and latest curve snapshots.

### Use cases

- Calculating floating interest payments for commercial loans tied to 1-month, 3-month, or 6-month Term SOFR fixings.
- Pricing interest rate swaps and evaluating SOFR versus Federal Funds basis spreads across tenors up to 3 years.
- Tracking compounded 30-, 90-, and 180-day SOFR averages to support legacy LIBOR replacement contracts.
- Comparing money market overnight fixings with monetary policy trajectory data from cme-group/fedwatch-meetings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cme-group/sofr-rates" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "curve_sent_at": "2026-12-11 15:15:57",
  "curves": [
    {
      "date": "2026-12-11",
      "sofr_fed_funds_basis": [
        {
          "rate": -3.3194,
          "term": "1Y"
        }
      ],
      "sofr_swap_rates": [
        {
          "rate": 4.6635,
          "term": "1Y"
        }
      ]
    }
  ],
  "days": [
    {
      "average_180_day": 3.79806,
      "average_30_day": 3.94574,
      "average_90_day": 3.91317,
      "date": "2026-12-11",
      "index": 1.27077266,
      "overnight": null,
      "term_sofr_fixings": [
        {
          "rate": 4.18396,
          "term": "1M",
          "timestamp": "2026-12-11T11:00:00.390+00:00"
        }
      ]
    }
  ],
  "observed_at_ms": 1797196878994,
  "source_url": "https://www.cmegroup.com/services/sofr-strip-rates/",
  "strip_sent_at": "2026-12-11 05:00:00"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `curve_sent_at` | The publication timestamp for the swap and basis curves, formatted as YYYY-MM-DD HH:MM:SS. |
| `curves[].date` | The trade date for the curve data, formatted as YYYY-MM-DD. |
| `curves[].sofr_fed_funds_basis[].rate` | The basis spread between SOFR and the Effective Federal Funds Rate for the specified tenor, expressed in basis points. |
| `curves[].sofr_swap_rates[].rate` | The fixed par rate for a standard SOFR interest rate swap for the specified tenor, expressed as an annual percentage. |
| `days[].date` | The business date for the SOFR fixings and averages, formatted as YYYY-MM-DD. |
| `days[].index` | The daily cumulative SOFR index level used to calculate compounded rates over custom date ranges. |
| `days[].average_30_day` | The 30-day compounded average SOFR rate, expressed as an annualized percentage. |
| `days[].overnight` | The published overnight SOFR rate as a percentage, which can be null if not yet settled or published for the current day. |
| `days[].term_sofr_fixings[].rate` | The forward-looking CME Term SOFR fixing rate for the tenor (such as 1M, 3M, or 6M), expressed as an annualized percentage. |

### Notes

- This endpoint requires no query parameters or request body; sending an empty JSON payload returns the latest available multi-day data series.
- The field days[].overnight can be null for the latest business day until the final daily rate is established and published.
- To compare these benchmark rates with market-implied rate path shifts, refer to [cme-group/fedwatch-probability-history](/apis/cme-group/fedwatch-probability-history).
- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/sofr-rates.json`](../../../catalog/models/cme-group/sofr-rates.json) · Store page: https://www.sandbase.ai/model/cme-group/sofr-rates
