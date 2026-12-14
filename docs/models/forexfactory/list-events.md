# Forex Factory List Events API: pricing, parameters and code examples

`forexfactory/list-events` · data API · Forex Factory · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To see what is scheduled or was released in a date window, or to find an event_id to pass to event_detail, event_history or event_graph.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "forexfactory/list-events"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('forexfactory/list-events', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("forexfactory/list-events", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "forexfactory/list-events", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/forexfactory/list-events` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `end` | string |  | Custom range end, YYYY-MM-DD (requires `start`). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `date` | string |  | Anchor date, YYYY-MM-DD. Defaults to today (UTC). Mutually exclusive with `start`/`end`. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `view` | string |  | Window around `date`: the day itself, the Sunday-to-Saturday week containing it, or its calendar month. Ignored when `start`/`end` are given.  |
| `start` | string |  | Custom range start, YYYY-MM-DD (requires `end`; at most 62 days inclusive). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `impacts` | array |  | Keep only these impact levels (`holiday` is the site's Non-Economic grey level). Default: all.  |
| `currencies` | array |  | Keep only events of these currencies (the nine the site filters on). Default: all.  |
| `event_types` | array |  | Keep only these site event-type categories. Default: all.  |

## Details

This API lists scheduled and past economic calendar events across a day, week, month, or custom date range up to 62 days. It accepts optional filter parameters for specific currencies, event types, impact levels, and date ranges. The response provides scheduled release timestamps, event names, impact ratings, and release metrics including actual, forecast, and previous values.

### Use cases

- Retrieve all high-impact macroeconomic events scheduled for the upcoming week.
- Collect event identifiers to query detailed metrics in the event detail endpoint.
- Filter economic calendar releases to specific currencies such as USD, EUR, or JPY.
- Track historical releases within a custom multi-day window to evaluate forecast accuracy.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/forexfactory/list-events" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `currencies` | array<string> | No | Keep only events of these currencies (the nine the site filters on). Default: all. |
| `date` | string | No | Anchor date, YYYY-MM-DD. Defaults to today (UTC). Mutually exclusive with `start`/`end`. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `end` | string | No | Custom range end, YYYY-MM-DD (requires `start`). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `event_types` | array<string> | No | Keep only these site event-type categories. Default: all. |
| `impacts` | array<string> | No | Keep only these impact levels (`holiday` is the site's Non-Economic grey level). Default: all. |
| `start` | string | No | Custom range start, YYYY-MM-DD (requires `end`; at most 62 days inclusive). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `view` | string | No | Window around `date`: the day itself, the Sunday-to-Saturday week containing it, or its calendar month. Ignored when `start`/`end` are given. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "end_date": "2026-12-19",
  "event_count": 132,
  "events": [
    {
      "actual": null,
      "actual_better_worse": null,
      "country": "NZ",
      "currency": "NZD",
      "date": "2026-12-13",
      "dateline": 1797197400,
      "datetime_utc": "2026-12-13T21:30:00Z",
      "ebase_id": 852,
      "event_id": 149362,
      "forecast": null,
      "has_data_values": true,
      "has_graph": true,
      "impact": "low",
      "impact_title": "Low Impact Expected",
      "leaked": false,
      "name": "BusinessNZ Services Index",
      "notice": null,
      "prefixed_name": "NZ BusinessNZ Services Index",
      "previous": "51.7",
      "revision": null,
      "revision_better_worse": null,
      "solo_url": "https://www.forexfactory.com/calendar/852-nz-businessnz-services-index",
      "time_label": "3:30pm",
      "time_masked": false,
      "url": "https://www.forexfactory.com/calendar?day=dec13.2026#detail=149362"
    }
  ],
  "filters": {
    "currencies": [
      "AUD"
    ],
    "event_types": [
      "growth"
    ],
    "impacts": [
      "high"
    ]
  },
  "navigation": {
    "current_url": "https://www.forexfactory.com/calendar?week=dec13.2026",
    "next_url": "https://www.forexfactory.com/calendar?week=dec20.2026",
    "previous_url": "https://www.forexfactory.com/calendar?week=dec6.2026"
  },
  "observed_at_ms": 1797167823737,
  "source_url": "https://www.forexfactory.com/calendar?week=dec13.2026&permalink=true&impacts=3,2,1,0&event_types=1,2,3,4,5,7,8,9,10,11&currencies=1,2,3,4,5,6,7,8,9",
  "start_date": "2026-12-13",
  "timezone": "America/Chicago",
  "view": "week"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `event_count` | Total number of economic events returned in the selected time window. |
| `start_date` | Start date of the evaluated calendar window in YYYY-MM-DD format. |
| `end_date` | End date of the evaluated calendar window in YYYY-MM-DD format. |
| `events[].event_id` | Unique integer identifier for the specific event occurrence. |
| `events[].ebase_id` | Base identifier shared across all recurring instances of this event. |
| `events[].datetime_utc` | Scheduled event timestamp in ISO 8601 UTC format. |
| `events[].dateline` | Scheduled release timestamp represented in Unix epoch seconds. |
| `events[].impact` | Expected market impact level, such as low, medium, or high. |
| `events[].forecast` | Consensus forecast figure as published on the calendar, or null if unavailable. |
| `events[].actual` | Published actual figure once the data is released, or null if not yet announced. |

### Notes

- When using custom ranges, both `start` and `end` must be provided in YYYY-MM-DD format and span at most 62 days inclusive.
- The `date` parameter sets an anchor date for standard window presets specified in `view` (day, week, or month) and is ignored when custom start and end dates are provided.
- Values that have not been published or estimated return as `null` rather than omitted keys.
- Event identifiers (`event_id`) obtained from this endpoint can be passed to [forexfactory/event-detail](/apis/forexfactory/event-detail) or [forexfactory/event-history](/apis/forexfactory/event-history) for deeper data.
- Data comes from Forex Factory and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/forexfactory/list-events.json`](../../../catalog/models/forexfactory/list-events.json) · Store page: https://www.sandbase.ai/model/forexfactory/list-events
