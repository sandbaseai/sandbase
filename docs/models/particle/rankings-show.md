# Particle Rankings Show API: pricing, parameters and code examples

`particle/rankings-show` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for where a show charts today, everywhere it charts.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/rankings-show", "id": "the-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/rankings-show', {'id': 'the-daily'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/rankings-show", {
  "id": "the-daily"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/rankings-show", sandbase.Params{
	"id": "the-daily",
})
```

Same call via the path form: `POST /v1/api/particle/rankings-show` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

The Particle Rankings Show API returns every active chart placement for a podcast across different platforms, countries, and categories. It requires a podcast identifier, which can be an official slug, a Particle ID, or an Apple collection ID. Optional parameters allow controlling the number of records returned and paginating through results.

### Use cases

- Identify all regional and category-specific charts where a podcast is currently ranked.
- Monitor real-time ranking positions for a show across international markets.
- Audit chart presence differences between broad genres and specific subcategories.
- Track the total size of each chart alongside the show's specific position to measure relative performance.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/rankings-show" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "the-daily"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "available_countries": [
    "ae"
  ],
  "data": [
    {
      "captured_at": "2026-12-14T07:23:31.551314Z",
      "chart_total": 200,
      "chart_type": "top_podcasts",
      "country": "ae",
      "external_id": "1200361736",
      "external_url": "https://podcasts.apple.com/ae/podcast/the-daily/id1200361736?uo=2",
      "id": "3XMEB3UZUMOn1HdlCP0PBm",
      "is_current": true,
      "podcast": {
        "id": "1T88vwYCcGD71j6IkLI3SQ",
        "image_url": "https://image.simplecastcdn.com/images/7f2f4c05-9c2f-4deb-82b7-b538062bc22d/73549bf1-94b3-40ff-8aeb-b4054848ec1b/3000x3000/the-daily-album-art-original.jpg?a...",
        "popularity": 1,
        "slug": "the-daily",
        "title": "The Daily"
      },
      "rank": 15,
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
        "latest_release_date": "2026-12-12T00:00:00Z",
        "name": "The Daily",
        "publisher": "The New York Times",
        "total_episodes": 2810
      },
      "source": "apple",
      "source_updated_at": "2026-12-14T06:23:29Z"
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `available_countries[]` | Two-letter ISO country code where chart data is available for this show. |
| `data[].chart_type` | Type or name of the chart, such as top_podcasts. |
| `data[].country` | Two-letter ISO country code indicating where the chart appearance is recorded. |
| `data[].rank` | The podcast's integer ranking position on the specified chart. |
| `data[].chart_total` | Total number of ranked entries tracked on that specific chart. |
| `data[].category.name` | Name of the chart category or genre, when the placement is category-specific. |
| `data[].source` | Platform providing the chart data, such as apple. |
| `data[].captured_at` | ISO 8601 timestamp indicating when the ranking record was collected. |
| `has_more` | Boolean flag indicating whether additional pages of chart appearances are available. |

### Notes

- Podcast slugs must be taken directly from API responses; constructing your own slug results in a 404 error.
- Omitting the limit parameter returns all chart appearances across all platforms and regions.
- Pagination is handled via an opaque cursor string, which must be submitted alongside the original filter parameters.
- For an aggregated high-level overview rather than individual chart positions, query [particle/rankings-show-summary](/apis/particle/rankings-show-summary).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/rankings-show.json`](../../../catalog/models/particle/rankings-show.json) · Store page: https://www.sandbase.ai/model/particle/rankings-show
