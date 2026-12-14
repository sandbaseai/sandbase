# Particle Rankings History API: pricing, parameters and code examples

`particle/rankings-history` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for how a chart looked on past days, or how one show moved within it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/rankings-history"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/rankings-history', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/rankings-history", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/rankings-history", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/rankings-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Lower bound on captured_at, ISO 8601.  |
| `until` | string |  | Upper bound on captured_at, ISO 8601.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `source` | string |  | Ranking source platform.  |
| `country` | string |  | ISO 3166-1 alpha-2 country code, for example us, gb, jp. Case-insensitive.  |
| `chart_type` | string |  | Chart variant within the source. Only top_podcasts exists today.  |
| `podcast_id` | string |  | Only one show within the slot.  |
| `category_slug` | string |  | Category slug, for example comedy or business. Omit for the overall chart.  |

## Details

The Particle Rankings History API returns historical snapshots of podcast chart positions, ordered most recent first. It accepts filters for platform source, chart variant, country code, category, specific show ID, and ISO 8601 date ranges. Use this endpoint to inspect past chart states or analyze the movement of an individual show within a specific chart slot.

### Use cases

- Reconstruct past daily top podcast charts for a specific country or category.
- Track the historical rank changes of a single podcast over time within a designated chart slot.
- Compare ranking snapshots across different capture dates within a specific platform.
- Monitor how long a show maintained the top position on a country's chart.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/rankings-history" \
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
| `podcast_id` | string | No | Only one show within the slot. |
| `since` | string | No | Lower bound on captured_at, ISO 8601. |
| `until` | string | No | Upper bound on captured_at, ISO 8601. |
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
| `cursor` | Opaque pagination cursor string to pass in subsequent requests for the next page of records. |
| `has_more` | Boolean indicating whether additional records are available beyond the current page. |
| `data[].captured_at` | ISO 8601 timestamp recording when the ranking snapshot was captured. |
| `data[].chart_total` | Total number of positions tracked in the chart at the capture time. |
| `data[].rank` | Numeric position of the show on the chart, starting at 1. |
| `data[].is_current` | Boolean indicating whether the snapshot represents the active, current chart standing. |
| `data[].podcast.popularity` | Calculated popularity score of the podcast represented as a floating-point number between 0 and 1. |
| `data[].show.name` | Title of the podcast show as reported by the source platform. |
| `data[].show.genres[].name` | Name of a genre or category assigned to the show. |
| `data[].source_updated_at` | ISO 8601 timestamp indicating when the ranking platform last updated the chart. |

### Notes

- Pagination uses an opaque cursor string returned in `cursor`; pass this value into the `cursor` query parameter alongside the original filters to fetch next pages.
- Dates for `since` and `until` filter parameters must be formatted as ISO 8601 timestamps.
- To track one show across every chart rather than a single chart slot, use [particle/rankings-show-history](/apis/particle/rankings-show-history).
- Available chart types are currently limited to `top_podcasts`, and country codes require two-letter ISO 3166-1 alpha-2 strings (such as `us` or `gb`).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/rankings-history.json`](../../../catalog/models/particle/rankings-history.json) · Store page: https://www.sandbase.ai/model/particle/rankings-history
