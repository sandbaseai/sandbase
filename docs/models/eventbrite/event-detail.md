# Eventbrite Event Details API: pricing, parameters and code examples

`eventbrite/event-detail` · data API · Eventbrite · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eventbrite.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eventbrite%2Fevent-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up full details for an individual Eventbrite event using its event ID or URL. Returns venue location, dates and times in UTC, ticket pricing ranges, refund rules, and organizer statistics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Fevent-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Fevent-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eventbrite/event-detail", "event": "https://www.eventbrite.com/e/2004320234777"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eventbrite/event-detail', {'event': 'https://www.eventbrite.com/e/2004320234777'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eventbrite/event-detail", {
  "event": "https://www.eventbrite.com/e/2004320234777"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "eventbrite/event-detail", sandbase.Params{
		"event": "https://www.eventbrite.com/e/2004320234777",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eventbrite/event-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `event` | string | yes | The event's numeric ID, the id on event rows, or its eventbrite.com/e/ link.  |

## Details

This endpoint retrieves comprehensive information for a single event on Eventbrite. It requires an event ID or full event URL as the input parameter. Results provide venue address, schedule, category, price range, ticket status, and organizer profile data.

### Use cases

- Verify the schedule, venue address, and age restrictions for an upcoming event.
- Monitor ticket sales status and availability ranges across scheduled dates.
- Extract organizer history and attendee metrics to evaluate event hosts.
- Ingest event descriptions and taxonomy categories into a local directory.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eventbrite/event-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"event": "2004320234777"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `event` | string | Yes | The event's numeric ID, the id on event rows, or its eventbrite.com/e/ link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "event_detail",
  "platform": "eventbrite",
  "results": {
    "address": "1510 North Wells Street, Chicago, IL 60610",
    "age_restriction": "21+",
    "attendance_mode": "Offline",
    "breadcrumbs": [
      "United States Events"
    ],
    "category": "Holiday",
    "city": "Chicago",
    "country": "US",
    "currency": "USD",
    "duration_minutes": 240,
    "end_at": "2027-01-01T07:00:00+00:00",
    "event_type": "SocialEvent",
    "format": "Party",
    "has_donation_tickets": false,
    "has_external_tickets": false,
    "id": "2004320234777",
    "image_url": "https://img.evbuc.com/https%3A%2F%2Fcdn.evbuc.com%2Fimages%2F1197199034%2F140392844482%2F1%2Foriginal.20261103-192502?crop=focalpoint&fit=crop&w=940&auto=for...",
    "is_free": false,
    "is_organizer_verified": false,
    "is_refund_allowed": false,
    "is_series": false,
    "is_super_organizer": false,
    "is_timed_entry": false,
    "language": "en-US",
    "organizer_attendee_count": 19878,
    "organizer_event_count": 285,
    "organizer_hosting_years": 10,
    "organizer_id": "8714260795",
    "organizer_name": "Four Corners",
    "organizer_url": "https://www.eventbrite.com/o/four-corners-8714260795",
    "platform": "eventbrite",
    "price_high": 181.33,
    "price_low": 91.71,
    "refund_policy": "custom",
    "refund_valid_days": 30,
    "region": "IL",
    "sales_status": "sold_out",
    "start_at": "2027-01-01T03:00:00+00:00",
    "status": "EventScheduled",
    "subcategory": "New Years Eve",
    "text": "Join us on Thursday, December 31 for a New Year's Eve party! Tickets include a call drink package, appetizers, champagne toast & DJ"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique identifier for the event. |
| `results.title` | Title or name of the event. |
| `results.start_at` | Event start timestamp formatted in UTC ISO 8601. |
| `results.venue_name` | Name of the venue hosting the event. |
| `results.address` | Physical street address, city, state, and postal code of the venue. |
| `results.sales_status` | Current status of ticket sales, such as sold out. |
| `results.organizer_name` | Name of the organization or host running the event. |
| `results.tickets[].availability` | Availability status for the specified ticket tier. |

### Notes

- Accepts a numeric event ID or a full eventbrite.com/e/ link as the event parameter.
- All timestamps in the response are returned in UTC.
- Pricing values are expressed as numeric floats alongside their associated currency code.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eventbrite/event-detail.json`](../../../catalog/models/eventbrite/event-detail.json) · Store page: https://www.sandbase.ai/model/eventbrite/event-detail
