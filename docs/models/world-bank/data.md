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
  -d '{"model": "world-bank/data", "indicator_ids": ["[]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('world-bank/data', {'indicator_ids': ['[]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("world-bank/data", {
  "indicator_ids": [
    "[]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "world-bank/data", sandbase.Params{
	"indicator_ids": []any{"[]"},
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

Observations for one or more indicators and economies through the classic `country/{codes}/indicator/{ids}` path. `date` is a period or range in upstream syntax (2015:2024, 2023, 2023Q1:2024Q4, 2024M01:2024M06; quarterly and monthly periods exist only on sources such as 15 GEM). `mrv` returns the N most recent periods with a value instead (optional `gapfill`). Several indicators need `source_id`. Numbers are upstream's; `value` null means the period is listed without a value. A selection with no rows at all is a successful empty page with a warning. International Debt Statistics (source 6) series need `source_data`; upstream refuses them here. `indicator_ids` and `country_codes` may be one code or a comma-separated string; `date` and `source_id` may be numbers (a two-year list becomes 2015:2024). Unknown options are rejected by name.

### When to use

Fetch the actual numbers once you know the indicator id(s) and country code(s).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/world-bank/data" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"indicator_ids": ["[]"]}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "last_updated": "2026-07-13",
  "next_page": null,
  "observed_at_ms": 1789999364434,
  "page": 1,
  "pages": 1,
  "per_page": 50,
  "records": [
    {
      "country_id": "BR",
      "country_iso3": "BRA",
      "country_name": "Brazil",
      "date": "2024",
      "decimal": 0,
      "footnote": null,
      "indicator_id": "NY.GDP.MKTP.CD",
      "indicator_name": "GDP (current US$)",
      "obs_status": null,
      "unit": null,
      "value": 2185821610689.31
    }
  ],
  "source_id": "2",
  "source_url": "https://api.worldbank.org/v2/country/BRA/indicator/NY.GDP.MKTP.CD?format=json&per_page=50&page=1&date=2015:2024",
  "total": 10,
  "warnings": []
}
```

### Notes

- Data comes from World Bank and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/world-bank/data.json`](../../../catalog/models/world-bank/data.json) · Store page: https://www.sandbase.ai/model/world-bank/data
