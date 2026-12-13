# Fireround Investors Top API: pricing, parameters and code examples

`fireround/investors-top` · data API · Fireround · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Rank the investors that led the most startup funding rounds this week, this month or this quarter, overall or in one sector or stage: which VCs led the most AI rounds this month, who is leading the most seed deals this…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fireround/investors-top"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fireround/investors-top', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fireround/investors-top", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fireround/investors-top", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fireround/investors-top` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Investors to rank, 1 to 50. Defaults to 10.  |
| `stage` | string |  | Comma-separated stages, any of: pre_seed, seed, pre_a, series_a, series_b, series_c, series_d_plus, growth, bridge, debt, grant, convertible, secondary, undisclosed, other, or the words for them. For example…  |
| `sector` | string |  | Only rounds of companies in this sector, as fireround classifies it, for example `ai` or `fintech`.  |
| `window` | string |  | How far back to count: 7d (this week), 30d (this month, the default) or 90d.  |

## Details

The ranking under `data`, with `window`, `since` (the first day counted) and `sector` beside it. Counts announced and reported rounds only, never expected ones or a company's earlier rounds.

### When to use

Rank the investors that led the most startup funding rounds this week, this month or this quarter, overall or in one sector or stage: which VCs led the most AI rounds this month, who is leading the most seed deals this week. Each carries the money it led and its latest led rounds.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fireround/investors-top" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `window` | string | No | How far back to count: 7d (this week), 30d (this month, the default) or 90d. |
| `sector` | string | No | Only rounds of companies in this sector, as fireround classifies it, for example `ai` or `fintech`. |
| `stage` | string | No | Comma-separated stages, any of: pre_seed, seed, pre_a, series_a, series_b, series_c, series_d_plus, growth, bridge, debt, grant, convertible, secondary, undisclosed, other, or the words for them. For example `series_a,series_b` or `Series A`. |
| `limit` | number | No | Investors to rank, 1 to 50. Defaults to 10. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "rank": 1,
      "id": "insight",
      "name": "Insight Partners",
      "domain": "insightpartners.com",
      "url": "https://fireround.dev/investors/insight",
      "rounds_led": 4,
      "lead_share_usd_millions": 164.4,
      "led_rounds": [
        {
          "company": "Hestus",
          "company_domain": "hestus.co",
          "company_url": "https://fireround.dev/companies/hestus.co",
          "stage": "seed",
          "stage_as_written": "Seed",
          "amount": {
            "usd_millions": 7.4,
            "as_written": "$7.4M"
          },
          "announced_on": "2026-10-02"
        }
      ]
    }
  ],
  "window": "30d",
  "since": "2026-09-11",
  "sector": "ai"
}
```

### Notes

- Data comes from Fireround through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fireround/investors-top.json`](../../../catalog/models/fireround/investors-top.json) · Store page: https://www.sandbase.ai/model/fireround/investors-top
