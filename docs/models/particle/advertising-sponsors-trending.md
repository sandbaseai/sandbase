# Particle Advertising Sponsors Trending API: pricing, parameters and code examples

`particle/advertising-sponsors-trending` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for which advertisers are ramping podcast spend right now, by airdate.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-sponsors-trending"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-sponsors-trending', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-sponsors-trending", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-sponsors-trending", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/advertising-sponsors-trending` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `window_days` | number |  | Length of each comparison window; the trailing window is ranked against the equal window before it.  |
| `min_podcast_reach` | number |  | Only sponsors whose in-window ads span at least this many shows.  |

## Details

The Particle Advertising Sponsors Trending API returns a list of podcast sponsors whose advertising frequency is growing most rapidly, ordered by the absolute increase in ad counts between two consecutive time periods. It accepts optional configuration parameters including comparison window length, minimum show reach thresholds, pagination limits, and cursors.

### Use cases

- Identify podcast advertisers currently ramping up spend across recent broadcast windows.
- Prospect for active ad buyers by filtering for brands expanding into multiple distinct shows.
- Track sudden shifts in competitor podcast advertising budgets over configurable intervals.
- Monitor ad insertion velocity to spot emerging brand campaigns by airdate.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-sponsors-trending" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `window_days` | number | No | Length of each comparison window; the trailing window is ranked against the equal window before it. |
| `min_podcast_reach` | number | No | Only sponsors whose in-window ads span at least this many shows. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "ad_count_delta": 5149,
      "last_ad_at": "2026-12-13T16:21:49Z",
      "previous_ad_count": 2538,
      "recent_ad_count": 7687,
      "sponsor": {
        "ad_count": 7687,
        "company": {
          "domain": "anthropic.com",
          "id": "anthropic.com",
          "name": "Anthropic",
          "slug": "anthropic"
        },
        "episode_reach": 2258,
        "first_seen_at": "2026-03-01T13:00:00Z",
        "id": "4RZs35jWIXejimaDj8N1yd",
        "last_seen_at": "2026-12-13T16:21:49Z",
        "name": "Anthropic",
        "podcast_reach": 689
      }
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | Opaque pagination cursor string to fetch the subsequent page of results. |
| `has_more` | Boolean indicating whether additional records exist beyond the current page. |
| `data[].ad_count_delta` | Integer increase in total ad occurrences between the previous window and the recent window. |
| `data[].recent_ad_count` | Total count of ad spots detected for the sponsor during the recent comparison window. |
| `data[].previous_ad_count` | Total count of ad spots detected for the sponsor during the baseline comparison window prior to the recent window. |
| `data[].last_ad_at` | ISO 8601 UTC timestamp marking the most recent ad appearance recorded for the sponsor. |
| `data[].sponsor.id` | Unique string identifier for the sponsor entity. |
| `data[].sponsor.name` | Display name of the sponsor. |
| `data[].sponsor.podcast_reach` | Total number of unique podcast shows running advertisements for this sponsor. |
| `data[].sponsor.company.domain` | Primary web domain associated with the sponsor's corporate profile. |

### Notes

- Pagination is handled using an opaque `cursor` string and a boolean `has_more` field; all original request parameters must be maintained across paginated calls.
- Comparison periods are defined by `window_days`, ranking sponsors by the difference between the trailing window of that length and the identical duration preceding it.
- Use `min_podcast_reach` to exclude advertisers whose ad surges are concentrated in only one or two shows.
- For broader historical placement statistics or total ad volume rankings, refer to [particle/advertising-leaderboard](/apis/particle/advertising-leaderboard) and [particle/advertising-timeseries](/apis/particle/advertising-timeseries).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-sponsors-trending.json`](../../../catalog/models/particle/advertising-sponsors-trending.json) · Store page: https://www.sandbase.ai/model/particle/advertising-sponsors-trending
