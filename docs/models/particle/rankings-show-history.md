# Particle Rankings Show History API: pricing, parameters and code examples

`particle/rankings-show-history` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for a show's chart trajectory over time.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/rankings-show-history", "id": "the-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/rankings-show-history', {'id': 'the-daily'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/rankings-show-history", {
  "id": "the-daily"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/rankings-show-history", sandbase.Params{
	"id": "the-daily",
})
```

Same call via the path form: `POST /v1/api/particle/rankings-show-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Lower bound on captured_at, ISO 8601.  |
| `until` | string |  | Upper bound on captured_at, ISO 8601.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `source` | string |  | Ranking source platform.  |
| `country` | string |  | ISO 3166-1 alpha-2 country code, for example us, gb, jp. Case-insensitive.  |
| `chart_type` | string |  | Chart variant within the source. Only top_podcasts exists today.  |
| `category_slug` | string |  | Category slug, for example comedy or business. Omit for the overall chart.  |

## Details

Returns historical chart ranking entries over time for a specific podcast across platforms, countries, and categories. The request requires a podcast identifier such as a show slug, Particle ID, or Apple collection ID. Results can be filtered by ranking platform, country code, category slug, and ISO 8601 timestamp boundaries.

### Use cases

- Plotting a podcast's historical rank movements across specific regional Apple podcast charts over time.
- Evaluating the impact of a high-profile guest or marketing campaign on show chart positions.
- Comparing chart longevity in general top charts versus niche category sub-charts.
- Exporting raw time-series chart data to build proprietary ranking analytics dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/rankings-show-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "the-daily"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `source` | string | No | Ranking source platform. |
| `chart_type` | string | No | Chart variant within the source. Only top_podcasts exists today. |
| `country` | string | No | ISO 3166-1 alpha-2 country code, for example us, gb, jp. Case-insensitive. |
| `category_slug` | string | No | Category slug, for example comedy or business. Omit for the overall chart. |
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
      "captured_at": "2026-12-14T15:42:19.787831Z",
      "category": {
        "external_id": "1489",
        "name": "News",
        "slug": "news"
      },
      "chart_total": 200,
      "chart_type": "top_podcasts",
      "country": "bb",
      "external_id": "1200361736",
      "external_url": "https://podcasts.apple.com/bb/podcast/the-daily/id1200361736?uo=2",
      "id": "10Ti1G0yiUv7GpvZwQbGV0",
      "is_current": true,
      "podcast": {
        "id": "1T88vwYCcGD71j6IkLI3SQ",
        "image_url": "https://image.simplecastcdn.com/images/7f2f4c05-9c2f-4deb-82b7-b538062bc22d/73549bf1-94b3-40ff-8aeb-b4054848ec1b/3000x3000/the-daily-album-art-original.jpg?a...",
        "popularity": 1,
        "slug": "the-daily",
        "title": "The Daily"
      },
      "rank": 3,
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
        "latest_release_date": "2026-12-14T00:00:00Z",
        "name": "The Daily",
        "publisher": "The New York Times",
        "total_episodes": 2811
      },
      "source": "apple",
      "source_updated_at": "2026-12-14T14:42:17Z"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].captured_at` | ISO 8601 timestamp indicating when the ranking record was observed and recorded. |
| `data[].rank` | The numeric position of the show on the specified chart at capture time. |
| `data[].chart_total` | The total number of charted positions tracked for this specific chart. |
| `data[].country` | The two-letter ISO 3166-1 alpha-2 country code representing the regional chart. |
| `data[].category.slug` | The URL-friendly slug identifier for the chart category, or omitted for overall charts. |
| `data[].source` | The ranking platform source, such as apple. |
| `data[].is_current` | Boolean flag indicating whether this chart placement represents the current active ranking. |
| `data[].podcast.slug` | The standard slug identifier of the podcast associated with the rank record. |
| `cursor` | An opaque string used in subsequent requests to retrieve the next page of records. |
| `has_more` | Boolean flag indicating if additional pages of historical ranking data are available. |

### Notes

- Pagination uses an opaque cursor string via the `cursor` parameter; retain all initial filter parameters when requesting subsequent pages.
- Podcast slugs must be taken directly from API responses, as manually constructed slugs will result in a 404 response.
- Date filters `since` and `until` require full ISO 8601 formatted timestamp strings.
- To view aggregated performance metrics instead of raw historical records, use [particle/rankings-show-summary](/apis/particle/rankings-show-summary).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/rankings-show-history.json`](../../../catalog/models/particle/rankings-show-history.json) · Store page: https://www.sandbase.ai/model/particle/rankings-show-history
