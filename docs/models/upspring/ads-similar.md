# Upspring Ads Similar API: pricing, parameters and code examples

`upspring/ads-similar` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to find ads creatively like one ad, from the same brand and from its competitors.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/ads-similar", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/ads-similar', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/ads-similar", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/ads-similar", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/upspring/ads-similar` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Ad id from an ads/search, ads/browse or ads/similar row.  |
| `include` | string |  | Deprecated: descriptors is accepted but returns nothing extra.  |

## Details

{data: {same_brand, same_vertical}}: the advertiser's closest other ads, and the closest ads from other brands in the vertical.

### When to use

Use to find ads creatively like one ad, from the same brand and from its competitors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/ads-similar" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Ad id from an ads/search, ads/browse or ads/similar row. |
| `include` | string | No | Deprecated: descriptors is accepted but returns nothing extra. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "same_brand": [],
    "same_vertical": []
  }
}
```

### Notes

- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/ads-similar.json`](../../../catalog/models/upspring/ads-similar.json) · Store page: https://www.sandbase.ai/model/upspring/ads-similar
