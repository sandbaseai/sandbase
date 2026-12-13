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

One Resident Advisor event: title, local date and times with IANA time zone, status, venue with address and coordinates, lineup, artists, genres, promoters, description, images, promotional links, and the public primary ticket tiers RA lists anonymously: title, retail price, booking fee, currency, sale status (`VALID` on sale, `NOTYETONSALE`, `NOLONGERONSALE`, `SOLDOUT`, ...), on-sale window, add-on flag, plus RA's `any_tier_available` snapshot. Prices are per ticket as RA states them; whether the service fee is included in the retail price is not exposed by the API and is reported as `fees: unknown`. Resale offers, allocation and remaining quantities need an RA login and are not covered. Availability is a snapshot, not a reservation.

### When to use

You have an RA event id (from `events`, `search`, `venue`, `artist`) or a pasted `https://ra.co/events/{id}` URL and need details or ticket prices and sale status.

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

### Notes

- Data comes from Resident Advisor through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/resident-advisor/event.json`](../../../catalog/models/resident-advisor/event.json) · Store page: https://www.sandbase.ai/model/resident-advisor/event
