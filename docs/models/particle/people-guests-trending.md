# Particle People Guests Trending API: pricing, parameters and code examples

`particle/people-guests-trending` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for who is doing the podcast circuit right now: a book launch, a product unveil, a news moment, or someone new.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-guests-trending"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-guests-trending', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-guests-trending", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-guests-trending", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/people-guests-trending` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Inclusive start of the trend window. Default 30 days ago.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `topic_id` | string |  | Only guests with an in-window appearance under this topic.  |
| `suitability_tier_max` | string |  | Only appearances on podcasts at or below this IAB Tech Lab brand-suitability tier.  |
| `min_distinct_podcasts` | number |  | Minimum distinct shows appeared on inside the window. Default 2.  |
| `first_appearance_since` | string |  | Only guests whose first ever appearance is on or after this date: the new-on-the-scene cut.  |

## Details

This endpoint returns podcast guests whose recent cross-show interview activity significantly exceeds their historical baseline. It supports optional filtering by time window, distinct podcast thresholds, topic identifiers, brand-suitability tiers, and new-appearance cutoff dates. Requests require no mandatory body fields, using sensible defaults like a 30-day lookback window.

### Use cases

- Identify authors, founders, or public figures currently running active media tours for book or product launches.
- Track break-out guests who are appearing across multiple podcasts for the first time.
- Source high-momentum interview candidates tailored to specific topic areas.
- Filter media-circuit guests based on strict IAB brand-suitability safety thresholds.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-guests-trending" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `since` | string | No | Inclusive start of the trend window. Default 30 days ago. |
| `min_distinct_podcasts` | number | No | Minimum distinct shows appeared on inside the window. Default 2. |
| `first_appearance_since` | string | No | Only guests whose first ever appearance is on or after this date: the new-on-the-scene cut. |
| `topic_id` | string | No | Only guests with an in-window appearance under this topic. |
| `suitability_tier_max` | string | No | Only appearances on podcasts at or below this IAB Tech Lab brand-suitability tier. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "first_appearance_in_window": "2026-11-17T11:02:03Z",
      "guest": {
        "appearance_count": 81,
        "distinct_podcasts": 70,
        "expertise": {
          "fields": [
            {
              "code": "38",
              "level": 1,
              "slug": "economics",
              "standard": "anzsrc_for_2020",
              "title": "Economics"
            }
          ],
          "occupations": [
            {
              "code": "19-3041",
              "established": true,
              "level": 2,
              "parent_code": "19-0000",
              "practicing": true,
              "slug": "sociologists",
              "standard": "soc_2018",
              "title": "Sociologists"
            }
          ],
          "seniority": "senior",
          "standing": "established"
        },
        "first_appearance_at": "2023-05-30T13:12:15Z",
        "id": "5boYzzbMVjMWnmjk2zqFEQ",
        "last_appearance_at": "2026-12-11T13:22:29Z",
        "name": "Lindsay Owens",
        "slug": "lindsay-owens"
      },
      "last_appearance_at": "2026-12-11T13:22:29Z",
      "recent_appearances": 19
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | The opaque token used to retrieve the next page of results. |
| `has_more` | Indicates whether additional pages of results remain. |
| `data[].first_appearance_in_window` | The ISO 8601 timestamp of the guest's first podcast appearance within the specified trend window. |
| `data[].last_appearance_at` | The ISO 8601 timestamp of the guest's most recent podcast interview. |
| `data[].recent_appearances` | The total number of podcast interviews the guest participated in during the trend window. |
| `data[].guest.id` | The unique identifier string for the guest. |
| `data[].guest.name` | The full name of the podcast guest. |
| `data[].guest.appearance_count` | The cumulative lifetime count of podcast interviews logged for this guest. |
| `data[].guest.distinct_podcasts` | The number of unique podcast series the guest has appeared on over their lifetime. |
| `data[].guest.expertise.occupations[]` | Standardized occupation taxonomy entries categorized under SOC 2018 or ANZSRC codes. |

### Notes

- Pagination is handled via an opaque `cursor` string and boolean `has_more` indicator; identical filter parameters must accompany the cursor token on subsequent requests.
- Perennial regulars, daily show contributors, and recurring co-hosts are systematically excluded from this endpoint to highlight temporary promotional surges.
- For steady-state guest lookups and non-surging directory searches, query [particle/people-guests](/apis/particle/people-guests) instead.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-guests-trending.json`](../../../catalog/models/particle/people-guests-trending.json) · Store page: https://www.sandbase.ai/model/particle/people-guests-trending
