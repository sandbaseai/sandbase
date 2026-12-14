# Statistics Canada Changed Tables API: pricing, parameters and code examples

`statcan/changed-tables` · data API · Statistics Canada · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To see what was published on a given day, or to check whether a table was refreshed before re-reading it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "statcan/changed-tables", "date": "2026-10-23"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('statcan/changed-tables', {'date': '2026-10-23'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("statcan/changed-tables", {
  "date": "2026-10-23"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "statcan/changed-tables", sandbase.Params{
	"date": "2026-10-23",
})
```

Same call via the path form: `POST /v1/api/statcan/changed-tables` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string | yes | Release day, YYYY-MM-DD (Eastern time). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

This API returns the list of Statistics Canada tables released or updated on a specified calendar day. It requires a single date parameter formatted as YYYY-MM-DD in Eastern time. Each record includes product identifiers, English and French titles, reporting frequency, release time, and viewer URLs.

### Use cases

- Check whether target tables were updated on a given date before triggering data ingestion pipelines.
- Monitor daily releases of economic and demographic tables across Statistics Canada.
- Map internal dataset inventories to official table identifiers and frequencies.
- Provide direct links to official Statistics Canada web viewers for recently updated indicators.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/statcan/changed-tables" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"date": "2026-10-23"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `date` | string | Yes | Release day, YYYY-MM-DD (Eastern time). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "Source: Statistics Canada. Reproduced and distributed on an \"as is\" basis under the Statistics Canada Open Licence.",
  "count": 10,
  "date": "2026-10-23",
  "note": null,
  "observed_at_ms": 1797197044914,
  "source_url": "https://www150.statcan.gc.ca/t1/wds/rest/getChangedCubeList/2026-10-23",
  "tables": [
    {
      "frequency": "Monthly",
      "product_id": 10100132,
      "release_time": "2026-10-23T08:30",
      "table_id": "10-10-0132-01",
      "title_en": "Fisher commodity price index, United States dollar terms, Bank of Canada, monthly",
      "title_fr": "Indice Fisher des prix des produits de base, établi en dollars des États-Unis, Banque du Canada, mensuel",
      "url": "https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1010013201"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of tables released or updated on the specified date. |
| `date` | The queried calendar release date in YYYY-MM-DD format. |
| `note` | Informational string explaining missing data (such as weekends or holidays), or null when releases exist. |
| `tables[].product_id` | The eight-digit numeric identifier for the table or cube. |
| `tables[].table_id` | The standard hyphenated table identifier string (e.g., "10-10-0132-01"). |
| `tables[].title_en` | The official English title of the table. |
| `tables[].title_fr` | The official French title of the table. |
| `tables[].frequency` | The update cadence of the table, such as Daily, Weekly, or Monthly. |
| `tables[].release_time` | Local Eastern release timestamp formatted as YYYY-MM-DDTHH:MM. |
| `tables[].url` | Direct URL to access the table on the Statistics Canada web viewer. |

### Notes

- The date parameter must match the pattern YYYY-MM-DD in Eastern time; dates in the future are rejected.
- Dates without scheduled publications, such as weekends and Canadian statutory holidays, return an empty tables array with an explanation in the note field.
- To retrieve the actual data rows or structure for an identified table, query [statcan/table-data](/apis/statcan/table-data) or [statcan/table-metadata](/apis/statcan/table-metadata).
- Data comes from Statistics Canada and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/statcan/changed-tables.json`](../../../catalog/models/statcan/changed-tables.json) · Store page: https://www.sandbase.ai/model/statcan/changed-tables
