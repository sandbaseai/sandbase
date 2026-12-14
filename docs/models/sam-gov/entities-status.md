# SAM.gov Entities Status API: pricing, parameters and code examples

`sam-gov/entities-status` · data API · SAM.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Learn whether a new monthly entity extract was published and get its URL, size, hash and record count before downloading it elsewhere.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sam-gov/entities-status"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sam-gov/entities-status', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sam-gov/entities-status", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sam-gov/entities-status", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sam-gov/entities-status` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `file_name` | string |  | Pin one listed file name (default: the newest SAM_PUBLIC_MONTHLY_V2 file).  |

## Details

This API returns metadata and direct download links for the official monthly public entity registration extract published by SAM.gov. It provides file identifiers, publication timestamps, file sizes, ETag hashes, and internal record counts extracted from the archive header. Requests can be sent empty to target the latest monthly release or supply a specific file name.

### Use cases

- Check whether a new monthly SAM.gov entity extract is available before initiating a large download.
- Validate the byte size, ETag hash, or record count of a downloaded entity extract archive.
- Automate recurring ingestion pipelines by retrieving the latest presigned source download URL.
- Retrieve file metadata for specific historical monthly public entity registration snapshots.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sam-gov/entities-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `file_name` | string | No | Pin one listed file name (default: the newest SAM_PUBLIC_MONTHLY_V2 file). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "bof_file_date": "2026-12-06",
  "bof_line": "BOF PUBLIC V2 00000000 20261206 0918786 0008423",
  "cadence": "monthly (public daily entity files do not exist; the folder holds the monthly V2 file and its UTF-8 twin only)",
  "content_hash": "5dd8841a4dbf5065a284a5afe1577336-18",
  "date_modified_label": "Dec 07,2026",
  "description": "This data package contains the entity registration data publicly available under the Freedom of Information Act (FOIA) for those registered in SAM to do busi...",
  "etag": "5dd8841a4dbf5065a284a5afe1577336-18",
  "file_date": "2026-12-06",
  "file_format": "ZIP, Pipe-Delimited",
  "file_name": "SAM_PUBLIC_MONTHLY_V2_20261206.ZIP",
  "file_url": "https://sam.gov/api/prod/fileextractservices/v1/api/download/Entity%20Registration/Public%20V2/SAM_PUBLIC_MONTHLY_V2_20261206.ZIP?privacy=Public",
  "files_listed": [
    {
      "date_modified": "Dec 07,2026",
      "display_key": "SAM_PUBLIC_MONTHLY_V2_20261206.ZIP",
      "file_format": "ZIP, Pipe-Delimited",
      "key": "Entity Registration/Public V2/SAM_PUBLIC_MONTHLY_V2_20261206.ZIP"
    }
  ],
  "hand_off": true,
  "hand_off_reason": "the monthly extract (149737930 bytes) exceeds the runner's 33554432-byte response cap; download file_url (it answers 303 to a presigned S3 URL valid for 2700...",
  "hash_source": "s3_etag",
  "inner_entry": {
    "compressed_size": 149718696,
    "method": 8,
    "name": "SAM_PUBLIC_MONTHLY_V2_20261206.dat",
    "uncompressed_size": 562253355
  },
  "last_modified_header": "Mon, 07 Dec 2026 16:03:11 GMT",
  "listing_url": "https://sam.gov/api/prod/fileextractservices/v1/api/listfiles?domain=Entity%20Registration/Public%20V2&privacy=Public",
  "outer_entry": {
    "compressed_size": 149737764,
    "method": 8,
    "name": "SAM_PUBLIC_MONTHLY_V2_20261206.ZIP",
    "uncompressed_size": 149718862
  },
  "publication_id": "SAM_PUBLIC_MONTHLY_V2_20261206.ZIP",
  "published_at": "2026-12-07T16:03:11Z",
  "record_count": 918786,
  "retrieved_at": "2026-12-13T08:30:06Z",
  "size_bytes": 149737930
}
```

### Response fields

| Field | Meaning |
|---|---|
| `publication_id` | The unique publication identifier matching the primary extract archive file name. |
| `file_url` | Direct download URL for the target ZIP archive that returns an HTTP 303 redirect to a presigned S3 object. |
| `size_bytes` | Total compressed size of the archive file in bytes. |
| `record_count` | Total number of entity records contained in the data file, decoded from the file's BOF header. |
| `published_at` | ISO 8601 UTC timestamp indicating when the extract file was uploaded or modified in storage. |
| `etag` | S3 entity tag (ETag) string representing the content hash of the remote file. |
| `files_listed[]` | List of available public entity extract archives discovered in the source directory. |
| `files_listed[].display_key` | Display file name of an available entity extract archive. |
| `inner_entry.uncompressed_size` | Uncompressed size in bytes of the inner pipe-delimited .dat entity data file. |
| `hand_off` | Boolean flag indicating true when the file size exceeds the runner cap and must be downloaded via file_url. |

### Notes

- Public SAM.gov entity extracts are generated on a monthly cadence; no daily public extract files exist.
- Because the monthly archive (~149 MB) exceeds the runner's direct response cap, `hand_off` is set to true and callers must fetch the payload using `file_url`.
- If no `file_name` parameter is provided, the endpoint automatically checks and returns the most recent monthly V2 archive.
- For querying individual entity registrations via an API instead of bulk files, use [sam-gov/entities-get](/apis/sam-gov/entities-get) or [sam-gov/entities-search](/apis/sam-gov/entities-search).
- Data comes from SAM.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sam-gov/entities-status.json`](../../../catalog/models/sam-gov/entities-status.json) · Store page: https://www.sandbase.ai/model/sam-gov/entities-status
