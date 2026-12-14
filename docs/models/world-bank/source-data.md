# World Bank Source Data API: pricing, parameters and code examples

`world-bank/source-data` · data API · World Bank · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use for IDS (source 6) series, or when you want the dimension-keyed form of a series from any source.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "world-bank/source-data", "series_ids": ["[]"], "source_id": "6"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('world-bank/source-data', {'series_ids': ['[]'], 'source_id': '6'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("world-bank/source-data", {
  "series_ids": [
    "[]"
  ],
  "source_id": "6"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "world-bank/source-data", sandbase.Params{
	"series_ids": []any{"[]"},
	"source_id": "6",
})
```

Same call via the path form: `POST /v1/api/world-bank/source-data` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page number; pass `next_page` from the previous output to continue.  |
| `per_page` | number |  | Rows per page (upstream `per_page`).  |
| `time_ids` | array |  | Time dimension ids (YR2022) or `all`.  |
| `source_id` | string | yes | World Bank database (source) id as a string, exactly as the API returns it: 2 = World Development Indicators, 6 = International Debt Statistics, 15 = Global Economic Monitor, 40 = Population estimates and projections.…  |
| `series_ids` | array | yes | Series (indicator) codes within the source.  |
| `country_codes` | array |  | ISO3 or aggregate codes, or `all`.  |
| `counterpart_area` | string |  | Counterpart-Area dimension value for IDS (source 6): WLD for all creditors, or a creditor code from `concept_values` (concept counterpart-area). Pattern: ^[A-Za-z0-9]{2,3}$.  |

## Details

Observations through the dimension path `sources/{source_id}/country/{c}/series/{s}[/counterpart-area/{x}]/time/{t}/data`, which serves every database including International Debt Statistics (source 6, which needs `counterpart_area`, e.g. WLD for all creditors). Time ids use upstream's dimension form (YR2022) or `all`. Each row carries every dimension value upstream lists plus the numeric value.

### When to use

Use for IDS (source 6) series, or when you want the dimension-keyed form of a series from any source.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/world-bank/source-data" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"series_ids": ["[]"], "source_id": "6"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `counterpart_area` | string | No | Counterpart-Area dimension value for IDS (source 6): WLD for all creditors, or a creditor code from `concept_values` (concept counterpart-area). Pattern: ^[A-Za-z0-9]{2,3}$. |
| `country_codes` | array<string> | No | ISO3 or aggregate codes, or `all`. |
| `page` | number | No | 1-based page number; pass `next_page` from the previous output to continue. |
| `per_page` | number | No | Rows per page (upstream `per_page`). |
| `series_ids` | array<string> | Yes | Series (indicator) codes within the source. |
| `source_id` | string | Yes | World Bank database (source) id as a string, exactly as the API returns it: 2 = World Development Indicators, 6 = International Debt Statistics, 15 = Global Economic Monitor, 40 = Population estimates and projections. Pattern: ^[0-9]{1,5}$. |
| `time_ids` | array<string> | No | Time dimension ids (YR2022) or `all`. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "last_updated": "2025-12-03",
  "next_page": null,
  "observed_at_ms": 1789999368521,
  "page": 1,
  "pages": 1,
  "per_page": 50,
  "records": [
    {
      "counterpart_area_id": "WLD",
      "country_id": "BRA",
      "dimensions": [
        {
          "concept": "Country",
          "id": "BRA",
          "name": "Brazil"
        }
      ],
      "series_id": "DT.DOD.DECT.CD",
      "time_id": "YR2022",
      "value": 579257850288.2
    }
  ],
  "source_id": "6",
  "source_name": "International Debt Statistics",
  "source_url": "https://api.worldbank.org/v2/sources/6/country/BRA/series/DT.DOD.DECT.CD/counterpart-area/WLD/time/YR2022;YR2023/data?format=json&per_page=50&page=1",
  "total": 2,
  "warnings": []
}
```

### Notes

- Data comes from World Bank and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/world-bank/source-data.json`](../../../catalog/models/world-bank/source-data.json) · Store page: https://www.sandbase.ai/model/world-bank/source-data
