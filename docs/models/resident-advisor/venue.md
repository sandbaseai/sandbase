# Resident Advisor Venue API: pricing, parameters and code examples

`resident-advisor/venue` · data API · Resident Advisor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You have a venue id (from `search`, `events[].venue.id`, or a pasted `https://ra.co/clubs/{id}` URL) and need the venue's details or its upcoming events.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resident-advisor/venue"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('resident-advisor/venue', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("resident-advisor/venue", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "resident-advisor/venue", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/resident-advisor/venue` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted `https://ra.co/clubs/{id}` URL. Exactly one of `venue_id` or `url`.  |
| `venue_id` | string |  | RA venue id, e.g. `71292`. Pattern: ^[0-9]{1,12}$.  |
| `events_limit` | number |  | Upcoming events to include, default 20.  |

## Details

This API retrieves profile details and upcoming event listings for a Resident Advisor club or venue. It provides venue metadata such as address, coordinates, capacity, operational status, and a list of upcoming shows. Requests require either a numeric venue ID or a full club page URL.

### Use cases

- Display physical address, geographic coordinates, and capacity information for a specific club.
- List upcoming events scheduled at a venue using a venue identifier.
- Verify whether a club is marked as permanently or temporarily closed.
- Resolve venue metadata and local time zone from a pasted Resident Advisor club URL.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/resident-advisor/venue" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `events_limit` | number | No | Upcoming events to include, default 20. |
| `url` | string | No | A pasted `https://ra.co/clubs/{id}` URL. Exactly one of `venue_id` or `url`. |
| `venue_id` | string | No | RA venue id, e.g. `71292`. Pattern: ^[0-9]{1,12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "59de82d5a2a29867822e00189a94d2b14ce3bcece149ce7b23b209ab4948fb3b",
      "capability": "events/venue",
      "error": {
        "code": "missing_option",
        "message": "events/venue requires one of venue_id or url.",
        "status": 400
      },
      "feedbackRef": "aG4BFlk1VkU",
      "feedbackToken": "v1.WyI1OWRlODJkNWEyYTI5ODY3ODIyZTAwMTg5YTk0ZDJiMTRjZTNiY2VjZTE0OWNlN2IyM2IyMDlhYjQ5NDhmYjNiIiwicmEtY28iLCJldmVudHMvdmVudWUiLDE3OTcxNjgxOTFd.QuTum5GXTQZaV5L7y...",
      "provider": "ra-co"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing execution outputs or operational status records for the query. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier assigned to the request execution. |
| `alexandria[].capability` | The specific API capability invoked, such as events/venue. |
| `alexandria[].error.code` | Machine-readable error category, such as missing_option when required inputs are not provided. |
| `alexandria[].error.message` | Human-readable description explaining why the operation failed. |
| `alexandria[].error.status` | HTTP status code representing the error condition, such as 400. |
| `alexandria[].feedbackRef` | Short alphanumeric reference code used to report issues with the response. |
| `alexandria[].provider` | Target platform identifier for the data source, such as ra-co. |

### Notes

- You must provide exactly one lookup parameter: either venue_id (a string of 1 to 12 digits) or url (a full club profile URL).
- Use events_limit to adjust the number of returned upcoming venue events, which defaults to 20.
- To locate a venue ID by name, query [resident-advisor/search](/apis/resident-advisor/search) or extract it from event payloads in [resident-advisor/events](/apis/resident-advisor/events).
- Data comes from Resident Advisor and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/resident-advisor/venue.json`](../../../catalog/models/resident-advisor/venue.json) · Store page: https://www.sandbase.ai/model/resident-advisor/venue
