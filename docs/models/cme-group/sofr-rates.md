# CME Group Sofr Rates API: pricing, parameters and code examples

`cme-group/sofr-rates` · data API · CME Group · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Use for the SOFR benchmark levels alongside FedWatch probabilities.

## Pricing

- **$0.01 per call** (USD)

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

CME Term SOFR reference rates (1M, 3M, 6M, 1Y fixings), 30/90/180-day SOFR averages and the SOFR index for recent business days, plus the latest SOFR swap and SOFR-Fed Funds basis curves, from cmegroup.com's sofr-strip-rates service.

### When to use

Use for the SOFR benchmark levels alongside FedWatch probabilities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cme-group/sofr-rates" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "curve_sent_at": "2026-10-01 15:12:35",
  "curves": [
    {
      "date": "2026-10-01",
      "sofr_fed_funds_basis": [
        {
          "rate": -2.361,
          "term": "1Y"
        }
      ],
      "sofr_swap_rates": [
        {
          "rate": 4.4432,
          "term": "1Y"
        }
      ]
    }
  ],
  "days": [
    {
      "average_180_day": 3.67646,
      "average_30_day": 3.75414,
      "average_90_day": 3.68473,
      "date": "2026-10-01",
      "index": 1.26099341,
      "overnight": null,
      "term_sofr_fixings": [
        {
          "rate": 3.91628,
          "term": "1M",
          "timestamp": "2026-10-01T10:00:00.335+00:00"
        }
      ]
    }
  ],
  "observed_at_ms": 1790908517711,
  "source_url": "https://www.cmegroup.com/services/sofr-strip-rates/",
  "strip_sent_at": "2026-10-01 05:00:00"
}
```

### Notes

- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/sofr-rates.json`](../../../catalog/models/cme-group/sofr-rates.json) · Store page: https://www.sandbase.ai/model/cme-group/sofr-rates
