# Statistics Canada Vector Data API: pricing, parameters and code examples

`statcan/vector-data` · data API · Statistics Canada · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

When a vector id is already known (from table_data, a StatCan page or a citation), e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "statcan/vector-data", "vectors": ["[]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('statcan/vector-data', {'vectors': ['[]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("statcan/vector-data", {
  "vectors": [
    "[]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "statcan/vector-data", sandbase.Params{
	"vectors": []any{"[]"},
})
```

Same call via the path form: `POST /v1/api/statcan/vector-data` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `vectors` | array | yes | Vector ids, e.g. v41690973.  |
| `latest_n` | number |  | The latest N reference periods of each series (default 12 when no range is given).  |
| `end_period` | string |  | Range end, YYYY, YYYY-MM or YYYY-MM-DD; defaults to the latest period.  |
| `start_period` | string |  | Range start, YYYY, YYYY-MM or YYYY-MM-DD (reference period). Use instead of latest_n.  |

## Details

Values of Statistics Canada series by vector id (v41690973 or 41690973; up to 50 per call): each series' table, coordinate, title, unit, scale and decimals with its latest_n periods (default 12) or a start_period/end_period range of data points. Unknown vectors are listed in missing; when none exist the call is not_found. WDS getSeriesInfoFromVector and getDataFromVectorsAndLatestNPeriods / getDataFromVectorByReferencePeriodRange.

### When to use

When a vector id is already known (from table_data, a StatCan page or a citation), e.g. v41690973 for the all-items CPI in Canada.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/statcan/vector-data" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"vectors": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `end_period` | string | No | Range end, YYYY, YYYY-MM or YYYY-MM-DD; defaults to the latest period. |
| `latest_n` | number | No | The latest N reference periods of each series (default 12 when no range is given). |
| `start_period` | string | No | Range start, YYYY, YYYY-MM or YYYY-MM-DD (reference period). Use instead of latest_n. |
| `vectors` | array<string> | Yes | Vector ids, e.g. v41690973. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "Source: Statistics Canada. Reproduced and distributed on an \"as is\" basis under the Statistics Canada Open Licence.",
  "end_period": null,
  "latest_n": 3,
  "legend": {
    "confidential": "suppressed to meet the confidentiality requirements of the Statistics Act (x)",
    "status": {
      "..": "not available for a specific reference period",
      "...": "not applicable",
      "0s": "value rounded to 0 where there is a meaningful distinction between true zero and the rounded value",
      "<LOD": "less than the limit of detection",
      "A": "data quality: excellent",
      "B": "data quality: very good",
      "C": "data quality: good",
      "D": "data quality: acceptable",
      "E": "use with caution",
      "F": "too unreliable to be published"
    },
    "symbol": {
      "p": "preliminary",
      "r": "revised"
    }
  },
  "missing": [],
  "observed_at_ms": 1792968968432,
  "series": [
    {
      "coordinate": "2.2.0.0.0.0.0.0.0.0",
      "decimals": 1,
      "frequency": "Monthly",
      "point_count": 3,
      "points": [
        {
          "confidential": false,
          "ref_period": "2026-07-01",
          "ref_period_end": null,
          "release_time": "2026-08-17T08:30",
          "status": null,
          "symbol": null,
          "value": 169.9
        }
      ],
      "product_id": 18100004,
      "scalar_factor": "units",
      "table_id": "18-10-0004-01",
      "terminated": false,
      "title_en": "Canada;All-items",
      "title_fr": "Canada;Ensemble",
      "unit": "2002=100",
      "vector": "v41690973",
      "vector_id": 41690973
    }
  ],
  "series_count": 1,
  "source_url": "https://www150.statcan.gc.ca/t1/wds/rest/getDataFromVectorsAndLatestNPeriods",
  "start_period": null
}
```

### Notes

- Data comes from Statistics Canada and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/statcan/vector-data.json`](../../../catalog/models/statcan/vector-data.json) · Store page: https://www.sandbase.ai/model/statcan/vector-data
