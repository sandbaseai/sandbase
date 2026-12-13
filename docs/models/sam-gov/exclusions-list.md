# SAM.gov Exclusions List API: pricing, parameters and code examples

`sam-gov/exclusions-list` · data API · SAM.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Collect every active exclusion, or one classification, in pages.

## Pricing

- **$0.01 per call** (USD)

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

The full current list of SAM.gov exclusions from the daily public extract (SAM_Exclusions_Public_Extract_V2_YYDDD.ZIP: about 169,000 rows, individuals, firms, special entity designations and vessels), paged with a cursor pinned to the file name and its S3 ETag. Every page re-resolves the newest file through listfiles, downloads the 12 MB zip through the download route's 303, inflates and parses the quoted multi-line CSV in one pass and returns the rows of the requested window; when the publication moved on since the cursor was issued the call fails with invalid_input at /continuation (issue code publication_changed). source_record_id is the extract's SAM Number. Optional classification filter. Each daily file is a full snapshot: there is no exclusions changes feed, diff consecutive snapshots.

### When to use

Collect every active exclusion, or one classification, in pages.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "columns": [
    "Classification"
  ],
  "content_hash": "a3236cae8121651415a56828f72dc690-2",
  "count": 2,
  "etag": "a3236cae8121651415a56828f72dc690-2",
  "file_date": "2026-10-18",
  "file_name": "SAM_Exclusions_Public_Extract_V2_26291.ZIP",
  "has_more": true,
  "hash_source": "s3_etag",
  "inner_file_name": "SAM_Exclusions_Public_Extract_V2_26291.CSV",
  "next_offset": 2,
  "offset": 0,
  "publication_id": "SAM_Exclusions_Public_Extract_V2_26291.ZIP",
  "published_at": "2026-10-18T09:39:26Z",
  "query": {
    "classification": "Firm",
    "page_size": 2
  },
  "records": [
    {
      "active_date": "2024-12-04",
      "additional_comments": null,
      "address": {
        "address_line1": "3231 W Thunderbird Rd",
        "address_line2": null,
        "address_line3": null,
        "address_line4": null,
        "city": "Phoenix",
        "country_code": "USA",
        "state_or_province_code": "AZ",
        "zip_code": "85053-5605"
      },
      "cage_code": null,
      "classification": "Firm",
      "creation_date": "2024-12-04",
      "cross_reference": "(also Jason Junior Coleman, Kimberly Djai Coleman)",
      "ct_code": null,
      "excluding_agency_code": "ICE",
      "excluding_agency_name": null,
      "excluding_agency_org_id": null,
      "exclusion_program": "Reciprocal",
      "exclusion_type": "Ineligible (Proceedings Completed)",
      "first_name": null,
      "is_fascsa_order": null,
      "last_name": null,
      "middle_name": null,
      "name": "106 Coronado, LLC",
      "npi": null,
      "open_data_flag": null,
      "prefix": null,
      "publication_id": "SAM_Exclusions_Public_Extract_V2_26291.ZIP",
      "record_status": "Active",
      "retrieved_at": "2026-10-18T22:35:51Z",
      "row_number": 133797,
      "sam_number": "39e5ebc7-5766-41a9-9d6b-6956376b34ca",
      "source": "public_extract_csv",
      "source_record_id": "39e5ebc7-5766-41a9-9d6b-6956376b34ca",
      "source_url": "https://sam.gov/api/prod/fileextractservices/v1/api/download/Exclusions/Public%20V2/SAM_Exclusions_Public_Extract_V2_26291.ZIP?privacy=Public",
      "suffix": null,
      "termination_date": "2029-12-03",
      "uei_sam": "Y8CHG5Y7Z488",
      "update_date": null
    }
  ],
  "retrieved_at": "2026-10-18T22:35:51Z",
  "size_bytes": 11878470,
  "source_url": "https://sam.gov/api/prod/fileextractservices/v1/api/download/Exclusions/Public%20V2/SAM_Exclusions_Public_Extract_V2_26291.ZIP?privacy=Public",
  "total_matching": 8365,
  "total_rows": 169040,
  "uncompressed_size_bytes": 78631673
}
```

### Notes

- Data comes from SAM.gov through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sam-gov/exclusions-list.json`](../../../catalog/models/sam-gov/exclusions-list.json) · Store page: https://www.sandbase.ai/model/sam-gov/exclusions-list
