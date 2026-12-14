# Forex Factory Event Detail API: pricing, parameters and code examples

`forexfactory/event-detail` · data API · Forex Factory · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After list_events gave an event_id; for the full history use event_history (paged) or event_graph (numeric series).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "forexfactory/event-detail", "event_id": 149362}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('forexfactory/event-detail', {'event_id': 149362})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("forexfactory/event-detail", {
  "event_id": 149362
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "forexfactory/event-detail", sandbase.Params{
	"event_id": 149362,
})
```

Same call via the path form: `POST /v1/api/forexfactory/event-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `event_id` | number | yes | Per-release event id from list_events (e.g. 148235).  |

## Details

The Forex Factory Event Detail API provides detailed metadata and recent historical readings for a specific economic calendar release. It requires a numerical event ID, which can be retrieved from calendar listing endpoints. Returned data includes economic indicator specifications, details about the next scheduled release, and the initial page of past release values.

### Use cases

- Displaying the definition, measuring agency, and usual market effect for a selected calendar event.
- Checking the next scheduled occurrence and release date for an economic indicator.
- Showing the most recent actual, forecast, previous, and revised values directly alongside an event profile.
- Verifying whether earlier historical readings exist before triggering full indicator history queries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/forexfactory/event-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"event_id": 149362}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `event_id` | number | Yes | Per-release event id from list_events (e.g. 148235). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "event_id": 149362,
  "history": {
    "events": [
      {
        "actual": "51.7",
        "actual_better_worse": null,
        "date": "Nov 15, 2026",
        "event_id": 149361,
        "forecast": null,
        "impact": "low",
        "previous": "50.9",
        "revision": null,
        "revision_better_worse": null,
        "url": "https://www.forexfactory.com/calendar?day=nov15.2026#detail=149361"
      }
    ],
    "has_data_values": true,
    "has_more": true
  },
  "linked_thread_count": 0,
  "next_release": {
    "date": "Jan 17, 2027",
    "event_id": 158079
  },
  "observed_at_ms": 1797262544449,
  "source_url": "https://www.forexfactory.com/calendar/details/1-149362",
  "specs": [
    {
      "html": "<a rel=\"nofollow noopener\" target=\"_blank\" href=\"https://www.businessnz.org.nz/\">BusinessNZ</a> (<a rel=\"nofollow noopener\" target=\"_blank\" href=\"https://bus...",
      "text": "BusinessNZ (latest release)",
      "title": "Source"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `event_id` | The unique numerical identifier for the requested calendar release. |
| `history.events[].actual` | The reported value for that release date, formatted as a string or null if not yet reported. |
| `history.events[].forecast` | The market consensus estimate for the release, formatted as a string or null if unavailable. |
| `history.events[].previous` | The indicator's value from the period immediately preceding that release. |
| `history.events[].revision` | The revised figure for the previous period's reading, or null if no revision occurred. |
| `history.has_more` | A boolean indicating whether older historical records exist beyond this initial page. |
| `next_release.date` | The calendar date formatted as Month Day, Year for the next scheduled occurrence of the event. |
| `specs[].title` | The specification field name, such as Source, Measures, or Usual Effect. |
| `specs[].text` | The plain text content corresponding to the specification title. |
| `observed_at_ms` | The Unix timestamp in milliseconds indicating when the event data was observed. |

### Notes

- Accepts a single `event_id` integer obtainable from [forexfactory/list-events](/apis/forexfactory/list-events).
- The embedded `history.events` array contains only the first page of historical releases; use [forexfactory/event-history](/apis/forexfactory/event-history) to paginate the complete record when `has_more` is true.
- Numerical indicators like `actual`, `forecast`, and `previous` are returned as strings to retain exact formatting and precision, or as null when missing.
- Data comes from Forex Factory and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/forexfactory/event-detail.json`](../../../catalog/models/forexfactory/event-detail.json) · Store page: https://www.sandbase.ai/model/forexfactory/event-detail
