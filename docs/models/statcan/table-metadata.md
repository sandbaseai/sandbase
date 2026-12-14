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

This API returns detailed structure and metadata for a single Statistics Canada data table, including its dimensions, member hierarchies, release dates, and data-point counts. It requires either a table identifier or a Statistics Canada table viewer URL. You can also filter dimension members by name and control pagination limits.

### Use cases

- Inspect available dimensions and member IDs to build query filters for [statcan/table-data](/apis/statcan/table-data).
- Resolve a table URL copied from the Statistics Canada website into standardized IDs and metadata.
- Verify the temporal coverage, update frequency, and archive status of a specific statistical cube.
- Search for specific geographic regions or product categories within large dimension member hierarchies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/statcan/table-metadata" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"table": "18100004"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "archive_status": "CURRENT - a cube available to the public and that is current",
  "archived": false,
  "attribution": "Source: Statistics Canada. Reproduced and distributed on an \"as is\" basis under the Statistics Canada Open Licence.",
  "cansim_id": "326-0020",
  "datapoint_count": 1158928,
  "dimensions": [
    {
      "has_unit": false,
      "matching_count": 30,
      "member_count": 30,
      "members": [
        {
          "classification_code": "11124",
          "geo_level": 0,
          "member_id": 2,
          "name_en": "Canada",
          "name_fr": "Canada",
          "parent_member_id": null,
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
  "end_date": "2026-11-01",
  "footnote_count": 79,
  "footnotes": null,
  "frequency": "Monthly",
  "member_query": null,
  "observed_at_ms": 1797263102700,
  "product_id": 18100004,
  "release_time": "2026-12-14T08:30",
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

### Response fields

| Field | Meaning |
|---|---|
| `table_id` | The standard hyphenated Statistics Canada table identifier, such as 18-10-0004-01. |
| `archived` | A boolean indicating whether the table is inactive and no longer updated. |
| `datapoint_count` | The total number of individual data points stored across all series in the table. |
| `start_date` | The earliest observation date covered by the table, formatted as YYYY-MM-DD. |
| `end_date` | The latest observation date covered by the table, formatted as YYYY-MM-DD. |
| `dimensions[].name_en` | The English label for the dimension, such as Geography or Products and product groups. |
| `dimensions[].members[].member_id` | The integer identifier for the specific member within the dimension, used when querying data. |
| `dimensions[].members[].name_en` | The English name of the dimension member. |
| `dimensions[].members[].parent_member_id` | The member_id of the parent category in the hierarchy, or null if the member is at the top level. |
| `dimensions[].members_truncated` | A boolean indicating whether the returned member list was capped by the max_members limit. |

### Notes

- Accepts table identifiers in multiple formats (such as 18100004, 18-10-0004-01, or 1810000401) or via direct URL in the url parameter.
- Use member_query to filter dimension members by English or French text without regard to case or accents.
- Member lists can be capped per dimension using max_members, and dimensions[].members_truncated will indicate if any entries were omitted.
- Footnotes are excluded by default and can be retrieved by setting include_footnotes to true.
- Data comes from Statistics Canada and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/statcan/table-metadata.json`](../../../catalog/models/statcan/table-metadata.json) · Store page: https://www.sandbase.ai/model/statcan/table-metadata
