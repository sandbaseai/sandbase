# Particle Charts List API: pricing, parameters and code examples

`particle/charts-list` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.1 per call · **Modes:** sync

Use to see which charts exist (all, tv-series, movies, video-games, nfl, nba, guests and so on) and who leads each, before fetching one with charts/chart.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.1)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/charts-list"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/charts-list', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/charts-list", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/charts-list", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/charts-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `window` | string |  | Measurement window of the edition. Composite charts (all, all-entertainment, all-sports) post 7d only.  |

## Details

Returns a catalog of available entity charts alongside the current edition date, processing status, supported measurement windows, and the top-ranked entity for each category. It accepts an optional window parameter to filter editions by tracking duration.

### Use cases

- Discover available chart categories and slugs before fetching full leaderboards with particle/charts-chart.
- Display a high-level overview of top-ranking entities across movies, TV series, and other categories.
- Verify the computation and narrative enrichment status of the latest chart editions.
- Identify which measurement windows (such as 24h or 7d) are supported for each category.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/charts-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `window` | string | No | Measurement window of the edition. Composite charts (all, all-entertainment, all-sports) post 7d only. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "category_name": "All Entertainment",
      "category_slug": "all-entertainment",
      "computed_at": "2026-12-13T10:03:13.155985Z",
      "edition_date": "2026-12-13",
      "enriched_at": "2026-12-13T10:10:41.478241Z",
      "group": "entertainment",
      "leader": {
        "entity": {
          "description": "Video game",
          "id": "1GmOP1C40zxkARQPgx",
          "image_url": "https://cdn.particle.pro/url/media/kge/g/11t5b0qczk/a6819e90fca104c892102c9095596b8696c5cad2fdded7781b04b611ba48a6ff",
          "name": "The Witcher IV",
          "slug": "the-witcher-4",
          "type": {
            "name": "Video Game",
            "slug": "video-game"
          },
          "wikipedia_url": "https://en.wikipedia.org/wiki/The_Witcher_IV"
        },
        "type": "entity"
      },
      "source": "mentions",
      "status": "enriched",
      "window": "7d",
      "windows": [
        "7d"
      ]
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].category_slug` | The unique URL-safe slug for the chart category, used to request category-specific leaderboards. |
| `data[].category_name` | The human-readable display name of the chart category. |
| `data[].edition_date` | The date of the current edition formatted as YYYY-MM-DD. |
| `data[].status` | The enrichment status of the chart edition, such as enriched. |
| `data[].leader.entity.id` | The unique alphanumeric identifier for the entity holding rank 1 in the chart. |
| `data[].leader.entity.name` | The display name of the entity holding rank 1 in the chart. |
| `data[].windows[]` | List of valid measurement window strings supported by this chart category, such as 7d or 24h. |
| `has_more` | Boolean flag indicating whether additional chart categories remain to be paginated. |

### Notes

- Composite charts (such as all, all-entertainment, and all-sports) only generate 7d editions.
- Use category slugs returned in this list to fetch complete ranking rosters using [particle/charts-chart](/apis/particle/charts-chart).
- Pagination is reflected by the has_more boolean flag in the response payload.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/charts-list.json`](../../../catalog/models/particle/charts-list.json) · Store page: https://www.sandbase.ai/model/particle/charts-list
