# SAM.gov Exclusions List API: pricing, parameters and code examples

`sam-gov/exclusions-list` · data API · SAM.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Collect every active exclusion, or one classification, in pages.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sam-gov/exclusions-list"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sam-gov/exclusions-list', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sam-gov/exclusions-list", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sam-gov/exclusions-list", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sam-gov/exclusions-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_size` | number |  | Rows per page, 1 to 500 (default 100). Each page downloads the whole 12 MB extract.  |
| `continuation` | string |  | Opaque cursor from the previous page's meta.page.next_cursor (file\|etag\|offset).  |
| `classification` | string |  | Individual, Firm, Special Entity Designation or Vessel; default all.  |

## Details

This API retrieves records from the full daily SAM.gov exclusions snapshot, covering excluded individuals, firms, special entity designations, and vessels. Requests accept pagination controls and an optional filter by entity classification. It returns structured exclusion profiles alongside metadata about the underlying snapshot file.

### Use cases

- Synchronize local compliance databases with the complete daily list of active federal exclusions.
- Filter and export active debarments specifically targeting individuals or corporate entities.
- Track exclusion effective dates, expected termination dates, and excluding agency codes for compliance audits.
- Detect updates and removals by comparing consecutive daily snapshots against each other.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sam-gov/exclusions-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `classification` | string | No | Individual, Firm, Special Entity Designation or Vessel; default all. |
| `continuation` | string | No | Opaque cursor from the previous page's meta.page.next_cursor (file/etag/offset). |
| `page_size` | number | No | Rows per page, 1 to 500 (default 100). Each page downloads the whole 12 MB extract. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "columns": [
    "Classification"
  ],
  "content_hash": "f5729fe0cb60ea7c9ac114652aa1a983-2",
  "count": 100,
  "etag": "f5729fe0cb60ea7c9ac114652aa1a983-2",
  "file_date": "2026-12-12",
  "file_name": "SAM_Exclusions_Public_Extract_V2_26346.ZIP",
  "has_more": true,
  "hash_source": "s3_etag",
  "inner_file_name": "SAM_Exclusions_Public_Extract_V2_26346.CSV",
  "next_offset": 100,
  "offset": 0,
  "publication_id": "SAM_Exclusions_Public_Extract_V2_26346.ZIP",
  "published_at": "2026-12-12T10:39:02Z",
  "query": {
    "classification": null,
    "page_size": 100
  },
  "records": [
    {
      "active_date": "2024-10-09",
      "additional_comments": "All Exclusions Must be Verified by Agency POC",
      "address": {
        "address_line1": null,
        "address_line2": null,
        "address_line3": null,
        "address_line4": null,
        "city": "San Pedro",
        "country_code": "USA",
        "state_or_province_code": "CA",
        "zip_code": "90733"
      },
      "cage_code": null,
      "classification": "Individual",
      "creation_date": "2024-10-09",
      "cross_reference": null,
      "ct_code": null,
      "excluding_agency_code": "FEMA",
      "excluding_agency_name": null,
      "excluding_agency_org_id": null,
      "exclusion_program": "Reciprocal",
      "exclusion_type": "Ineligible (Proceedings Completed)",
      "first_name": "Simone",
      "is_fascsa_order": null,
      "last_name": "Gueringer",
      "middle_name": "Courtney",
      "name": null,
      "npi": null,
      "open_data_flag": null,
      "prefix": "#09594-510",
      "publication_id": "SAM_Exclusions_Public_Extract_V2_26346.ZIP",
      "record_status": "Active",
      "retrieved_at": "2026-12-13T08:30:07Z",
      "row_number": 1,
      "sam_number": "9e881fc8-aec1-455f-a5c5-4a0b4b3a8d8c",
      "source": "public_extract_csv",
      "source_record_id": "9e881fc8-aec1-455f-a5c5-4a0b4b3a8d8c",
      "source_url": "https://sam.gov/api/prod/fileextractservices/v1/api/download/Exclusions/Public%20V2/SAM_Exclusions_Public_Extract_V2_26346.ZIP?privacy=Public",
      "suffix": null,
      "termination_date": "2028-10-23",
      "uei_sam": null,
      "update_date": null
    }
  ],
  "retrieved_at": "2026-12-13T08:30:07Z",
  "size_bytes": 11906818,
  "source_url": "https://sam.gov/api/prod/fileextractservices/v1/api/download/Exclusions/Public%20V2/SAM_Exclusions_Public_Extract_V2_26346.ZIP?privacy=Public",
  "total_matching": 169237,
  "total_rows": 169237,
  "uncompressed_size_bytes": 78757298
}
```

### Response fields

| Field | Meaning |
|---|---|
| `file_name` | The name of the source snapshot ZIP archive processed for this response. |
| `total_matching` | The total number of exclusion records matching the applied query filter. |
| `next_offset` | The zero-based record index indicating where the subsequent page begins. |
| `records[].sam_number` | The unique UUID identifier assigned to the exclusion record within SAM.gov. |
| `records[].classification` | The entity type of the excluded party, such as Individual, Firm, Special Entity Designation, or Vessel. |
| `records[].exclusion_type` | The legal category of the debarment, such as Ineligible (Proceedings Completed). |
| `records[].excluding_agency_code` | The acronym or agency identifier of the federal department that issued the exclusion. |
| `records[].active_date` | The date when the exclusion went into effect, formatted as YYYY-MM-DD. |
| `records[].termination_date` | The date when the exclusion is scheduled to end, formatted as YYYY-MM-DD, or null if indefinite. |
| `records[].address.city` | The city associated with the excluded party's recorded location. |

### Notes

- Page sizes can range from 1 to 500 rows, with a default of 100.
- Pagination uses the continuation parameter pinned to a specific snapshot; if a new daily extract is published during pagination, calls will return an invalid_input error with issue code publication_changed.
- Because this endpoint produces full daily snapshots rather than incremental delta logs, diffing subsequent runs is required to track status changes, or you can check specific records using [sam-gov/exclusions-get](/apis/sam-gov/exclusions-get).
- Data comes from SAM.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sam-gov/exclusions-list.json`](../../../catalog/models/sam-gov/exclusions-list.json) · Store page: https://www.sandbase.ai/model/sam-gov/exclusions-list
