# Particle People Guests API: pricing, parameters and code examples

`particle/people-guests` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use to find guests by name, by show, by topic or by how often they appear, and pick up the person slug.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-guests"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-guests', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-guests", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-guests", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/people-guests` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Case-insensitive substring of the guest's display name.  |
| `sort` | string |  | appearances (default) or recency.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `topic_id` | string |  | Only guests with an appearance on an episode under this topic.  |
| `podcast_id` | string |  | Only guests who have appeared on this show.  |
| `appeared_since` | string |  | Only guests with an appearance published on or after this ISO 8601 date.  |
| `min_appearances` | number |  | Only guests with at least this many lifetime appearances.  |
| `suitability_tier_max` | string |  | Only appearances on podcasts at or below this IAB Tech Lab brand-suitability tier.  |

## Details

This endpoint returns a paginated list of podcast guests who have appeared in non-host roles, including their lifetime appearance counts, date ranges, and classified professional expertise. Requests can filter results by display name substring, podcast ID, topic ID, minimum appearance volume, brand suitability tier, and appearance date. All query parameters are optional.

### Use cases

- Search for a guest by name substring to retrieve their unique ID and URL slug.
- Filter frequent podcast guests within a specific topic to assemble prospect lists for interviews.
- Identify guests who have appeared on a target podcast since a specific date.
- Screen for guest candidates who meet specific brand suitability criteria and occupation classifications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-guests" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | No | Case-insensitive substring of the guest's display name. |
| `min_appearances` | number | No | Only guests with at least this many lifetime appearances. |
| `podcast_id` | string | No | Only guests who have appeared on this show. |
| `topic_id` | string | No | Only guests with an appearance on an episode under this topic. |
| `appeared_since` | string | No | Only guests with an appearance published on or after this ISO 8601 date. |
| `suitability_tier_max` | string | No | Only appearances on podcasts at or below this IAB Tech Lab brand-suitability tier. |
| `sort` | string | No | appearances (default) or recency. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "appearance_count": 3233,
      "distinct_podcasts": 22,
      "expertise": {
        "occupations": [
          {
            "code": "27-2022",
            "established": true,
            "level": 2,
            "parent_code": "27-0000",
            "practicing": true,
            "slug": "coaches-and-scouts",
            "standard": "soc_2018",
            "title": "Coaches and Scouts"
          }
        ],
        "seniority": "distinguished",
        "standing": "established"
      },
      "first_appearance_at": "2022-09-07T12:31:55Z",
      "id": "6f4FefbjfX4Nll78K0yAMB",
      "last_appearance_at": "2026-10-16T19:34:33Z",
      "name": "Ryan Day",
      "slug": "ryan-day"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | Opaque pagination string to pass in the cursor parameter of the next request. |
| `has_more` | Boolean indicating whether additional records are available beyond the current page. |
| `data[].id` | Unique string identifier for the guest. |
| `data[].name` | Display name of the guest. |
| `data[].slug` | URL-safe slug representing the person. |
| `data[].appearance_count` | Total number of lifetime recorded episode appearances as a guest. |
| `data[].distinct_podcasts` | Number of unique podcast shows the guest has appeared on. |
| `data[].first_appearance_at` | ISO 8601 UTC timestamp of the guest's earliest recorded episode appearance. |
| `data[].last_appearance_at` | ISO 8601 UTC timestamp of the guest's most recent recorded episode appearance. |
| `data[].expertise.seniority` | Assessed professional seniority level, such as senior or distinguished. |

### Notes

- Pagination is cursor-based; when `has_more` is true, pass the `cursor` value along with unchanged filter parameters to fetch the next set of results.
- The `appeared_since` parameter expects a standard ISO 8601 date string.
- To find guests who are currently surging in episode bookings across shows, query [particle/people-guests-trending](/apis/particle/people-guests-trending) instead.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-guests.json`](../../../catalog/models/particle/people-guests.json) · Store page: https://www.sandbase.ai/model/particle/people-guests
