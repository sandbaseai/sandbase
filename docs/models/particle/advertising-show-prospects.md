# Particle Advertising Show Prospects API: pricing, parameters and code examples

`particle/advertising-show-prospects` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use as a prospecting list for a show selling its own inventory: who buys shows like mine and has not bought me.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-show-prospects", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-show-prospects', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-show-prospects", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-show-prospects", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-show-prospects` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `include` | string |  | Optional sections, comma-separated: via for the related shows that run each sponsor; contacts for up to three people at the sponsor's company likely to own the decision.  |
| `min_score` | number |  | Only recommendations at or above this score; band is the recommended filter.  |
| `active_since` | string |  | Only sponsors whose most recent ad across the related shows is on or after this date.  |
| `exclude_top_advertisers` | number |  | Drop the N most active advertisers corpus-wide, which every list already names.  |

## Details

Advertisers that run on the show's related shows but not on it, ranked by venue relatedness, spend there and recency. Empty when the show's related set is not computed yet.

### When to use

Use as a prospecting list for a show selling its own inventory: who buys shows like mine and has not bought me.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-show-prospects" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `include` | string | No | Optional sections, comma-separated: via for the related shows that run each sponsor; contacts for up to three people at the sponsor's company likely to own the decision. |
| `min_score` | number | No | Only recommendations at or above this score; band is the recommended filter. |
| `active_since` | string | No | Only sponsors whose most recent ad across the related shows is on or after this date. |
| `exclude_top_advertisers` | number | No | Drop the N most active advertisers corpus-wide, which every list already names. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "sponsor": {},
      "score": 0,
      "band": "<band>",
      "shared_show_count": 0,
      "total_ads": 0,
      "last_ad_at": "<last_ad_at>",
      "company_contested": false,
      "via": [],
      "contacts": []
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-show-prospects.json`](../../../catalog/models/particle/advertising-show-prospects.json) · Store page: https://www.sandbase.ai/model/particle/advertising-show-prospects
