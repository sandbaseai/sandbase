# Particle Advertising Sponsors API: pricing, parameters and code examples

`particle/advertising-sponsors` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to find a sponsor by name or by company and pick up its id.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-sponsors"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-sponsors', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-sponsors", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-sponsors", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/advertising-sponsors` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Sponsor name, case-insensitive partial match.  |
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Scope each sponsor's counts to ads from episodes published on or after this date. Sponsors with no activity in the window are still listed.  |
| `until` | string |  | Scope each sponsor's counts to ads from episodes published before this date.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `company_id` | string |  | Only sponsors linked to this company, by id, domain or entity slug.  |

## Details

Returns a paginated list of podcast advertising sponsors alongside aggregate metrics such as total ad count, podcast reach, and episode reach. It accepts optional filters including text queries, company identifiers, date ranges, and page size limits. Use this endpoint to look up sponsor IDs and baseline reach metrics across podcast campaigns.

### Use cases

- Search for a sponsor by brand name to retrieve its unique sponsor ID.
- List all advertising sponsor entities associated with a specific company domain or identifier.
- Evaluate total ad volume and episode reach for specific sponsors within a given date window.
- Identify sponsor IDs needed to query granular ad segments or show associations via sibling endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-sponsors" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | No | Sponsor name, case-insensitive partial match. |
| `company_id` | string | No | Only sponsors linked to this company, by id, domain or entity slug. |
| `since` | string | No | Scope each sponsor's counts to ads from episodes published on or after this date. Sponsors with no activity in the window are still listed. |
| `until` | string | No | Scope each sponsor's counts to ads from episodes published before this date. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "ad_count": 18928,
      "company": {
        "domain": "fredmeyer.com",
        "id": "fredmeyer.com",
        "name": "Fred Meyer",
        "slug": "fred-meyer"
      },
      "episode_reach": 11216,
      "first_seen_at": "2026-03-01T06:30:00Z",
      "id": "2t78OdJOXZd8oj8vCymPzM",
      "last_seen_at": "2026-12-13T16:47:00Z",
      "name": "Fred Meyer",
      "podcast_reach": 3457
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string token used to fetch the subsequent page of results. |
| `has_more` | A boolean indicating whether additional pages of sponsors are available. |
| `data[].id` | The unique identifier string for the sponsor entity. |
| `data[].name` | The display name of the sponsor. |
| `data[].episode_reach` | The total count of distinct podcast episodes containing ads from this sponsor. |
| `data[].podcast_reach` | The total count of distinct podcast shows containing ads from this sponsor. |
| `data[].first_seen_at` | The ISO 8601 UTC timestamp indicating when an ad from this sponsor was first detected. |
| `data[].last_seen_at` | The ISO 8601 UTC timestamp indicating the most recent detection of an ad from this sponsor. |
| `data[].company.id` | The identifier of the parent company linked to the sponsor, often matching its web domain. |

### Notes

- Pagination is handled via the `cursor` parameter; pass the string from a response into subsequent requests while retaining identical filter parameters.
- Filtering with `since` and `until` scopes the ad metrics to episodes released within that window, but sponsors with zero activity in that frame will still appear in results.
- For ranking top spenders by ad volume rather than searching for specific entities, consult [particle/advertising-leaderboard](/apis/particle/advertising-leaderboard).
- Once you have a sponsor's `id`, query [particle/advertising-sponsor](/apis/particle/advertising-sponsor) for individual profile details or [particle/advertising-sponsor-shows](/apis/particle/advertising-sponsor-shows) to inspect specific podcast placements.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-sponsors.json`](../../../catalog/models/particle/advertising-sponsors.json) · Store page: https://www.sandbase.ai/model/particle/advertising-sponsors
