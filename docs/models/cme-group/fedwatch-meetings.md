# CME Group Fedwatch Meetings API: pricing, parameters and code examples

`cme-group/fedwatch-meetings` · data API · CME Group · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here for market-implied probabilities of the next FOMC rate decision and the list of meeting dates to pass to fedwatch_probability_history.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cme-group/fedwatch-meetings"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cme-group/fedwatch-meetings', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cme-group/fedwatch-meetings", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cme-group/fedwatch-meetings", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/cme-group/fedwatch-meetings` with the body above minus `model`.

## Details

This API returns the current CME FedWatch overview, including a list of upcoming FOMC meeting dates and market-implied rate probabilities for the nearest meeting. It provides ease, hike, and no-change probabilities alongside historical comparison points based on 30 Day Fed Funds futures. The endpoint requires no input parameters.

### Use cases

- Retrieve the current implied probability of an interest rate hike, cut, or pause for the next FOMC meeting.
- Collect upcoming FOMC meeting dates to query detailed historical trends in other endpoints.
- Compare current target rate distribution probabilities against levels from one day, one week, and one month ago.
- Monitor contract pricing, open interest, and volume for the 30 Day Fed Funds future associated with the nearest rate decision.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cme-group/fedwatch-meetings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data_as_of": "13 Dec 2026 03:07:48 CT",
  "data_as_of_iso": "2026-12-13T15:07:48-06:00",
  "meetings": [
    {
      "index": 0,
      "label": "27 Jan27",
      "meeting_date": "2027-01-27",
      "selected": true
    }
  ],
  "note": "1/1/2028 and forward are projected meeting dates",
  "observed_at_ms": 1797196874863,
  "selected_meeting": {
    "comparison_dates": {
      "one_day": "2026-12-11",
      "one_month": "2026-11-13",
      "one_week": "2026-12-04"
    },
    "contract": "ZQF7",
    "current_target_range_bps": "400-425",
    "expires": "2027-01-29",
    "index": 0,
    "meeting_date": "2027-01-27",
    "mid_price": 95.8375,
    "prior_open_interest": 593023,
    "prior_volume": 89388,
    "probabilities_pct": {
      "ease": 0,
      "hike": 82.7,
      "no_change": 17.3
    },
    "target_rates": [
      {
        "current": false,
        "now_pct": null,
        "one_day_pct": null,
        "one_month_pct": 0,
        "one_week_pct": 0,
        "range_bps": "125-150"
      }
    ]
  },
  "source_url": "https://www.cmegroup.com/markets/interest-rates/cme-fedwatch-tool.html"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data_as_of_iso` | The timestamp indicating when the FedWatch calculations were generated, formatted as an RFC 3339 string with a Central Time offset. |
| `meetings[].meeting_date` | The scheduled FOMC meeting date formatted as YYYY-MM-DD. |
| `meetings[].selected` | A boolean indicating whether this meeting's detailed probability breakdown is currently populated in selected_meeting. |
| `selected_meeting.contract` | The symbol of the 30 Day Fed Funds futures contract corresponding to the selected meeting. |
| `selected_meeting.current_target_range_bps` | The prevailing Federal Reserve target rate range at calculation time, expressed in basis points. |
| `selected_meeting.probabilities_pct.hike` | The market-implied probability of an interest rate hike at the selected meeting, expressed as a percentage. |
| `selected_meeting.probabilities_pct.no_change` | The market-implied probability that interest rates remain unchanged at the selected meeting, expressed as a percentage. |
| `selected_meeting.probabilities_pct.ease` | The market-implied probability of an interest rate cut at the selected meeting, expressed as a percentage. |
| `selected_meeting.target_rates[].range_bps` | The prospective Fed Funds target rate band evaluated by the model, expressed in basis points. |
| `selected_meeting.target_rates[].now_pct` | The current percentage probability assigned to the target rate range, or null if the probability is effectively zero or unpriced. |

### Notes

- Takes no request parameters and always defaults to returning full probability breakdowns for the nearest upcoming meeting (index 0).
- Use the values in `meetings[].meeting_date` to fetch historical distribution data from [cme-group/fedwatch-probability-history](/apis/cme-group/fedwatch-probability-history).
- Meeting entries beyond standard scheduled releases represent projected dates, as indicated by the top-level note field.
- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/fedwatch-meetings.json`](../../../catalog/models/cme-group/fedwatch-meetings.json) · Store page: https://www.sandbase.ai/model/cme-group/fedwatch-meetings
