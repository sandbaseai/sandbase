# Best Buy Stores API: pricing, parameters and code examples

`bestbuy/stores` · data API · Best Buy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find nearby open Best Buy stores by US ZIP code with names, street addresses, dated sales hours and distances in miles; use store_id for availability.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bestbuy/stores", "zip_code": "55423"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bestbuy/stores', {'zip_code': '55423'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bestbuy/stores", {
  "zip_code": "55423"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bestbuy/stores", sandbase.Params{
	"zip_code": "55423",
})
```

Same call via the path form: `POST /v1/api/bestbuy/stores` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `zip_code` | string | yes | Pattern: ^[0-9]{5}$.  |

## Details

Find nearby open Best Buy stores by US ZIP code with names, street addresses, dated sales hours and distances in miles; use store_id for availability.

### When to use

Find nearby open Best Buy stores by US ZIP code with names, street addresses, dated sales hours and distances in miles; use store_id for availability.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bestbuy/stores" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"zip_code": "55423"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `zip_code` | string | Yes | Pattern: ^[0-9]{5}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 10,
  "country": "US",
  "distance_unit": "miles",
  "observed_at_ms": 1790183070195,
  "stores": [
    {
      "address": {
        "city": "Minneapolis",
        "state": "MN",
        "street": "1000 West 78th St",
        "street2": null,
        "zip_code": "55423"
      },
      "distance": 0.971072,
      "has_pickup": true,
      "hours": [
        {
          "close": "20:00",
          "date": "2026-09-20",
          "open": "10:00"
        }
      ],
      "latitude": 44.86321,
      "longitude": -93.29274,
      "name": "Richfield",
      "state": "MN",
      "store_id": "281",
      "store_type": "Big Box",
      "time_zone": "America/Chicago"
    }
  ],
  "zip_code": "55423"
}
```

### Notes

- Data comes from Best Buy through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bestbuy/stores.json`](../../../catalog/models/bestbuy/stores.json) · Store page: https://www.sandbase.ai/model/bestbuy/stores
