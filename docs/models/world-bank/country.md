# World Bank Country API: pricing, parameters and code examples

`world-bank/country` · data API · World Bank · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Confirm a code and read its region, income level and lending type before querying data.

## Pricing

- **$0.01 per call** (USD)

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

One economy or aggregate by ISO3, ISO2 or aggregate code (BRA, BR, WLD, HIC).

### When to use

Confirm a code and read its region, income level and lending type before querying data.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "country": {
    "admin_region": {
      "id": "LAC",
      "iso2_code": "XJ",
      "name": "Latin America & Caribbean (excluding high income)"
    },
    "capital_city": "Brasilia",
    "country_id": "BRA",
    "income_level": {
      "id": "UMC",
      "iso2_code": "XT",
      "name": "Upper middle income"
    },
    "is_aggregate": false,
    "iso2_code": "BR",
    "latitude": -15.7801,
    "lending_type": {
      "id": "IBD",
      "iso2_code": "XF",
      "name": "IBRD"
    },
    "longitude": -47.9292,
    "name": "Brazil",
    "region": {
      "id": "LCN",
      "iso2_code": "ZJ",
      "name": "Latin America & Caribbean"
    }
  },
  "observed_at_ms": 1789999355384,
  "source_url": "https://api.worldbank.org/v2/country/BRA?format=json"
}
```

### Notes

- Data comes from World Bank and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/world-bank/country.json`](../../../catalog/models/world-bank/country.json) · Store page: https://www.sandbase.ai/model/world-bank/country
