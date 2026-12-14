# Particle People Show Recommended Guests API: pricing, parameters and code examples

`particle/people-show-recommended-guests` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use as a booking pipeline for a show: guests its peers chose that it has not had yet.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-show-recommended-guests", "id": "the-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-show-recommended-guests', {'id': 'the-daily'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-show-recommended-guests", {
  "id": "the-daily"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-show-recommended-guests", sandbase.Params{
	"id": "the-daily",
})
```

Same call via the path form: `POST /v1/api/particle/people-show-recommended-guests` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `include` | string |  | Pass via to attach, per recommended guest, the related shows that booked them.  |

## Details

This endpoint returns recommended podcast guests who have appeared on related peer shows but have never appeared on the specified show. It requires a podcast identifier, such as a Particle show slug, Particle show ID, or Apple collection ID, and ranks candidates by show similarity and publisher diversity while excluding circuit regulars.

### Use cases

- Build prospective guest booking pipelines for a podcast based on who peer shows are featuring.
- Identify domain experts and authors who frequently appear within a podcast's niche but remain unbooked by that specific show.
- Filter out overexposed circuit regulars to find fresher, topic-relevant interview subjects.
- Trace which peer networks and shows have validated a candidate before pitching them to podcast producers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-show-recommended-guests" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "the-daily"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `include` | string | No | Pass via to attach, per recommended guest, the related shows that booked them. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "band": "strong",
      "person": {
        "description": "American foreign affairs journalist and author, contributing writer at The New Yorker and joint fellow at the U.S. Institute of Peace and the Wilson Center.",
        "id": "pDwJAl1M8kEPkUMoCtYVA",
        "name": "Robin Wright",
        "slug": "robin-wright"
      },
      "score": 0.9609897634468676,
      "shared_show_count": 10
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string used to retrieve the next page of results. |
| `has_more` | A boolean indicating whether additional recommendation pages are available. |
| `data[]` | An array of recommended guest candidates and their associated recommendation metrics. |
| `data[].band` | A categorical strength indicator for the recommendation, such as 'strong'. |
| `data[].score` | A numeric relatedness score indicating the guest's fit, represented as a float between 0 and 1. |
| `data[].shared_show_count` | The total number of related peer shows that have hosted this person. |
| `data[].person.id` | The unique Particle identifier for the recommended individual. |
| `data[].person.name` | The full name of the recommended person. |
| `data[].person.slug` | The URL-friendly slug representing the person in the Particle system. |
| `data[].person.description` | A professional biography or descriptive background summary of the person. |

### Notes

- Slugs passed to `id` must be exact values retrieved from other API responses; manually constructed slugs will return a 404 error.
- Pagination is managed via `cursor` and `limit`, and the original filter parameters must be preserved across paginated requests.
- Pass `include=via` to append details about which specific related shows booked each recommended guest.
- To look up people who have already appeared on a show, use [particle/people-show-guests](/apis/particle/people-show-guests).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-show-recommended-guests.json`](../../../catalog/models/particle/people-show-recommended-guests.json) · Store page: https://www.sandbase.ai/model/particle/people-show-recommended-guests
