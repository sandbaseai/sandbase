# World Bank Country API: pricing, parameters and code examples

`world-bank/country` · data API · World Bank · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Confirm a code and read its region, income level and lending type before querying data.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "world-bank/country", "country_code": "US"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('world-bank/country', {'country_code': 'US'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("world-bank/country", {
  "country_code": "US"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "world-bank/country", sandbase.Params{
	"country_code": "US",
})
```

Same call via the path form: `POST /v1/api/world-bank/country` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country_code` | string | yes | ISO3 (BRA), ISO2 (BR) or aggregate code (WLD). Pattern: ^[A-Za-z0-9]{2,3}$.  |

## Details

This API returns geographic and classification metadata for a single economy or aggregate region. It requires a `country_code` parameter containing a 2-character ISO code, 3-character ISO code, or World Bank aggregate code.

### Use cases

- Resolving a 2-letter ISO country code to its 3-letter equivalent and official name.
- Checking whether a specific entity identifier represents an individual economy or a multi-country aggregate.
- Looking up the World Bank income level and lending classification for an economy before querying indicators.
- Retrieving the capital city name and geographic coordinates for country-level mapping.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/world-bank/country" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"country_code": "US"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country_code` | string | Yes | ISO3 (BRA), ISO2 (BR) or aggregate code (WLD). Pattern: ^[A-Za-z0-9]{2,3}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "country": {
    "admin_region": null,
    "capital_city": "Washington D.C.",
    "country_id": "USA",
    "income_level": {
      "id": "HIC",
      "iso2_code": "XD",
      "name": "High income"
    },
    "is_aggregate": false,
    "iso2_code": "US",
    "latitude": 38.8895,
    "lending_type": {
      "id": "LNX",
      "iso2_code": "XX",
      "name": "Not classified"
    },
    "longitude": -77.032,
    "name": "United States",
    "region": {
      "id": "NAC",
      "iso2_code": "XU",
      "name": "North America"
    }
  },
  "observed_at_ms": 1797196887718,
  "source_url": "https://api.worldbank.org/v2/country/US?format=json"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `country.country_id` | The 3-letter ISO code or World Bank identifier for the economy (for example, USA). |
| `country.iso2_code` | The 2-letter ISO country code. |
| `country.name` | The full display name of the economy or aggregate region. |
| `country.is_aggregate` | Boolean flag indicating whether the entry represents an aggregate group (true) or an individual economy (false). |
| `country.capital_city` | The name of the country's capital city, or null if the entity is an aggregate. |
| `country.region.name` | The name of the geographical region to which the economy belongs. |
| `country.income_level.name` | The World Bank income category classification (for example, 'High income'). |
| `country.lending_type.name` | The lending classification assigned by the World Bank (for example, 'Not classified'). |
| `country.latitude` | The geographic latitude in decimal degrees. |
| `country.longitude` | The geographic longitude in decimal degrees. |

### Notes

- The `country_code` parameter accepts 2-character ISO codes (such as `BR`), 3-character ISO codes (such as `BRA`), or aggregate codes (such as `WLD`).
- Regional aggregate entities return `null` for fields specific to individual economies, such as `capital_city` and `admin_region`.
- To browse and search the full list of economies instead of requesting a single entry, use [world-bank/countries](/apis/world-bank/countries).
- Data comes from World Bank and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/world-bank/country.json`](../../../catalog/models/world-bank/country.json) · Store page: https://www.sandbase.ai/model/world-bank/country
