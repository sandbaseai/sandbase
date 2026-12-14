# Particle Advertising Leaderboard Preview API: pricing, parameters and code examples

`particle/advertising-leaderboard-preview` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for a quick read of who is spending most on podcasts this week and who is climbing.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-leaderboard-preview"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-leaderboard-preview', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-leaderboard-preview", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-leaderboard-preview", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/advertising-leaderboard-preview` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `metric` | string |  | Metric to rank by.  |

## Details

The Particle Advertising Leaderboard Preview API returns the top 10 podcast ad sponsors over the trailing seven days, alongside their rank changes compared to a baseline period 30 days prior. It accepts an optional ranking metric in the request body, defaulting to ad count if omitted. Every caller receives the same shared preview board.

### Use cases

- Displaying a widget of top weekly podcast advertisers on an industry intelligence dashboard.
- Monitoring fast-moving brand spenders that are climbing rapidly in ad volume over the past month.
- Auditing competitive advertising reach across podcast titles and individual episodes.
- Identifying active corporate sponsors to target for upcoming podcast ad inventory sales.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-leaderboard-preview" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `metric` | string | No | Metric to rank by. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "movement": "up",
      "previous_rank": 4,
      "rank": 1,
      "rank_change": 3,
      "sponsor": {
        "ad_count": 11694,
        "company": {
          "domain": "progressivecommercial.com",
          "id": "progressivecommercial.com",
          "name": "Progressive Fleet & Specialty Programs"
        },
        "episode_reach": 3209,
        "first_seen_at": "2026-02-25T23:30:00Z",
        "id": "6Smqn0RtD1uCxWDbm7h4mj",
        "last_seen_at": "2026-12-13T16:00:00Z",
        "name": "Progressive",
        "podcast_reach": 973
      }
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].rank` | The current leaderboard position of the sponsor for the trailing seven-day period. |
| `data[].previous_rank` | The rank position held by the sponsor during the seven-day comparison window ending 30 days ago. |
| `data[].movement` | Directional change in ranking relative to the previous window, represented as 'up' or 'down'. |
| `data[].rank_change` | The net integer difference between the previous rank and the current rank. |
| `data[].sponsor.name` | The commercial brand or sponsor name associated with the ad placements. |
| `data[].sponsor.ad_count` | Total count of detected ad placements attributed to this sponsor during the trailing seven days. |
| `data[].sponsor.episode_reach` | Total count of distinct podcast episodes containing ads from this sponsor. |
| `data[].sponsor.podcast_reach` | Total count of distinct podcast shows containing ads from this sponsor. |
| `data[].sponsor.company.domain` | Primary web domain representing the sponsor's corporate parent organization. |
| `has_more` | Boolean flag indicating whether additional pages exist; always false on this preview endpoint. |

### Notes

- This endpoint is restricted to a fixed preview of the top 10 sponsors and does not support pagination (`has_more` is false).
- Request accepts an optional `metric` parameter (such as `ad_count`) to alter the ranking criterion.
- For expanded results, custom date windows, or deeper filtering, use the full [particle/advertising-leaderboard](/apis/particle/advertising-leaderboard) endpoint.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-leaderboard-preview.json`](../../../catalog/models/particle/advertising-leaderboard-preview.json) · Store page: https://www.sandbase.ai/model/particle/advertising-leaderboard-preview
