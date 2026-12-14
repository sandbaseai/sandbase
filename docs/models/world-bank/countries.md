# World Bank Countries API: pricing, parameters and code examples

`world-bank/countries` · data API · World Bank · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Resolve country codes for `data`, or enumerate the members of a region or income group.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "world-bank/countries"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('world-bank/countries', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("world-bank/countries", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "world-bank/countries", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/world-bank/countries` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page number; pass `next_page` from the previous output to continue.  |
| `region` | string |  | Region code, e.g. SSF, LCN, EAS. Pattern: ^[A-Za-z0-9]{2,3}$.  |
| `per_page` | number |  | Rows per page (upstream `per_page`).  |
| `income_level` | string |  | Income level id: LIC, LMC, UMC, HIC, ... Pattern: ^[A-Za-z]{2,3}$.  |
| `lending_type` | string |  | Lending type id: IBD, IDB, IDX, LNX. Pattern: ^[A-Za-z]{2,3}$.  |
| `include_aggregates` | boolean |  | Include aggregates.  |

## Details

List economies and aggregates with ISO codes, region, admin region, income level, lending type, capital and coordinates. Filters `region`, `income_level` and `lending_type` (codes from `reference`) combine. `include_aggregates: false` drops regional and income groupings (region NA) from the page after fetching it.

### When to use

Resolve country codes for `data`, or enumerate the members of a region or income group.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/world-bank/countries" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `include_aggregates` | boolean | No | Include aggregates. |
| `income_level` | string | No | Income level id: LIC, LMC, UMC, HIC, ... Pattern: ^[A-Za-z]{2,3}$. |
| `lending_type` | string | No | Lending type id: IBD, IDB, IDX, LNX. Pattern: ^[A-Za-z]{2,3}$. |
| `page` | number | No | 1-based page number; pass `next_page` from the previous output to continue. |
| `per_page` | number | No | Rows per page (upstream `per_page`). |
| `region` | string | No | Region code, e.g. SSF, LCN, EAS. Pattern: ^[A-Za-z0-9]{2,3}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "aggregates_excluded": 0,
  "next_page": null,
  "observed_at_ms": 1797196887564,
  "page": 1,
  "pages": 1,
  "per_page": 300,
  "records": [
    {
      "admin_region": null,
      "capital_city": "Oranjestad",
      "country_id": "ABW",
      "income_level": {
        "id": "HIC",
        "iso2_code": "XD",
        "name": "High income"
      },
      "is_aggregate": false,
      "iso2_code": "AW",
      "latitude": 12.5167,
      "lending_type": {
        "id": "LNX",
        "iso2_code": "XX",
        "name": "Not classified"
      },
      "longitude": -70.0167,
      "name": "Aruba",
      "region": {
        "id": "LCN",
        "iso2_code": "ZJ",
        "name": "Latin America & Caribbean"
      }
    }
  ],
  "source_url": "https://api.worldbank.org/v2/country?format=json&per_page=300&page=1",
  "total": 296,
  "warnings": []
}
```

### Notes

- Data comes from World Bank and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/world-bank/countries.json`](../../../catalog/models/world-bank/countries.json) · Store page: https://www.sandbase.ai/model/world-bank/countries
