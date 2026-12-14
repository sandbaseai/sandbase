# Particle Rankings Charts API: pricing, parameters and code examples

`particle/rankings-charts` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for today's chart: the US Apple overall top podcasts with no arguments, or a country and category.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/rankings-charts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/rankings-charts', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/rankings-charts", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/rankings-charts", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/rankings-charts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `source` | string |  | Ranking source platform.  |
| `country` | string |  | ISO 3166-1 alpha-2 country code, for example us, gb, jp. Case-insensitive.  |
| `max_rank` | number |  | Highest-numbered rank to include.  |
| `min_rank` | number |  | Lowest-numbered rank to include.  |
| `chart_type` | string |  | Chart variant within the source. Only top_podcasts exists today.  |
| `podcast_id` | string |  | Only this show's current chart appearances across the matching slots.  |
| `category_slug` | string |  | Category slug, for example comedy or business. Omit for the overall chart.  |

## Details

Returns current podcast chart rankings ordered ascending by rank up to position 200. It defaults to the US Apple overall top podcasts chart when called without parameters, but can filter by country, category, rank range, or specific podcast ID.

### Use cases

- Display the current top 25 podcasts in the United States overall chart.
- Monitor where a specific podcast currently ranks across active chart categories using its ID.
- Fetch the top 10 podcasts in a specific regional category like comedy in Great Britain.
- Track current leaderboard changes by polling top-ranking positions periodically.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/rankings-charts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `source` | string | No | Ranking source platform. |
| `chart_type` | string | No | Chart variant within the source. Only top_podcasts exists today. |
| `country` | string | No | ISO 3166-1 alpha-2 country code, for example us, gb, jp. Case-insensitive. |
| `category_slug` | string | No | Category slug, for example comedy or business. Omit for the overall chart. |
| `podcast_id` | string | No | Only this show's current chart appearances across the matching slots. |
| `min_rank` | number | No | Lowest-numbered rank to include. |
| `max_rank` | number | No | Highest-numbered rank to include. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "captured_at": "2026-12-13T00:40:48.868358Z",
      "chart_total": 200,
      "chart_type": "top_podcasts",
      "country": "us",
      "external_id": "1200361736",
      "external_url": "https://podcasts.apple.com/us/podcast/the-daily/id1200361736?uo=2",
      "id": "727P81lIU24dG4Mcc0whvY",
      "is_current": true,
      "podcast": {
        "id": "1T88vwYCcGD71j6IkLI3SQ",
        "image_url": "https://image.simplecastcdn.com/images/7f2f4c05-9c2f-4deb-82b7-b538062bc22d/73549bf1-94b3-40ff-8aeb-b4054848ec1b/3000x3000/the-daily-album-art-original.jpg?a...",
        "popularity": 1,
        "slug": "the-daily",
        "title": "The Daily"
      },
      "rank": 1,
      "show": {
        "content_advisory_rating": "Clean",
        "description": "This is what the news should sound like. The biggest stories of our time, told by the best journalists in the world. Hosted by Michael Barbaro, Rachel Abrams...",
        "feed_url": "https://feeds.simplecast.com/Sl5CSM3S",
        "genres": [
          {
            "external_id": "1526",
            "name": "Daily News"
          }
        ],
        "image_url": "https://is1-ssl.mzstatic.com/image/thumb/Podcasts221/v4/ab/64/66/ab6466a9-9a7d-e20e-7a3d-bc5be37d29ce/mza_15084852813176276273.jpg/600x600bb.png",
        "latest_release_date": "2026-12-11T00:00:00Z",
        "name": "The Daily",
        "publisher": "The New York Times",
        "total_episodes": 2809
      },
      "source": "apple",
      "source_updated_at": "2026-12-12T23:40:46Z"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque pagination string used to retrieve the next page of chart results. |
| `has_more` | A boolean indicating whether additional ranked entries exist beyond the current page. |
| `data[].rank` | The podcast's integer position on the chart, starting at 1. |
| `data[].chart_total` | The total number of tracked positions available in this chart, such as 200. |
| `data[].country` | The two-letter ISO 3166-1 alpha-2 country code representing the chart's region. |
| `data[].captured_at` | The ISO 8601 UTC timestamp recording when this snapshot entry was captured. |
| `data[].podcast.id` | The internal platform identifier for the ranked podcast. |
| `data[].podcast.popularity` | A normalized popularity score between 0 and 1. |
| `data[].show.name` | The display title of the podcast show as provided by the chart source. |
| `data[].show.genres[].name` | The category or genre label assigned to the podcast show by the source platform. |

### Notes

- To find valid slugs for the category_slug and country parameters, consult [particle/rankings-categories](/apis/particle/rankings-categories) and [particle/rankings-countries](/apis/particle/rankings-countries).
- Pagination is handled using opaque cursor strings; supply the returned cursor alongside original filter values to fetch subsequent pages.
- When filtering by podcast_id, the response only returns the active ranking slots where that specific show appears rather than the entire chart.
- Rank limits can be bounded using min_rank and max_rank to fetch specific position bands within the 200 total chart slots.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/rankings-charts.json`](../../../catalog/models/particle/rankings-charts.json) · Store page: https://www.sandbase.ai/model/particle/rankings-charts
