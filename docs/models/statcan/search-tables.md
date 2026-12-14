# Statistics Canada Search Tables API: pricing, parameters and code examples

`statcan/search-tables` · data API · Statistics Canada · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here to find the table for a topic (CPI, population estimates, labour force, farm cash receipts) or to resolve a table number; then call table_metadata for its dimensions or table_data for values.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "statcan/search-tables", "query": "consumer price index monthly"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('statcan/search-tables', {'query': 'consumer price index monthly'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("statcan/search-tables", {
  "query": "consumer price index monthly"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "statcan/search-tables", sandbase.Params{
	"query": "consumer price index monthly",
})
```

Same call via the path form: `POST /v1/api/statcan/search-tables` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Limit.  |
| `query` | string | yes | Words to find in the table title (all must match, any order), or a table / CANSIM id.  |
| `offset` | number |  | Rows to skip; the previous page's next_offset.  |
| `frequency` | string |  | Only tables published at this frequency.  |
| `include_archived` | boolean |  | Also return archived tables that are no longer updated.  |

## Details

Find Statistics Canada data tables by words or id. Downloads the WDS table list (getAllCubesListLite, every one of ~8,300 tables, ~5 MB) and filters it client-side: every word of the query must appear in the English or French title (case and accents ignored), or the query is a table id in any spelling (18100004, 1810000401, 18-10-0004-01) or a CANSIM id (326-0020). Exact-phrase hits rank first, then current tables, then shorter titles. Archived tables are excluded unless include_archived; frequency narrows to one cadence. Each row carries the product_id that table_metadata and table_data take, the printed table number, dates, last release time and the table-viewer URL. Paged with limit/offset; no match is a valid empty result.

### When to use

Start here to find the table for a topic (CPI, population estimates, labour force, farm cash receipts) or to resolve a table number; then call table_metadata for its dimensions or table_data for values.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/statcan/search-tables" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "consumer price index monthly"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `frequency` | string | No | Only tables published at this frequency. |
| `include_archived` | boolean | No | Also return archived tables that are no longer updated. |
| `limit` | number | No | Limit. |
| `offset` | number | No | Rows to skip; the previous page's next_offset. |
| `query` | string | Yes | Words to find in the table title (all must match, any order), or a table / CANSIM id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "Source: Statistics Canada. Reproduced and distributed on an \"as is\" basis under the Statistics Canada Open Licence.",
  "count": 2,
  "frequency": null,
  "include_archived": false,
  "limit": 20,
  "next_offset": null,
  "observed_at_ms": 1797197045261,
  "offset": 0,
  "query": "consumer price index monthly",
  "source_url": "https://www150.statcan.gc.ca/t1/wds/rest/getAllCubesListLite",
  "tables": [
    {
      "archived": false,
      "cansim_id": "326-0022",
      "end_date": "2026-10-01",
      "frequency": "Monthly",
      "product_id": 18100006,
      "release_time": "2026-11-16T13:30:00Z",
      "start_date": "1992-01-01",
      "subject_codes": [
        "18"
      ],
      "survey_codes": [
        "2301"
      ],
      "table_id": "18-10-0006-01",
      "title_en": "Consumer Price Index, monthly, seasonally adjusted",
      "title_fr": "Indice des prix à la consommation, mensuel, désaisonnalisé",
      "url": "https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000601"
    }
  ],
  "total_matches": 2,
  "total_tables": 8277
}
```

### Notes

- Data comes from Statistics Canada and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/statcan/search-tables.json`](../../../catalog/models/statcan/search-tables.json) · Store page: https://www.sandbase.ai/model/statcan/search-tables
