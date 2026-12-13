# SAM.gov Exclusions Status API: pricing, parameters and code examples

`sam-gov/exclusions-status` · data API · SAM.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Check for a new daily exclusions snapshot before exclusions_list, or to pin a publication.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sam-gov/exclusions-status"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sam-gov/exclusions-status', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sam-gov/exclusions-status", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sam-gov/exclusions-status", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sam-gov/exclusions-status` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `file_name` | string |  | Pin one listed file name (default: the newest daily file).  |

## Details

Version check of the daily public exclusions extract (SAM_Exclusions_Public_Extract_V2_YYDDD.ZIP, Julian-dated, about 12 MB zip holding a 79 MB CSV): file name as publication_id, S3 Last-Modified, size and ETag from a 1 KB range read through the download route's 303, and the inner CSV's name and sizes from the zip local header. The zip fits the runner cap, so hand_off is false; exclusions_list reads it. record_count is null until a full read.

### When to use

Check for a new daily exclusions snapshot before exclusions_list, or to pin a publication.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sam-gov/exclusions-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `file_name` | string | No | Pin one listed file name (default: the newest daily file). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cadence": "daily full snapshot (Julian YYDDD stamp); no delta feed, diff consecutive snapshots",
  "content_hash": "f5729fe0cb60ea7c9ac114652aa1a983-2",
  "date_modified_label": "Dec 12,2026",
  "description": "This data package is refreshed daily and contains the publicly available data for all active exclusion records entered by the Federal government identifying ...",
  "etag": "f5729fe0cb60ea7c9ac114652aa1a983-2",
  "file_date": "2026-12-12",
  "file_format": "ZIP, CSV",
  "file_name": "SAM_Exclusions_Public_Extract_V2_26346.ZIP",
  "file_url": "https://sam.gov/api/prod/fileextractservices/v1/api/download/Exclusions/Public%20V2/SAM_Exclusions_Public_Extract_V2_26346.ZIP?privacy=Public",
  "files_listed": [
    {
      "date_modified": "Dec 12,2026",
      "display_key": "SAM_Exclusions_Public_Extract_V2_26346.ZIP",
      "file_format": "ZIP, CSV",
      "key": "Exclusions/Public V2/SAM_Exclusions_Public_Extract_V2_26346.ZIP"
    }
  ],
  "hand_off": false,
  "hand_off_reason": null,
  "hash_source": "s3_etag",
  "inner_entry": {
    "compressed_size": 11906636,
    "method": 8,
    "name": "SAM_Exclusions_Public_Extract_V2_26346.CSV",
    "uncompressed_size": 78757298
  },
  "julian_stamp": "26346",
  "last_modified_header": "Sat, 12 Dec 2026 10:39:02 GMT",
  "listing_url": "https://sam.gov/api/prod/fileextractservices/v1/api/listfiles?domain=Exclusions/Public%20V2&privacy=Public",
  "publication_id": "SAM_Exclusions_Public_Extract_V2_26346.ZIP",
  "published_at": "2026-12-12T10:39:02Z",
  "record_count": null,
  "record_count_note": "known only after a full read; exclusions_list reports total_rows",
  "retrieved_at": "2026-12-13T08:30:07Z",
  "size_bytes": 11906818
}
```

### Notes

- Data comes from SAM.gov through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sam-gov/exclusions-status.json`](../../../catalog/models/sam-gov/exclusions-status.json) · Store page: https://www.sandbase.ai/model/sam-gov/exclusions-status
