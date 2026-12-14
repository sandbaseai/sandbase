# Fireround Investors Top API: pricing, parameters and code examples

`fireround/investors-top` · data API · Fireround · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Rank the investors that led the most startup funding rounds this week, this month or this quarter, overall or in one sector or stage: which VCs led the most AI rounds this month, who is leading the most seed deals this…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API returns rankings of top venture investors based on the number of startup funding rounds they have led over a specified time window. It accepts optional filters for time window, company sector, funding stage, and result limit. Only announced and reported rounds are included in the calculations.

### Use cases

- Identify which venture capital firms are leading the most seed-stage rounds this week.
- Track the most active lead investors backing AI startups over the last 30 days.
- Compare total estimated lead capital deployed across top VC firms within the past quarter.
- Build leaderboards highlighting leading investors across specific funding stages such as Series A and Series B.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "domain": "accel.com",
      "id": "accel",
      "lead_share_usd_millions": 390.417,
      "led_rounds": [
        {
          "amount": {
            "as_written": "$100 million",
            "usd_millions": 100
          },
          "announced_on": "2026-12-01",
          "company": "Viktor AI Employee",
          "company_domain": "viktor.com",
          "company_url": "https://fireround.dev/companies/viktor",
          "stage": "series_b",
          "stage_as_written": "Series B"
        }
      ],
      "name": "Accel",
      "rank": 1,
      "rounds_led": 8,
      "url": "https://fireround.dev/investors/accel"
    }
  ],
  "sector": null,
  "since": "2026-11-13",
  "window": "30d"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `window` | The time period evaluated for the ranking, such as 7d, 30d, or 90d. |
| `since` | The earliest round announcement date included in the ranking, formatted as YYYY-MM-DD. |
| `sector` | The sector filter applied to the ranking, or null if all sectors are included. |
| `data[].rank` | The investor's position on the leaderboard based on the number of led rounds. |
| `data[].rounds_led` | The total count of funding rounds this investor led within the specified window. |
| `data[].lead_share_usd_millions` | The estimated total capital led by this investor across the counted rounds, in millions of USD. |
| `data[].led_rounds[].company` | The name of the company that raised the led funding round. |
| `data[].led_rounds[].announced_on` | The announcement date of the led round, formatted as YYYY-MM-DD. |
| `data[].led_rounds[].stage` | The normalized stage of the funding round, such as seed, series_a, or series_b. |
| `data[].led_rounds[].amount.usd_millions` | The total round amount normalized to millions of USD. |

### Notes

- The `window` parameter accepts `7d`, `30d` (the default), or `90d`.
- The `stage` parameter accepts comma-separated values like `series_a,series_b` or plain text stage labels.
- The `limit` parameter controls how many investors are returned, ranging from 1 to 50 with a default of 10.
- To inspect an individual firm's historical activity or search for specific deals, use [fireround/investors-profile](/apis/fireround/investors-profile) or [fireround/rounds-search](/apis/fireround/rounds-search).
- Data comes from Fireround and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fireround/investors-top.json`](../../../catalog/models/fireround/investors-top.json) · Store page: https://www.sandbase.ai/model/fireround/investors-top
