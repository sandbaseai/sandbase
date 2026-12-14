# Best Buy Stores API: pricing, parameters and code examples

`bestbuy/stores` · data API · Best Buy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find nearby open Best Buy stores by US ZIP code with names, street addresses, dated sales hours and distances in miles; use store_id for availability.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

The Best Buy Stores API retrieves nearby open Best Buy store locations based on a provided US postal code. It returns store names, street addresses, geographic coordinates, distances, and date-specific operating hours. The endpoint requires a single five-digit US ZIP code as input.

### Use cases

- Locate the nearest Best Buy stores within driving distance of a customer's ZIP code.
- Display current and upcoming daily opening and closing hours for specific store locations.
- Verify whether a nearby store supports order pickup services.
- Retrieve store identifiers to check local product stock using the availability endpoint.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 10,
  "country": "US",
  "distance_unit": "miles",
  "observed_at_ms": 1797150528242,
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
          "close": "21:00",
          "date": "2026-12-13",
          "open": "09:00"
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

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of store records returned in the response. |
| `distance_unit` | The unit of measurement used for the distance values, typically miles. |
| `stores[].store_id` | Unique string identifier for the store location. |
| `stores[].name` | The common display name of the store location. |
| `stores[].distance` | The distance from the queried ZIP code to the store in the specified distance unit. |
| `stores[].has_pickup` | Indicates whether the store supports customer pickup services. |
| `stores[].address.street` | The primary street address line of the store. |
| `stores[].latitude` | Geographic latitude of the store in decimal degrees. |
| `stores[].hours[].date` | The calendar date for the listed operating hours in YYYY-MM-DD format. |
| `stores[].hours[].open` | The opening time of the store in local 24-hour HH:MM format. |

### Notes

- The zip_code parameter requires a string matching the 5-digit regex pattern ^[0-9]{5}$.
- Operating hours are returned as an array of date-specific entries with opening and closing times in local 24-hour format.
- Use the returned store_id values to query product inventory using [bestbuy/availability](/apis/bestbuy/availability).
- Data comes from Best Buy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bestbuy/stores.json`](../../../catalog/models/bestbuy/stores.json) · Store page: https://www.sandbase.ai/model/bestbuy/stores
