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
  -d '{"model": "particle/rankings-show-summary", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/rankings-show-summary', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/rankings-show-summary", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/rankings-show-summary", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/rankings-show-summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |

## Details

The show's chart presence in one record: counts of slots, sources, countries and categories it appears on, its single best rank, and a per-source breakdown.

### When to use

Use for how big a show is on the charts in one call: its best rank and how widely it charts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/rankings-show-summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "podcast": {},
  "chart_count": 0,
  "source_count": 0,
  "country_count": 0,
  "category_count": 0,
  "best_rank": {},
  "appearances_by_source": []
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/rankings-show-summary.json`](../../../catalog/models/particle/rankings-show-summary.json) · Store page: https://www.sandbase.ai/model/particle/rankings-show-summary
