# World Bank Concept Values API: pricing, parameters and code examples

`world-bank/concept-values` · data API · World Bank · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Enumerate what a source can be queried by, e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "world-bank/concept-values", "concept": "source_concepts", "source_id": "6"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('world-bank/concept-values', {'concept': 'source_concepts', 'source_id': '6'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("world-bank/concept-values", {
  "concept": "source_concepts",
  "source_id": "6"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "world-bank/concept-values", sandbase.Params{
	"concept": "source_concepts",
	"source_id": "6",
})
```

Same call via the path form: `POST /v1/api/world-bank/concept-values` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page number; pass `next_page` from the previous output to continue.  |
| `concept` | string | yes | Concept id from `source_concepts`, case-insensitive: country, series, time, counterpart-area. Pattern: ^[A-Za-z-]{2,32}$.  |
| `per_page` | number |  | Rows per page (upstream `per_page`).  |
| `source_id` | string | yes | World Bank database (source) id as a string, exactly as the API returns it: 2 = World Development Indicators, 6 = International Debt Statistics, 15 = Global Economic Monitor, 40 = Population estimates and projections.…  |

## Details

The values of one dimension of a database, paged: the series of IDS (source 6), the counterpart areas (creditors) of IDS, the countries of a source, or its time periods.

### When to use

Enumerate what a source can be queried by, e.g. IDS creditor codes for `source_data`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/world-bank/concept-values" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"concept": "source_concepts", "source_id": "6"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `concept` | string | Yes | Concept id from `source_concepts`, case-insensitive: country, series, time, counterpart-area. Pattern: ^[A-Za-z-]{2,32}$. |
| `page` | number | No | 1-based page number; pass `next_page` from the previous output to continue. |
| `per_page` | number | No | Rows per page (upstream `per_page`). |
| `source_id` | string | Yes | World Bank database (source) id as a string, exactly as the API returns it: 2 = World Development Indicators, 6 = International Debt Statistics, 15 = Global Economic Monitor, 40 = Population estimates and projections. Pattern: ^[0-9]{1,5}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "concept": "series",
  "next_page": 2,
  "observed_at_ms": 1789999459549,
  "page": 1,
  "pages": 29,
  "per_page": 20,
  "records": [
    {
      "id": "BM.GSR.TOTL.CD",
      "name": "Imports of goods, services and primary income (current US$)"
    }
  ],
  "source_id": "6",
  "source_name": "International Debt Statistics",
  "source_url": "https://api.worldbank.org/v2/sources/6/series?format=json&per_page=20&page=1",
  "total": 577,
  "warnings": []
}
```

### Notes

- Data comes from World Bank and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/world-bank/concept-values.json`](../../../catalog/models/world-bank/concept-values.json) · Store page: https://www.sandbase.ai/model/world-bank/concept-values
