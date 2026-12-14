# World Bank Data API: pricing, parameters and code examples

`world-bank/data` · data API · World Bank · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Fetch the actual numbers once you know the indicator id(s) and country code(s).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "world-bank/data", "indicator_ids": ["NY.GDP.MKTP.CD"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('world-bank/data', {'indicator_ids': ['NY.GDP.MKTP.CD']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("world-bank/data", {
  "indicator_ids": [
    "NY.GDP.MKTP.CD"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "world-bank/data", sandbase.Params{
	"indicator_ids": []any{"NY.GDP.MKTP.CD"},
})
```

Same call via the path form: `POST /v1/api/world-bank/data` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `mrv` | string |  | Most recent N periods with a value per series. Exclusive with `date`. A numeric string is accepted.  |
| `date` | string |  | A period or `start:end` range; both ends in the same frequency. Exclusive with `mrv`. A year number or a two-element list (2015 and 2024) is accepted.  |
| `page` | string |  | 1-based page number; pass `next_page` from the previous output to continue. A numeric string is accepted.  |
| `gapfill` | boolean |  | With `mrv`: carry the latest earlier value into periods with no value.  |
| `footnote` | boolean |  | Ask upstream for per-observation footnotes.  |
| `per_page` | string |  | Rows per page (upstream `per_page`). A numeric string is accepted.  |
| `source_id` | string |  | World Bank database id (2 = World Development Indicators). A number is accepted (2 -> "2").  |
| `country_codes` | array |  | ISO3/ISO2 or aggregate codes, or the single value `all`. A single code or a comma- or semicolon-separated string is accepted.  |
| `indicator_ids` | array | yes | One or more indicator codes from one database. A single code or a comma-separated string is accepted.  |

## Details

Returns historical observation records for specified World Bank indicators and economies. It requires at least one indicator ID and one country code to query standard World Bank databases. You can filter observations across specific date ranges or fetch the most recent values.

### Use cases

- Retrieve historical annual GDP figures for economic comparison across multiple countries.
- Fetch the most recent available observation for specific development metrics using the `mrv` parameter.
- Extract time-series trend lines for environmental and energy indicators over custom date ranges.
- Track demographic indicators like population growth across regional aggregates over multiple decades.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/world-bank/data" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"country_codes": ["US"], "indicator_ids": ["NY.GDP.MKTP.CD"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country_codes` | array<string> | No | ISO3/ISO2 or aggregate codes, or the single value `all`. A single code or a comma- or semicolon-separated string is accepted. |
| `date` | string | No | A period or `start:end` range; both ends in the same frequency. Exclusive with `mrv`. A year number or a two-element list (2015 and 2024) is accepted. |
| `footnote` | boolean | No | Ask upstream for per-observation footnotes. |
| `gapfill` | boolean | No | With `mrv`: carry the latest earlier value into periods with no value. |
| `indicator_ids` | array<string> | Yes | One or more indicator codes from one database. A single code or a comma-separated string is accepted. |
| `mrv` | string | No | Most recent N periods with a value per series. Exclusive with `date`. A numeric string is accepted. |
| `page` | string | No | 1-based page number; pass `next_page` from the previous output to continue. A numeric string is accepted. |
| `per_page` | string | No | Rows per page (upstream `per_page`). A numeric string is accepted. |
| `source_id` | string | No | World Bank database id (2 = World Development Indicators). A number is accepted (2 -> "2"). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "last_updated": "2026-11-11",
  "next_page": 2,
  "observed_at_ms": 1797263085386,
  "page": 1,
  "pages": 2,
  "per_page": 50,
  "records": [
    {
      "country_id": "US",
      "country_iso3": "USA",
      "country_name": "United States",
      "date": "2025",
      "decimal": 0,
      "footnote": null,
      "indicator_id": "NY.GDP.MKTP.CD",
      "indicator_name": "GDP (current US$)",
      "obs_status": null,
      "unit": null,
      "value": 30769700000000
    }
  ],
  "source_id": "2",
  "source_url": "https://api.worldbank.org/v2/country/US/indicator/NY.GDP.MKTP.CD?format=json&per_page=50&page=1",
  "total": 66,
  "warnings": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `page` | The current 1-based page number of the paginated result set. |
| `next_page` | The page number to pass in subsequent requests to retrieve the next set of records, or null if on the final page. |
| `total` | The total count of observation records matching the requested query across all pages. |
| `records[].country_iso3` | The three-letter ISO 3166-1 alpha-3 code representing the country or economy. |
| `records[].indicator_id` | The unique code identifying the specific World Bank statistical indicator. |
| `records[].date` | The time period of the observation, represented as a year (such as '2025'), quarter, or month. |
| `records[].value` | The numerical observation value recorded for the period, or null if the period exists with no recorded value. |
| `records[].decimal` | The number of decimal places specified for the observation value. |
| `source_id` | The identifier of the World Bank source database, where '2' designates the World Development Indicators. |

### Notes

- The `date` and `mrv` parameters are mutually exclusive; `date` accepts single periods or ranges like `2015:2024`, while `mrv` fetches the N most recent periods with values.
- Queries returning no matching rows succeed with an empty `records` array and an informational message in `warnings`.
- To find valid codes before querying observations, search available series using [world-bank/indicators](/apis/world-bank/indicators) and [world-bank/countries](/apis/world-bank/countries).
- International Debt Statistics (source 6) series cannot be queried with this endpoint; use [world-bank/source-data](/apis/world-bank/source-data) instead.
- Data comes from World Bank and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/world-bank/data.json`](../../../catalog/models/world-bank/data.json) · Store page: https://www.sandbase.ai/model/world-bank/data
