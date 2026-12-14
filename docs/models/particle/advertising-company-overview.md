# Particle Advertising Company Overview API: pricing, parameters and code examples

`particle/advertising-company-overview` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for a company's podcast advertising footprint in one call, across all its brands.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-company-overview", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-company-overview', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-company-overview", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-company-overview", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-company-overview` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |

## Details

A company's podcast advertising, returned directly: totals, reach, read-type split and recent placements, across every sponsor linked to it.

### When to use

Use for a company's podcast advertising footprint in one call, across all its brands. For the show list use advertising/company/shows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-company-overview" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `since` | string | No | Only episodes published on or after this ISO 8601 date or date-time. |
| `until` | string | No | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company_id": "<company_id>",
  "slug": "<slug>",
  "total_ads": 0,
  "podcast_reach": 0,
  "episode_reach": 0,
  "read_type_breakdown": {},
  "recent_ads": []
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-company-overview.json`](../../../catalog/models/particle/advertising-company-overview.json) · Store page: https://www.sandbase.ai/model/particle/advertising-company-overview
