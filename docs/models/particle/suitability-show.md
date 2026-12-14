# Particle Suitability Show API: pricing, parameters and code examples

`particle/suitability-show` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for whether a show is safe to advertise on and in which categories it is exposed, with the evidence.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/suitability-show", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/suitability-show', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/suitability-show", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/suitability-show", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/suitability-show` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `include` | string |  | Optional sections, comma-separated: trend for the comparison against the prior assessment, history for the list of prior assessments.  |

## Details

The show's latest brand-suitability assessment, returned directly: overall tier, per-category prevalence and treatment across the 12 categories, evidence excerpts and methodology. 404 when not yet analysed.

### When to use

Use for whether a show is safe to advertise on and in which categories it is exposed, with the evidence. The tier alone rides on every show record as suitability_tier.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/suitability-show" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `include` | string | No | Optional sections, comma-separated: trend for the comparison against the prior assessment, history for the list of prior assessments. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "overall_tier": "<overall_tier>",
  "confidence": "<confidence>",
  "summary": "<summary>",
  "categories": [],
  "methodology": "<methodology>",
  "episodes_analyzed": 0,
  "sample_episode_ids": [],
  "sample_window_start_at": "<sample_window_start_at>",
  "sample_window_end_at": "<sample_window_end_at>",
  "evaluated_at": "<evaluated_at>",
  "trend": {},
  "history": []
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/suitability-show.json`](../../../catalog/models/particle/suitability-show.json) · Store page: https://www.sandbase.ai/model/particle/suitability-show
