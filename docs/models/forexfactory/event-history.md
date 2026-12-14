# Forex Factory Event History API: pricing, parameters and code examples

`forexfactory/event-history` · data API · Forex Factory · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To read an indicator's release history further back than the five rows event_detail returns; event_graph gives the same values as numbers for charting.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "forexfactory/event-history", "event_id": 148235}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('forexfactory/event-history', {'event_id': 148235})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("forexfactory/event-history", {
  "event_id": 148235
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "forexfactory/event-history", sandbase.Params{
	"event_id": 148235,
})
```

Same call via the path form: `POST /v1/api/forexfactory/event-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `depth` | number |  | Show More step, cumulative: depth 1 is the first expansion (about 15 newest releases), each further step returns a longer prefix. Pass next_depth from the previous response to go deeper.  |
| `event_id` | number | yes | Any release event id of the indicator (from list_events).  |

## Details

This API retrieves the historical release records for a macroeconomic indicator, ordered chronologically with the newest events first. It requires an indicator's `event_id` and accepts an optional `depth` parameter to control how far back the history extends. Results include past dates, actual values, forecasts, prior figures, revisions, and performance judgements.

### Use cases

- Auditing past forecasts against actual released values over multiple historical cycles.
- Tracking historical revisions to previous indicator releases to evaluate initial reporting accuracy.
- Fetching release history beyond the default five entries provided by [forexfactory/event-detail](/apis/forexfactory/event-detail).
- Analyzing qualitative outcome assessments (better or worse) across past economic data releases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/forexfactory/event-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"event_id": 148235}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `depth` | number | No | Show More step, cumulative: depth 1 is the first expansion (about 15 newest releases), each further step returns a longer prefix. Pass next_depth from the previous response to go deeper. |
| `event_id` | number | Yes | Any release event id of the indicator (from list_events). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "depth": 1,
  "event_count": 15,
  "event_id": 148235,
  "events": [
    {
      "actual": "0.2%",
      "actual_better_worse": null,
      "date": "Aug 26, 2026",
      "event_id": 148234,
      "forecast": "0.2%",
      "impact": "high",
      "previous": "0.1%",
      "revision": null,
      "revision_better_worse": null,
      "url": "https://www.forexfactory.com/calendar?day=aug26.2026#detail=148234"
    }
  ],
  "has_data_values": true,
  "has_more": true,
  "next_depth": 2,
  "observed_at_ms": 1797262553489,
  "source_url": "https://www.forexfactory.com/calendar/history/1-148235?i=1"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `depth` | The current expansion step level used for the query, starting at 1. |
| `event_count` | The total number of historical release events returned in this response. |
| `events[].date` | The release date of the historical event formatted as 'Mon DD, YYYY'. |
| `events[].actual` | The reported value for the release, formatted as a string with units such as percentages. |
| `events[].actual_better_worse` | The performance judgement of the actual release compared to expectations, such as 'worse' or null. |
| `events[].forecast` | The market consensus forecast value prior to the release. |
| `events[].previous` | The value reported in the prior period's release. |
| `events[].revision` | The updated revision of the previous figure, if applicable, or null. |
| `has_more` | A boolean indicating whether older historical entries are available at a higher depth level. |
| `next_depth` | The integer value to pass into the `depth` parameter of the next request to fetch a larger history prefix. |

### Notes

- Pagination uses cumulative depth: each successive `depth` level returns an expanded prefix containing both existing and older records rather than an isolated page.
- Set `depth` to the returned `next_depth` value in subsequent requests as long as `has_more` is true.
- Values such as `actual` and `forecast` are returned as formatted display strings; for numeric series suitable for plotting, use [forexfactory/event-graph](/apis/forexfactory/event-graph).
- Data comes from Forex Factory and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/forexfactory/event-history.json`](../../../catalog/models/forexfactory/event-history.json) · Store page: https://www.sandbase.ai/model/forexfactory/event-history
