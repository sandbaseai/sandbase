# Resident Advisor Event API: pricing, parameters and code examples

`resident-advisor/event` · data API · Resident Advisor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You have an RA event id (from `events`, `search`, `venue`, `artist`) or a pasted `https://ra.co/events/{id}` URL and need details or ticket prices and sale status.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resident-advisor/event"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('resident-advisor/event', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("resident-advisor/event", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "resident-advisor/event", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/resident-advisor/event` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted `https://ra.co/events/{id}` URL. Exactly one of `event_id` or `url`.  |
| `event_id` | string |  | RA event id, e.g. `2502189`. Pattern: ^[0-9]{1,12}$.  |

## Details

The Resident Advisor Event API returns detailed information for a single event, including local dates, venue coordinates, lineup, genres, and public primary ticket tiers. It requires either a numeric Resident Advisor event ID or a direct event URL. Ticket pricing and availability are returned as snapshot data without requiring user authentication.

### Use cases

- Look up complete event details and venue location coordinates using an event ID found via [resident-advisor/search](/apis/resident-advisor/search).
- Monitor primary ticket tier availability and on-sale statuses for an upcoming music event.
- Display full artist lineups, genres, and promotional links on an external event aggregator.
- Parse a pasted Resident Advisor event URL to extract structured schedule and pricing metadata.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/resident-advisor/event" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `event_id` | string | No | RA event id, e.g. `2502189`. Pattern: ^[0-9]{1,12}$. |
| `url` | string | No | A pasted `https://ra.co/events/{id}` URL. Exactly one of `event_id` or `url`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "ec7c616bd4a37bb9fc754c93ac790e573a88475cd9cfe3ef539c1dbdea1f976b",
      "capability": "events/event",
      "error": {
        "code": "missing_option",
        "message": "events/event requires one of event_id or url.",
        "status": 400
      },
      "feedbackRef": "a8EPUrqUORM",
      "feedbackToken": "v1.WyJlYzdjNjE2YmQ0YTM3YmI5ZmM3NTRjOTNhYzc5MGU1NzNhODg0NzVjZDljZmUzZWY1MzljMWRiZGVhMWY5NzZiIiwicmEtY28iLCJldmVudHMvZXZlbnQiLDE3OTcxNjgxODld.5ENEf6pQduIwGf8Hk...",
      "provider": "ra-co"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | The list of response records returned for the capability execution. |
| `alexandria[].alexandriaId` | The unique 64-character hexadecimal identifier for the request execution. |
| `alexandria[].capability` | The specific capability name invoked, which is `events/event`. |
| `alexandria[].error.code` | The machine-readable error classification string, such as `missing_option`. |
| `alexandria[].error.message` | A human-readable explanation of why the request failed. |
| `alexandria[].error.status` | The standard HTTP status code associated with the error response, formatted as an integer. |
| `alexandria[].feedbackRef` | A short alphanumeric reference identifier used for feedback tracking. |
| `alexandria[].feedbackToken` | A signed authentication token string associated with the request execution. |
| `alexandria[].provider` | The underlying upstream platform identifier, represented here as `ra-co`. |

### Notes

- Requests must provide exactly one parameter: either `event_id` (a numeric string matching `^[0-9]{1,12}$`) or a full `url` string matching `https://ra.co/events/{id}`.
- Missing both `event_id` and `url` triggers a 400 Bad Request error with the `missing_option` error code.
- Ticket tiers represent public primary offerings only; resale quantities, reserved allocations, and member-only pricing require a login and are not provided.
- Event IDs can be retrieved programmatically through discovery endpoints like [resident-advisor/events](/apis/resident-advisor/events).
- Data comes from Resident Advisor and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/resident-advisor/event.json`](../../../catalog/models/resident-advisor/event.json) · Store page: https://www.sandbase.ai/model/resident-advisor/event
