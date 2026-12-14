# Statistics Canada Table Data API: pricing, parameters and code examples

`statcan/table-data` · data API · Statistics Canada · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To get numbers from a table: CPI for Edmonton, Alberta population, labour force by province, farm cash receipts.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "statcan/table-data"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('statcan/table-data', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("statcan/table-data", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "statcan/table-data", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/statcan/table-data` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A StatCan table-viewer URL (https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000401), instead of table.  |
| `table` | string |  | Table id in any StatCan spelling: 18100004, 1810000401, 18-10-0004-01 or 18-10-0004.  |
| `member` | object |  | Alias of members.  |
| `members` | object |  | Dimension name or position mapped to a member, a list of member names or ids, or a string (`Canada`, `Geography=Canada`, or JSON). `member` is an alias. An unknown option is rejected by name.  |
| `latest_n` | number |  | The latest N reference periods of each series (default 12 when no range is given).  |
| `end_period` | string |  | Range end, YYYY, YYYY-MM or YYYY-MM-DD; defaults to the latest period.  |
| `coordinates` | array |  | Raw WDS coordinates instead of members.  |
| `start_period` | string |  | Range start, YYYY, YYYY-MM or YYYY-MM-DD (reference period). Use instead of latest_n.  |

## Details

Values of one or more series of a Statistics Canada table, chosen by member names instead of raw coordinates. members is an object mapping a dimension (its English or French name, or its position) to one member or a list of members, or an array or string of member names (`Canada`, `Geography=Edmonton, Alberta`); `member` is an alias. Unknown options are rejected by name. Every combination is fetched, up to 50 series. Dimensions left out use their first member (usually Canada or the total). A table-viewer URL's pickMembers selection is honoured when members is omitted; coordinates (e.g. 2.2.0.0.0.0.0.0.0.0) are accepted instead. Returns the latest_n periods (default 12) or a start_period/end_period range per series, each with its vector id, title, unit, scale, decimals, member names and data points (reference period, value, preliminary/revised symbol, status and confidentiality flags, release time). Series the table does not hold are listed in missing; when none exist the call is not_found. Requests over 20,000 data points are refused; narrow the range. WDS getCubeMetadata, getSeriesInfoFromCubePidCoord and getDataFromVectorsAndLatestNPeriods / getDataFromVectorByReferencePeriodRange; full-table CSV downloads are never fetched.

### When to use

To get numbers from a table: CPI for Edmonton, Alberta population, labour force by province, farm cash receipts. Use table_metadata first when member names are unknown.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/statcan/table-data" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `coordinates` | array<string> | No | Raw WDS coordinates instead of members. |
| `end_period` | string | No | Range end, YYYY, YYYY-MM or YYYY-MM-DD; defaults to the latest period. |
| `latest_n` | number | No | The latest N reference periods of each series (default 12 when no range is given). |
| `member` | object | No | Alias of members. |
| `members` | object | No | Dimension name or position mapped to a member, a list of member names or ids, or a string (`Canada`, `Geography=Canada`, or JSON). `member` is an alias. An unknown option is rejected by name. |
| `start_period` | string | No | Range start, YYYY, YYYY-MM or YYYY-MM-DD (reference period). Use instead of latest_n. |
| `table` | string | No | Table id in any StatCan spelling: 18100004, 1810000401, 18-10-0004-01 or 18-10-0004. |
| `url` | string | No | A StatCan table-viewer URL (https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000401), instead of table. |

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
  "observed_at_ms": 1792968985914,
  "selection": [
    {
      "defaulted": false,
      "dimension": "Geography",
      "members": [
        {
          "member_id": 2,
          "name_en": "Canada"
        }
      ],
      "position": 1
    }
  ],
  "series": [
    {
      "coordinate": "2.2.0.0.0.0.0.0.0.0",
      "decimals": 1,
      "frequency": "Monthly",
      "members": [
        {
          "dimension": "Geography",
          "member_id": 2,
          "name_en": "Canada",
          "name_fr": "Canada",
          "position": 1
        }
      ],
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
  "series_count": 2,
  "source_url": "https://www150.statcan.gc.ca/t1/wds/rest/getDataFromVectorsAndLatestNPeriods",
  "start_period": null,
  "table": {
    "archived": false,
    "frequency": "Monthly",
    "product_id": 18100004,
    "release_time": "2026-10-19T08:30",
    "table_id": "18-10-0004-01",
    "title_en": "Consumer Price Index, monthly, not seasonally adjusted",
    "title_fr": "Indice des prix à la consommation mensuel, non désaisonnalisé",
    "url": "https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000401"
  }
}
```

### Notes

- Data comes from Statistics Canada and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/statcan/table-data.json`](../../../catalog/models/statcan/table-data.json) · Store page: https://www.sandbase.ai/model/statcan/table-data
