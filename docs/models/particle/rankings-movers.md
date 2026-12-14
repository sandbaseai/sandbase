# Particle Rankings Movers API: pricing, parameters and code examples

`particle/rankings-movers` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for what debuted, climbed, fell or dropped off a chart since yesterday or over a window.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/rankings-movers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/rankings-movers', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/rankings-movers", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/rankings-movers", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/rankings-movers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return.  |
| `change` | string |  | Which changes: up, down, new debuts, exits, or all.  |
| `source` | string |  | Ranking source platform.  |
| `country` | string |  | ISO 3166-1 alpha-2 country code, for example us, gb, jp. Case-insensitive.  |
| `chart_type` | string |  | Chart variant within the source. Only top_podcasts exists today.  |
| `window_days` | number |  | Compare against the snapshot this many days ago.  |
| `category_slug` | string |  | Category slug, for example comedy or business. Omit for the overall chart.  |

## Details

The Particle Rankings Movers API returns podcasts whose chart positions changed between a live snapshot and a past comparison snapshot, omitting stable rows. It accepts optional filter parameters including platform source, chart type, country code, category slug, comparison window in days, movement direction, and result limit. It provides details on newly debuting, exiting, climbing, and falling shows along with their current ranking and metadata.

### Use cases

- Identify newly debuting podcasts that broke into the top charts over the past 24 hours.
- Track podcasts that fell off the charts across specific country markets over a selected time window.
- Build alert systems to notify producers when a show moves up or down in category-specific rankings.
- Monitor top-performing podcasts gaining significant ranking momentum for talent discovery or advertising opportunities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/rankings-movers" \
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
| `window_days` | number | No | Compare against the snapshot this many days ago. |
| `change` | string | No | Which changes: up, down, new debuts, exits, or all. |
| `limit` | number | No | Maximum records to return. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "captured_at": "2026-12-13T00:40:48.868358Z",
      "change": "new",
      "chart_total": 200,
      "chart_type": "top_podcasts",
      "country": "us",
      "debut": false,
      "external_id": "1502871393",
      "external_url": "https://podcasts.apple.com/us/podcast/all-in-with-chamath-jason-sacks-friedberg/id1502871393?uo=2",
      "first_charted_at": "2026-05-06T00:57:45.432519Z",
      "id": "7f0iKkAvA1Q8X8ZDxtIgEc",
      "is_current": true,
      "podcast": {
        "id": "4t9PU1WkzOroEXfBl6ia7r",
        "image_url": "https://static.libsyn.com/p/assets/a/9/c/b/a9cb4d1dadb1ea21/all-in_logo.png",
        "popularity": 0.9994878579659425,
        "slug": "all-in",
        "title": "All-In with Chamath, Jason, Sacks & Friedberg"
      },
      "rank": 29,
      "show": {
        "content_advisory_rating": "Clean",
        "description": "Industry veterans, degenerate gamblers & besties Chamath Palihapitiya, Jason Calacanis, David Sacks & David Friedberg cover all things economic, tech, politi...",
        "feed_url": "https://rss.libsyn.com/shows/254861/destinations/1928300.xml",
        "genres": [
          {
            "external_id": "1318",
            "name": "Technology"
          }
        ],
        "image_url": "https://is1-ssl.mzstatic.com/image/thumb/Podcasts124/v4/c7/d2/92/c7d292ea-44b3-47ff-2f5e-74fa5b23db6c/mza_7005270671777648882.png/600x600bb.png",
        "latest_release_date": "2026-12-04T00:00:00Z",
        "name": "All-In with Chamath, Jason, Sacks & Friedberg",
        "publisher": "All-In Podcast, LLC",
        "total_episodes": 450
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
| `cursor` | Opaque pagination cursor string used to fetch the next page of results. |
| `has_more` | Boolean flag indicating whether additional pages of mover results are available. |
| `data[].id` | Unique identifier string for the individual ranking movement record. |
| `data[].rank` | Current position of the podcast on the specified chart, represented as an integer. |
| `data[].change` | Type of rank movement relative to the comparison snapshot, such as new, exit, up, or down. |
| `data[].chart_total` | Total number of positions tracked on the chart, such as 200. |
| `data[].is_current` | Boolean indicating whether the entry is currently on the chart (false for exited shows). |
| `data[].podcast.id` | Unique platform identifier string for the associated podcast entity. |
| `data[].podcast.popularity` | Floating-point score between 0 and 1 indicating the overall popularity of the podcast. |
| `data[].show.name` | Full title string of the podcast show as reported by the chart source. |

### Notes

- The country parameter expects an ISO 3166-1 alpha-2 code (case-insensitive, such as 'us' or 'gb'), and window_days accepts an integer count of days for the comparison baseline.
- Filter movements using the change parameter with values 'up', 'down', 'new', 'exit', or 'all'.
- Pagination is cursor-based; pass the returned cursor string in subsequent requests when has_more is true.
- To look up the complete ranking trajectory for a specific show found in this endpoint, use [particle/rankings-show-history](/apis/particle/rankings-show-history).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/rankings-movers.json`](../../../catalog/models/particle/rankings-movers.json) · Store page: https://www.sandbase.ai/model/particle/rankings-movers
