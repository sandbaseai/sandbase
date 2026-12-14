# Particle Podcasts Show Ratings Summary API: pricing, parameters and code examples

`particle/podcasts-show-ratings-summary` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use for a show's average rating and count per storefront, plus the combined figure and what recent reviews say in aggregate.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-show-ratings-summary", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show-ratings-summary', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show-ratings-summary", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show-ratings-summary", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-show-ratings-summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |

## Details

One aggregate per platform and locale under entries, with a combined roll-up and, when generated, a narrative sentiment summary of recent reviews beside them.

### When to use

Use for a show's average rating and count per storefront, plus the combined figure and what recent reviews say in aggregate.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show-ratings-summary" \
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
  "entries": [
    {
      "platform_slug": "<platform_slug>",
      "locale": "<locale>",
      "rating_average": 0,
      "rating_count": 0,
      "histogram": {},
      "computed_at": "<computed_at>"
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show-ratings-summary.json`](../../../catalog/models/particle/podcasts-show-ratings-summary.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show-ratings-summary
