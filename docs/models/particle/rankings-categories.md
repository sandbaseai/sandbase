# Particle Rankings Categories API: pricing, parameters and code examples

`particle/rankings-categories` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use to find the category_slug the chart capabilities take.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/rankings-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/rankings-categories', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/rankings-categories", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/rankings-categories", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/rankings-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `source` | string |  | Ranking source platform.  |

## Details

The Particle Rankings Categories API returns all podcast categories that currently have active chart data, including their external platform identifiers and supported sources. Requests accept optional parameters for filtering by source platform and controlling pagination via limit and cursor tokens. When no limit is specified, the endpoint retrieves the complete list of available categories.

### Use cases

- Look up valid category slugs to supply as filters when querying chart rankings in other endpoints.
- Map category IDs from Apple Podcasts or Spotify to internal catalog classifications.
- Verify which podcast categories currently have sufficient chart activity on specific platforms.
- Build navigation menus for podcast directory browsers based on active ranking categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/rankings-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `source` | string | No | Ranking source platform. |
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "current_chart_count": 179,
      "external_id": "1301",
      "name": "Arts",
      "slug": "arts",
      "sources": [
        "apple"
      ]
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data` | An array containing category records that currently have active ranking chart data. |
| `data[].current_chart_count` | The total number of active charts currently tracking rankings within this category. |
| `data[].external_id` | The external category identifier used by the source platform, represented as a string. |
| `data[].name` | The display name of the podcast category, such as Arts or Business. |
| `data[].slug` | The URL-friendly slug for the category, used as an input parameter for chart-related APIs. |
| `data[].sources` | A list of platforms that provide ranking charts for this category, such as apple or spotify. |
| `has_more` | A boolean indicating whether additional categories are available beyond the current page. |

### Notes

- To paginate through results when using limit, pass the cursor from the previous response along with the exact same filter parameters.
- Category slugs retrieved from data[].slug can be passed directly to [particle/rankings-charts](/apis/particle/rankings-charts) to filter chart queries.
- If limit is omitted from the request, the API returns the entire catalog of categories with active charts in a single response.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/rankings-categories.json`](../../../catalog/models/particle/rankings-categories.json) · Store page: https://www.sandbase.ai/model/particle/rankings-categories
