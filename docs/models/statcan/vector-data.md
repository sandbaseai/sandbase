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
  -d '{"model": "statcan/vector-data", "vectors": ["v41690973"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('statcan/vector-data', {'vectors': ['v41690973']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("statcan/vector-data", {
  "vectors": [
    "v41690973"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "statcan/vector-data", sandbase.Params{
	"vectors": []any{"v41690973"},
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

This API retrieves time series observations and metadata from Statistics Canada using specific vector identifiers. It accepts up to 50 vector IDs per request and returns metadata such as series titles, units, and frequencies alongside a specified number of recent periods or a custom date range.

### Use cases

- Retrieve the latest monthly Consumer Price Index (CPI) figures using known vector v41690973.
- Track historical values for a set of known economic indicators across a specific date range.
- Monitor revisions and preliminary flags for specific macroeconomic series as updates are released.
- Extract structured time series points for charting components when vector IDs are already known.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/statcan/vector-data" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"latest_n": 3, "vectors": ["v41690973"]}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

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
  "observed_at_ms": 1797263103107,
  "series": [
    {
      "coordinate": "2.2.0.0.0.0.0.0.0.0",
      "decimals": 1,
      "frequency": "Monthly",
      "point_count": 3,
      "points": [
        {
          "confidential": false,
          "ref_period": "2026-09-01",
          "ref_period_end": null,
          "release_time": "2026-10-19T08:30",
          "status": null,
          "symbol": null,
          "value": 170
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

### Response fields

| Field | Meaning |
|---|---|
| `missing` | List of vector identifiers requested in the call that could not be found. |
| `series[].table_id` | Identifier of the parent Statistics Canada data table formatted as digits separated by hyphens (e.g., '18-10-0004-01'). |
| `series[].title_en` | Descriptive title of the time series in English. |
| `series[].unit` | Measurement unit or base reference period for the series values (e.g., '2002=100'). |
| `series[].frequency` | Reporting cadence for the series observations, such as 'Monthly'. |
| `series[].points[].ref_period` | Observation date for the specific data point formatted as YYYY-MM-DD. |
| `series[].points[].value` | Numeric measurement for the observation period. |
| `series[].points[].release_time` | ISO 8601 timestamp indicating when Statistics Canada published this specific observation. |
| `series[].points[].symbol` | Revision or preliminary indicator flag, such as 'p' for preliminary or 'r' for revised. |

### Notes

- Accepts up to 50 vector IDs per call, provided as strings either with or without the leading 'v' prefix.
- Specify either 'latest_n' (defaults to 12) to get recent points, or provide 'start_period' and optional 'end_period' using YYYY, YYYY-MM, or YYYY-MM-DD strings.
- If you need to discover vector IDs associated with a specific data set first, query [statcan/table-data](/apis/statcan/table-data) or [statcan/table-metadata](/apis/statcan/table-metadata).
- Data comes from Statistics Canada and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/statcan/vector-data.json`](../../../catalog/models/statcan/vector-data.json) · Store page: https://www.sandbase.ai/model/statcan/vector-data
