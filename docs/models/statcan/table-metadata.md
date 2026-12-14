# Statistics Canada Table Metadata API: pricing, parameters and code examples

`statcan/table-metadata` · data API · Statistics Canada · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After search_tables, to see a table's dimensions and member names before calling table_data; or to resolve a table number pasted from a page.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "statcan/table-metadata"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('statcan/table-metadata', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("statcan/table-metadata", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "statcan/table-metadata", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/statcan/table-metadata` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A StatCan table-viewer URL (https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000401), instead of table.  |
| `table` | string |  | Table id in any StatCan spelling: 18100004, 1810000401, 18-10-0004-01 or 18-10-0004.  |
| `max_members` | number |  | Members listed per dimension at most.  |
| `member_query` | string |  | Only members whose English or French name contains this text.  |
| `include_footnotes` | boolean |  | Include footnotes.  |

## Details

Describe one Statistics Canada table: title, frequency, coverage dates, last release, archive status, series and data-point counts, and every dimension with its members (member_id, parent, English and French names, geographic classification code, unit). This is how to find the member names or ids table_data takes (e.g. Geography = Edmonton, Alberta; Products and product groups = All-items). member_query keeps only members whose name contains the text (case and accents ignored), and max_members caps each dimension's list (members_truncated says when). Footnotes are counted and returned with include_footnotes. WDS getCubeMetadata plus getCodeSets for unit names. An unknown table id is not_found.

### When to use

After search_tables, to see a table's dimensions and member names before calling table_data; or to resolve a table number pasted from a page.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/statcan/table-metadata" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `include_footnotes` | boolean | No | Include footnotes. |
| `max_members` | number | No | Members listed per dimension at most. |
| `member_query` | string | No | Only members whose English or French name contains this text. |
| `table` | string | No | Table id in any StatCan spelling: 18100004, 1810000401, 18-10-0004-01 or 18-10-0004. |
| `url` | string | No | A StatCan table-viewer URL (https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000401), instead of table. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "archive_status": "CURRENT - a cube available to the public and that is current",
  "archived": false,
  "attribution": "Source: Statistics Canada. Reproduced and distributed on an \"as is\" basis under the Statistics Canada Open Licence.",
  "cansim_id": "326-0020",
  "datapoint_count": 1154918,
  "dimensions": [
    {
      "has_unit": false,
      "matching_count": 3,
      "member_count": 30,
      "members": [
        {
          "classification_code": "48",
          "geo_level": 2,
          "member_id": 23,
          "name_en": "Alberta",
          "name_fr": "Alberta",
          "parent_member_id": 2,
          "terminated": false,
          "unit": null
        }
      ],
      "members_truncated": false,
      "name_en": "Geography",
      "name_fr": "Géographie",
      "position": 1
    }
  ],
  "end_date": "2026-09-01",
  "footnote_count": 79,
  "footnotes": null,
  "frequency": "Monthly",
  "member_query": "alberta",
  "observed_at_ms": 1792968985032,
  "product_id": 18100004,
  "release_time": "2026-10-19T08:30",
  "series_count": 2139,
  "source_url": "https://www150.statcan.gc.ca/t1/wds/rest/getCubeMetadata",
  "start_date": "1914-01-01",
  "subject_codes": [
    "1802"
  ],
  "survey_codes": [
    "2301"
  ],
  "table_id": "18-10-0004-01",
  "title_en": "Consumer Price Index, monthly, not seasonally adjusted",
  "title_fr": "Indice des prix à la consommation mensuel, non désaisonnalisé",
  "url": "https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000401"
}
```

### Notes

- Data comes from Statistics Canada and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/statcan/table-metadata.json`](../../../catalog/models/statcan/table-metadata.json) · Store page: https://www.sandbase.ai/model/statcan/table-metadata
