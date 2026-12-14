# Particle Rankings Show Summary API: pricing, parameters and code examples

`particle/rankings-show-summary` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for how big a show is on the charts in one call: its best rank and how widely it charts.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/rankings-show-summary", "id": "the-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/rankings-show-summary', {'id': 'the-daily'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/rankings-show-summary", {
  "id": "the-daily"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/rankings-show-summary", sandbase.Params{
	"id": "the-daily",
})
```

Same call via the path form: `POST /v1/api/particle/rankings-show-summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |

## Details

This API returns an aggregated overview of a podcast's chart performance across platforms, regions, and categories. It provides total appearance counts, the show's all-time best ranking, and a breakdown grouped by chart source. The endpoint requires an identifier such as a show slug, Particle ID, or Apple collection ID.

### Use cases

- Assess a podcast's global chart reach across Apple and Spotify using a single query.
- Display high-level rank metrics and peak position on a podcast analytics profile.
- Compare a show's performance across different listening platforms.
- Verify how many countries and categories a podcast actively charts in before sponsoring an episode.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/rankings-show-summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "the-daily"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "appearances_by_source": [
    {
      "best_country": "us",
      "best_rank": 1,
      "chart_count": 458,
      "source": "apple"
    }
  ],
  "best_rank": {
    "captured_at": "2026-12-13T23:03:39.133421Z",
    "chart_type": "top_podcasts",
    "country": "us",
    "rank": 1,
    "source": "apple"
  },
  "category_count": 2,
  "chart_count": 474,
  "country_count": 167,
  "podcast": {
    "id": "1T88vwYCcGD71j6IkLI3SQ",
    "image_url": "https://cdn.particle.pro/url/media/304b84f0-07b0-5265-b6b7-da5cf5aeb56e/379b8d1e88f8ce672addc53d842e9bb358aa77187c9613ef47e58803e738d14c",
    "popularity": 1,
    "slug": "the-daily",
    "title": "The Daily"
  },
  "source_count": 2
}
```

### Response fields

| Field | Meaning |
|---|---|
| `appearances_by_source[]` | List summarizing chart appearances, peak ranks, and top regions broken down by platform. |
| `appearances_by_source[].best_rank` | The highest numerical rank achieved by the podcast on that specific platform. |
| `appearances_by_source[].chart_count` | Total number of individual chart listings the podcast has appeared on for that source. |
| `best_rank.captured_at` | ISO 8601 timestamp indicating when the overall peak ranking was recorded. |
| `best_rank.chart_type` | The identifier of the specific chart where the overall best rank occurred, such as top_podcasts. |
| `category_count` | The number of distinct podcast categories where the show has appeared on the charts. |
| `chart_count` | The total number of charts across all platforms, countries, and categories where the show has placed. |
| `country_count` | The total number of distinct country charts the show has ranked in. |
| `podcast.slug` | The normalized text slug representing the podcast. |
| `source_count` | The number of distinct data sources or platforms tracking this podcast's rankings. |

### Notes

- Slugs used in the `id` field must come directly from API responses, as manually constructed slugs result in a 404 error.
- Valid values for `id` include podcast slugs, Particle IDs, and numeric Apple collection IDs.
- For detailed point-in-time ranking records over time, use [particle/rankings-show-history](/apis/particle/rankings-show-history).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/rankings-show-summary.json`](../../../catalog/models/particle/rankings-show-summary.json) · Store page: https://www.sandbase.ai/model/particle/rankings-show-summary
