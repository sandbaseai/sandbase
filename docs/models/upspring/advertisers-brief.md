# Upspring Advertisers Brief API: pricing, parameters and code examples

`upspring/advertisers-brief` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.1 per call · **Modes:** sync

Use for a brand's ad strategy at a glance: size grades, Facebook and Instagram followers, Reddit sentiment, its creative fingerprint (personas, mechanisms, hooks, media mix, funnel), hook themes and its top ads.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.1)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/advertisers-brief", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/advertisers-brief', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/advertisers-brief", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/advertisers-brief", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/upspring/advertisers-brief` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Advertiser id from advertisers/search, advertisers/by-domain or an ad's advertiser.id. It is the brand's Facebook page id.  |

## Details

{data: brief}. status is ready, pending (partial: poll again after refetch_after seconds) or unavailable (minimal {domain, status}, not charged). Fields of a ready brief can still fill in over time.

### When to use

Use for a brand's ad strategy at a glance: size grades, Facebook and Instagram followers, Reddit sentiment, its creative fingerprint (personas, mechanisms, hooks, media mix, funnel), hook themes and its top ads.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/advertisers-brief" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Advertiser id from advertisers/search, advertisers/by-domain or an ad's advertiser.id. It is the brand's Facebook page id. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "id": "<id>",
    "name": "<name>",
    "status": "<status>",
    "refetch_after": 0,
    "domain": "<domain>",
    "vertical": {},
    "category": {},
    "summary": {},
    "enrichment": {},
    "grades_by_country": {},
    "countries": [],
    "active_ads_by_country": {},
    "business_profile": {},
    "keywords": {},
    "landing_page_types": [],
    "marketing_stack": {},
    "social": {},
    "reddit": {},
    "signals": {},
    "hook_themes": [],
    "top_ads": []
  }
}
```

### Notes

- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/advertisers-brief.json`](../../../catalog/models/upspring/advertisers-brief.json) · Store page: https://www.sandbase.ai/model/upspring/advertisers-brief
