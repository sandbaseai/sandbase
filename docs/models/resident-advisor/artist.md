# Resident Advisor Artist API: pricing, parameters and code examples

`resident-advisor/artist` · data API · Resident Advisor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You have an artist id (from `search` or an event's `artists[].id`), an RA slug, or a pasted `https://ra.co/dj/{slug}` URL and need the profile or upcoming dates.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resident-advisor/artist"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('resident-advisor/artist', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("resident-advisor/artist", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "resident-advisor/artist", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/resident-advisor/artist` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted `https://ra.co/dj/{slug}` URL. Exactly one of `artist_id`, `slug` or `url`.  |
| `slug` | string |  | RA artist url slug, e.g. `jamesaxon` (from `/dj/{slug}`). Pattern: ^[A-Za-z0-9_-]{1,80}$.  |
| `artist_id` | string |  | RA artist id, e.g. `107433`. Pattern: ^[0-9]{1,12}$.  |
| `events_limit` | number |  | Upcoming events to include, default 20.  |

## Details

Returns profile details and up to 20 upcoming events for a Resident Advisor artist, including their name, biography, country, follower count, and external links. It requires exactly one identifier: an `artist_id`, an RA `slug`, or a full profile `url`. You can also configure the number of returned events using the `events_limit` parameter.

### Use cases

- Display an artist's biography, country of origin, and follower counts on a booking profile.
- Fetch an artist's tour schedule using an artist ID obtained from [resident-advisor/search](/apis/resident-advisor/search).
- Resolve an artist's profile metadata directly from a pasted RA web URL.
- Extract venue and timezone information for upcoming appearances from an event's artist lineup via [resident-advisor/event](/apis/resident-advisor/event).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/resident-advisor/artist" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `artist_id` | string | No | RA artist id, e.g. `107433`. Pattern: ^[0-9]{1,12}$. |
| `events_limit` | number | No | Upcoming events to include, default 20. |
| `slug` | string | No | RA artist url slug, e.g. `jamesaxon` (from `/dj/{slug}`). Pattern: ^[A-Za-z0-9_-]{1,80}$. |
| `url` | string | No | A pasted `https://ra.co/dj/{slug}` URL. Exactly one of `artist_id`, `slug` or `url`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "98de763e2d887731882743e51f2b2ff9fed356bf698e2422b4307fe072562e7e",
      "capability": "events/artist",
      "error": {
        "code": "missing_option",
        "message": "events/artist requires one of artist_id or slug or url.",
        "status": 400
      },
      "feedbackRef": "aBIFT2IeQ6x",
      "feedbackToken": "v1.WyI5OGRlNzYzZTJkODg3NzMxODgyNzQzZTUxZjJiMmZmOWZlZDM1NmJmNjk4ZTI0MjJiNDMwN2ZlMDcyNTYyZTdlIiwicmEtY28iLCJldmVudHMvYXJ0aXN0IiwxNzk3MTY4MTg5XQ.IlJmcjnMybfRkg7...",
      "provider": "ra-co"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | A list containing query execution results, status messages, and response metadata. |
| `alexandria[].alexandriaId` | The unique internal tracking hash for the request execution. |
| `alexandria[].capability` | The specific service endpoint that processed the request, such as `events/artist`. |
| `alexandria[].error` | An object detailing error information if the query failed validation or execution. |
| `alexandria[].error.code` | A machine-readable error classification string, such as `missing_option`. |
| `alexandria[].error.message` | A human-readable explanation of why the query failed. |
| `alexandria[].error.status` | The HTTP status code associated with the error result, such as 400. |
| `alexandria[].provider` | The data source provider key corresponding to the requested endpoint, such as `ra-co`. |

### Notes

- Exactly one of `artist_id`, `slug`, or `url` must be provided in the request body; omitting all three will trigger a 400 error.
- `artist_id` accepts numeric strings up to 12 digits, while `slug` must match `^[A-Za-z0-9_-]{1,80}$`.
- The `events_limit` parameter controls how many upcoming dates are returned, defaulting to 20.
- Artist IDs can be located through [resident-advisor/search](/apis/resident-advisor/search) or extracted from individual listings via [resident-advisor/event](/apis/resident-advisor/event).
- Data comes from Resident Advisor and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/resident-advisor/artist.json`](../../../catalog/models/resident-advisor/artist.json) · Store page: https://www.sandbase.ai/model/resident-advisor/artist
