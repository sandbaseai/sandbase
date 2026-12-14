# Particle Advertising Show API: pricing, parameters and code examples

`particle/advertising-show` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for who sponsors a show and how heavily it is monetised.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-show", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-show', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-show", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-show", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-show` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |

## Details

Advertising on one show, returned directly: totals, read-type split and top sponsors.

### When to use

Use for who sponsors a show and how heavily it is monetised. For the full per-sponsor list use advertising/show/sponsors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-show" \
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
  "podcast_id": "<podcast_id>",
  "podcast_slug": "<podcast_slug>",
  "total_ads": 0,
  "unique_sponsors": 0,
  "episodes_with_ads": 0,
  "avg_ads_per_episode": 0,
  "read_type_breakdown": {},
  "top_sponsors": []
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-show.json`](../../../catalog/models/particle/advertising-show.json) · Store page: https://www.sandbase.ai/model/particle/advertising-show
