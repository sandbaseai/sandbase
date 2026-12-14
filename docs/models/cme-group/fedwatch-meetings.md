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

CME FedWatch (QuikStrike) current view: the upcoming FOMC meeting tabs and, for the default (nearest) meeting, the 30 Day Fed Funds contract behind it, the ease / no change / hike probabilities and the target-rate probability table compared with one day, one week and one month earlier. The figures move intraday with the 30 Day Fed Funds futures; data_as_of is FedWatch's stamp as printed (12-hour clock, no AM/PM) and data_as_of_iso is the same instant as an unambiguous RFC 3339 Central timestamp. Mints a QuikStrike session (two requests: entry page with the cmegroup.com referer, then the view).

### When to use

Start here for market-implied probabilities of the next FOMC rate decision and the list of meeting dates to pass to fedwatch_probability_history.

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

### Notes

- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/fedwatch-meetings.json`](../../../catalog/models/cme-group/fedwatch-meetings.json) · Store page: https://www.sandbase.ai/model/cme-group/fedwatch-meetings
