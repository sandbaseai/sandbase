# Particle Suitability Publisher Shows API: pricing, parameters and code examples

`particle/suitability-publisher-shows` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to build an inclusion or exclusion list inside one network: its shows by tier, or the ones exposed in a category.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/suitability-publisher-shows", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/suitability-publisher-shows', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/suitability-publisher-shows", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/suitability-publisher-shows", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/suitability-publisher-shows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |
| `sort` | string |  | risk_desc puts the riskiest first, risk_asc the safest, recently_evaluated the newest assessment.  |
| `tier` | string |  | Only these tiers, comma-separated to match any, for example UNSAFE,SENSITIVE.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `category` | string |  | Only shows exposed in this category.  |
| `treatment` | string |  | With category: only count exposure whose treatment equals this value.  |
| `min_prevalence` | string |  | With category: only count exposure at or above this prevalence. INCIDENTAL is any non-NONE prevalence.  |

## Details

The publisher's assessed shows with their latest tier, confidence and flagged categories. Per-category reasoning is left to suitability/show.

### When to use

Use to build an inclusion or exclusion list inside one network: its shows by tier, or the ones exposed in a category.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/suitability-publisher-shows" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher. |
| `tier` | string | No | Only these tiers, comma-separated to match any, for example UNSAFE,SENSITIVE. |
| `category` | string | No | Only shows exposed in this category. |
| `min_prevalence` | string | No | With category: only count exposure at or above this prevalence. INCIDENTAL is any non-NONE prevalence. |
| `treatment` | string | No | With category: only count exposure whose treatment equals this value. |
| `sort` | string | No | risk_desc puts the riskiest first, risk_asc the safest, recently_evaluated the newest assessment. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "podcast": {},
      "overall_tier": "<overall_tier>",
      "confidence": "<confidence>",
      "flagged_categories": [],
      "evaluated_at": "<evaluated_at>"
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/suitability-publisher-shows.json`](../../../catalog/models/particle/suitability-publisher-shows.json) · Store page: https://www.sandbase.ai/model/particle/suitability-publisher-shows
