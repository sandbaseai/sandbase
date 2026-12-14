# CME Group Fedwatch Probability History API: pricing, parameters and code examples

`cme-group/fedwatch-probability-history` · data API · CME Group · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use for the probabilities of a specific meeting (take latest) or for how they evolved over time.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cme-group/fedwatch-probability-history", "meeting_date": "2026-12-09"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cme-group/fedwatch-probability-history', {'meeting_date': '2026-12-09'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cme-group/fedwatch-probability-history", {
  "meeting_date": "2026-12-09"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cme-group/fedwatch-probability-history", sandbase.Params{
	"meeting_date": "2026-12-09",
})
```

Same call via the path form: `POST /v1/api/cme-group/fedwatch-probability-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Inclusive last history date to return, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `from` | string |  | Inclusive first history date to return, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `meeting_date` | string | yes | FOMC meeting date, YYYY-MM-DD (e.g. 2026-12-09), one of the dates fedwatch_meetings lists. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

This API returns the daily historical target-rate probabilities calculated by the CME FedWatch tool for a specific FOMC meeting. It requires an FOMC meeting date and optionally accepts start and end dates to filter the historical window. Each trading day entry includes the calculated probability for every monitored interest rate target range.

### Use cases

- Retrieve the latest market-implied interest rate probabilities for an upcoming FOMC meeting.
- Analyze how market expectations for rate cuts or hikes shifted over time leading up to an FOMC decision.
- Backtest macroeconomic trading models against historical changes in FedWatch probability distributions.
- Plot historical trendlines for specific target rate brackets across the lifetime of an FOMC contract.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cme-group/fedwatch-probability-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"meeting_date": "2026-12-09"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `from` | string | No | Inclusive first history date to return, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `meeting_date` | string | Yes | FOMC meeting date, YYYY-MM-DD (e.g. 2026-12-09), one of the dates fedwatch_meetings lists. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `to` | string | No | Inclusive last history date to return, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "export_url": "https://cmegroup-tools.quikstrike.net/User/Export/FedWatch/MeetingExport.aspx?MeetingDate=20261209",
  "latest": {
    "date": "2026-12-09",
    "probabilities": [
      {
        "probability": 0,
        "range_bps": "250-275"
      }
    ]
  },
  "meeting_date": "2026-12-09",
  "observed_at_ms": 1797196876043,
  "row_count": 248,
  "rows": [
    {
      "date": "2025-12-15",
      "probabilities": [
        {
          "probability": 0,
          "range_bps": "0-25"
        }
      ]
    }
  ],
  "source_url": "https://www.cmegroup.com/markets/interest-rates/cme-fedwatch-tool.html",
  "target_ranges_bps": [
    "0-25"
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `meeting_date` | The FOMC meeting date being evaluated, formatted as YYYY-MM-DD. |
| `observed_at_ms` | Timestamp indicating when the data was recorded, in Unix epoch milliseconds. |
| `row_count` | The total number of daily historical records returned. |
| `target_ranges_bps[]` | All target rate intervals tracked for the meeting, expressed as basis point ranges. |
| `latest.date` | Observation date of the most recent data point in the query window, formatted as YYYY-MM-DD. |
| `latest.probabilities[].range_bps` | Target rate bracket for the latest observation, formatted in basis points (for example, '250-275'). |
| `latest.probabilities[].probability` | Calculated percentage probability for the given rate bracket on the latest observation date. |
| `rows[].date` | Trading day for the historical observation row, formatted as YYYY-MM-DD. |
| `rows[].probabilities[].probability` | Calculated percentage probability for a target rate bracket on that specific historical date. |

### Notes

- Valid `meeting_date` values can be discovered using [cme-group/fedwatch-meetings](/apis/cme-group/fedwatch-meetings).
- The optional `from` and `to` parameters filter the historical observation dates inclusively using the `YYYY-MM-DD` format.
- Queries for dates that are not tracked as FOMC meetings by CME FedWatch result in a `not_found` status.
- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/fedwatch-probability-history.json`](../../../catalog/models/cme-group/fedwatch-probability-history.json) · Store page: https://www.sandbase.ai/model/cme-group/fedwatch-probability-history
