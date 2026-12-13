# Forex Factory List Events API: pricing, parameters and code examples

`forexfactory/list-events` · data API · Forex Factory · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To see what is scheduled or was released in a date window, or to find an event_id to pass to event_detail, event_history or event_graph.

## Pricing

- **$0.01 per call** (USD)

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

List the economic calendar events of one day, week, month or custom date range (at most 62 days), optionally filtered by impact, currency and event type. Returns each event's identifiers, scheduled time (epoch seconds and UTC), impact, actual, forecast, previous and revision values as the site states them (empty values are null). Parsed from the calendar page's inline state (same data the site's calendar app renders).

### When to use

To see what is scheduled or was released in a date window, or to find an event_id to pass to event_detail, event_history or event_graph.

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

### Notes

- Data comes from Forex Factory through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/forexfactory/list-events.json`](../../../catalog/models/forexfactory/list-events.json) · Store page: https://www.sandbase.ai/model/forexfactory/list-events
