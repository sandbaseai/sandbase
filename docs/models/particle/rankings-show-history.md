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
  -d '{"model": "particle/rankings-show-history", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/rankings-show-history', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/rankings-show-history", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/rankings-show-history", sandbase.Params{
	"id": "<id>",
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

The show's historical rank entries across chart slots, optionally narrowed to one source, country, category or date range.

### When to use

Use for a show's chart trajectory over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/rankings-show-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "id": "<id>",
      "rank": 0,
      "previous_rank": 0,
      "source": "<source>",
      "chart_type": "<chart_type>",
      "country": "<country>",
      "category": {},
      "show": {},
      "podcast": {},
      "external_id": "<external_id>",
      "external_url": "<external_url>",
      "captured_at": "<captured_at>",
      "is_current": false,
      "chart_total": 0,
      "reach_pct": 0,
      "growth_indicator": "<growth_indicator>",
      "weekly_avg_downloads": 0,
      "view_count": 0,
      "channel_subscriber_count": 0,
      "source_updated_at": "<source_updated_at>"
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/rankings-show-history.json`](../../../catalog/models/particle/rankings-show-history.json) · Store page: https://www.sandbase.ai/model/particle/rankings-show-history
