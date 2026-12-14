# Resident Advisor Event API: pricing, parameters and code examples

`resident-advisor/event` · data API · Resident Advisor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have an RA event id (from `events`, `search`, `venue`, `artist`) or a pasted `https://ra.co/events/{id}` URL and need details or ticket prices and sale status.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "area": {
    "country_code": "US",
    "country_name": "United States of America",
    "currency": "USD",
    "id": "8",
    "name": "New York City",
    "timezone": "America/New_York",
    "url_name": "newyorkcity"
  },
  "artists": [
    {
      "id": "76619",
      "name": "The Illustrious Blacks",
      "source_url": "https://ra.co/dj/theillustriousblacks"
    }
  ],
  "attending": 3,
  "child_events": [],
  "cost_display": "29.50-39.75",
  "date": "2026-09-23",
  "date_posted": "2026-07-31T07:00:39.167Z",
  "date_updated": "2026-09-08T18:35:25.803Z",
  "description": "Beyond the Stardust is an immersive club performance and live-album experience conceived by Niegel Smith and The Illustrious Blacks—the afrofuturist DJ duo M...",
  "end_time": "2026-09-23T20:00:00",
  "flyer_url": "https://images.ra.co/6a74cab62b0fe70e44f60d0a64846dad42c2b01f.jpg",
  "genres": [
    {
      "id": "6",
      "name": "House",
      "slug": "house"
    }
  ],
  "id": "2502189",
  "images": [
    {
      "type": "FLYERFRONT",
      "url": "https://images.ra.co/6a74cab62b0fe70e44f60d0a64846dad42c2b01f.jpg"
    }
  ],
  "interested_count": 3,
  "is_festival": false,
  "is_multi_day": false,
  "is_ticketed": true,
  "lineup": "<artist id=\"76619\">The Illustrious Blacks</artist>\nNiegel Smith\nAmazonian Rockstar\nCourtney J. Cook\nQueen Ravenden\nDeShawn Marshall\nBlaine Petrovia",
  "live": true,
  "minimum_age": 18,
  "observed_at_ms": 1790018798330,
  "pick": null,
  "promoters": [
    {
      "id": "90",
      "name": "Manchildblack",
      "source_url": "https://ra.co/promoters/90"
    }
  ],
  "promotional_links": [
    {
      "title": "The Flea Theater",
      "url": "https://theflea.org/stardust"
    }
  ],
  "resale_active": false,
  "set_times_status": "NONE",
  "source_url": "https://ra.co/events/2502189",
  "start_time": "2026-09-23T19:00:00",
  "status": "LIVE",
  "ticket_fee_type": "SERVICEFEE",
  "ticket_summary": {
    "currency": "USD",
    "fees": "unknown",
    "market": "primary",
    "max_price": 39.75,
    "min_price": 29.5,
    "on_sale_count": 2,
    "tier_count": 2
  },
  "ticketing": {
    "any_tier_available": false,
    "currency": "USD",
    "id": "adaf5ef4-18c2-4114-946a-cd656dda1b52",
    "legacy_id": "2502189",
    "ticket_status": "approved"
  },
  "ticketing_system": "LEGACY",
  "tickets": [
    {
      "booking_fee": 0,
      "currency": "USD",
      "currency_symbol": "$",
      "id": "1392435",
      "is_add_on": false,
      "on_sale": true,
      "on_sale_from": "2026-07-30T21:00:00.000Z",
      "on_sale_until": "2026-09-23T19:00:00.000Z",
      "price": 29.5,
      "title": "Early bird",
      "valid_type": "VALID",
      "visible": true
    }
  ],
  "timezone": "America/New_York",
  "title": "BEYOND THE STARDUST",
  "venue": {
    "address": "20 Thomas St, New York, NY 10007",
    "id": "298330",
    "latitude": 40.72,
    "live": true,
    "longitude": -74.01,
    "name": "The Flea Theater",
    "source_url": "https://ra.co/clubs/298330"
  }
}
```

### Notes

- Data comes from Resident Advisor and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/resident-advisor/event.json`](../../../catalog/models/resident-advisor/event.json) · Store page: https://www.sandbase.ai/model/resident-advisor/event
