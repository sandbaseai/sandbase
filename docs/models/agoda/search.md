# Agoda Search API: pricing, parameters and code examples

`agoda/search` · data API · Agoda · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Compare properties for exact dates and guests; get property ids for the detail functions.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "agoda/search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('agoda/search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("agoda/search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "agoda/search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/agoda/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `sort` | string |  | Sort.  |
| `rooms` | number |  | Rooms.  |
| `adults` | number |  | Adults.  |
| `nights` | number |  | Nights.  |
| `city_id` | number |  | Agoda city id from `suggest` (kind city, or the city_id of any suggestion). With `landmark_id` it only scopes content; alone it searches the whole city.  |
| `check_in` | string |  | Check-in date YYYY-MM-DD, today or later. Default: 30 days from today. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `children` | number |  | Children.  |
| `currency` | string |  | Pattern: ^[A-Za-z]{3}$.  |
| `page_size` | number |  | Agoda may add sponsored rows on top of the requested size.  |
| `child_ages` | array |  | One age per child; defaults to 8 for each child when omitted (Agoda's own default child age).  |
| `landmark_id` | number |  | Agoda landmark id from `suggest` (kind landmark). Either this or `city_id`.  |

## Details

The Agoda Search API returns dated accommodation listings, including pricing, availability, review scores, and coordinates for properties in a target city or near a specific landmark. Requests require either a city ID or a landmark ID, with optional configurations for dates, guest counts, currency, and pagination. It provides property identifiers that connect to deeper property-level detail endpoints.

### Use cases

- Locate properties within proximity of a specific landmark using a landmark identifier.
- Retrieve property IDs to fetch room configurations and amenities from downstream endpoints.
- Filter accommodations based on guest party composition, including adult and child counts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/agoda/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `adults` | number | No | Adults. |
| `check_in` | string | No | Check-in date YYYY-MM-DD, today or later. Default: 30 days from today. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `child_ages` | array<number> | No | One age per child; defaults to 8 for each child when omitted (Agoda's own default child age). |
| `children` | number | No | Children. |
| `city_id` | number | No | Agoda city id from `suggest` (kind city, or the city_id of any suggestion). With `landmark_id` it only scopes content; alone it searches the whole city. |
| `currency` | string | No | Pattern: ^[A-Za-z]{3}$. |
| `landmark_id` | number | No | Agoda landmark id from `suggest` (kind landmark). Either this or `city_id`. |
| `nights` | number | No | Nights. |
| `page` | number | No | Page. |
| `page_size` | number | No | Agoda may add sponsored rows on top of the requested size. |
| `rooms` | number | No | Rooms. |
| `sort` | string | No | Sort. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "544e38f41b99e56f9d05c166c2ce384dc6934d5a163ac6080d61630f1fc7a44e",
      "capability": "hotels/search",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: landmark_id: one of `landmark_id` or `city_id` is required",
        "status": 400
      },
      "feedbackRef": "atKvEAyXScy",
      "feedbackToken": "v1.WyI1NDRlMzhmNDFiOTllNTZmOWQwNWMxNjZjMmNlMzg0ZGM2OTM0ZDVhMTYzYWM2MDgwZDYxNjMwZjFmYzdhNDRlIiwiYWdvZGEtY29tIiwiaG90ZWxzL3NlYXJjaCIsMTc5NzE1MDUxNF0.sSnXjS5qrt...",
      "provider": "agoda-com",
      "providerRequestId": "248fa22d-a682-4355-8556-954b272ce21e",
      "workflowRunId": "248fa22d-a682-4355-8556-954b272ce21e"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique internal execution identifier for the request operation. |
| `alexandria[].capability` | The capability name executed, indicating hotels search functionality. |
| `alexandria[].error.code` | Machine-readable error classification code when a query fails validation. |
| `alexandria[].error.message` | Human-readable description explaining why the search parameters were rejected. |
| `alexandria[].error.status` | HTTP status code integer representing the error state. |
| `alexandria[].provider` | Identifier indicating the service provider handling the query. |
| `alexandria[].workflowRunId` | Unique identifier tracking the specific execution run of the workflow. |

### Notes

- Requests must include at least one of `city_id` or `landmark_id`, which can be retrieved using [agoda/suggest](/apis/agoda/suggest).
- The `check_in` parameter requires a `YYYY-MM-DD` date format set to today or later, defaulting to 30 days ahead if omitted.
- Pagination is configured using `page` and `page_size`, though results may include additional sponsored placements on top of the requested size.
- Property IDs retrieved from search results can be passed to [agoda/property-rooms](/apis/agoda/property-rooms) for room inventory.
- Data comes from Agoda and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/agoda/search.json`](../../../catalog/models/agoda/search.json) · Store page: https://www.sandbase.ai/model/agoda/search
