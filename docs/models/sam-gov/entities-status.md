# SAM.gov Entities Status API: pricing, parameters and code examples

`sam-gov/entities-status` · data API · SAM.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Learn whether a new monthly entity extract was published and get its URL, size, hash and record count before downloading it elsewhere.

## Pricing

- **$0.01 per call** (USD)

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

Version check and hand-off for the public monthly entity registration extract (SAM_PUBLIC_MONTHLY_V2_YYYYMMDD.ZIP in SAM.gov Data Services, about 149 MB): file name as publication_id, S3 Last-Modified, size and ETag from a 64 KB range read through the download route's 303 (the presigned URL is resolved per call and never stored), and the record count from the pipe file's BOF line decoded from the nested zip heads. hand_off is true because the file exceeds the runner's 32 MiB cap; file_url is the sam.gov download route. No daily public entity file exists.

### When to use

Learn whether a new monthly entity extract was published and get its URL, size, hash and record count before downloading it elsewhere.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "bof_file_date": "2026-10-05",
  "bof_line": "BOF PUBLIC V2 00000000 20261005 0905712 0008359",
  "cadence": "monthly (public daily entity files do not exist; the folder holds the monthly V2 file and its UTF-8 twin only)",
  "content_hash": "7e4d95ff69b33afc8d04556c55b3f1ca-18",
  "date_modified_label": "Oct 04,2026",
  "description": "This data package contains the entity registration data publicly available under the Freedom of Information Act (FOIA) for those registered in SAM to do busi...",
  "etag": "7e4d95ff69b33afc8d04556c55b3f1ca-18",
  "file_date": "2026-10-05",
  "file_format": "ZIP, Pipe-Delimited",
  "file_name": "SAM_PUBLIC_MONTHLY_V2_20261005.ZIP",
  "file_url": "https://sam.gov/api/prod/fileextractservices/v1/api/download/Entity%20Registration/Public%20V2/SAM_PUBLIC_MONTHLY_V2_20261005.ZIP?privacy=Public",
  "files_listed": [
    {
      "date_modified": "Oct 04,2026",
      "display_key": "SAM_PUBLIC_MONTHLY_V2_20261005.ZIP",
      "file_format": "ZIP, Pipe-Delimited",
      "key": "Entity Registration/Public V2/SAM_PUBLIC_MONTHLY_V2_20261005.ZIP"
    }
  ],
  "hand_off": true,
  "hand_off_reason": "the monthly extract (149228825 bytes) exceeds the runner's 33554432-byte response cap; download file_url (it answers 303 to a presigned S3 URL valid for 2700...",
  "hash_source": "s3_etag",
  "inner_entry": {
    "compressed_size": 149210042,
    "method": 8,
    "name": "SAM_PUBLIC_MONTHLY_V2_20261005_c7d262ab2b63483dbe2bf892f1d18432.dat",
    "uncompressed_size": 553044161
  },
  "last_modified_header": "Mon, 05 Oct 2026 02:35:59 GMT",
  "listing_url": "https://sam.gov/api/prod/fileextractservices/v1/api/listfiles?domain=Entity%20Registration/Public%20V2&privacy=Public",
  "outer_entry": {
    "compressed_size": 149228659,
    "method": 8,
    "name": "SAM_PUBLIC_MONTHLY_V2_20261005.ZIP",
    "uncompressed_size": 149210274
  },
  "publication_id": "SAM_PUBLIC_MONTHLY_V2_20261005.ZIP",
  "published_at": "2026-10-05T02:35:59Z",
  "record_count": 905712,
  "retrieved_at": "2026-10-18T22:35:33Z",
  "size_bytes": 149228825
}
```

### Notes

- Data comes from SAM.gov through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sam-gov/entities-status.json`](../../../catalog/models/sam-gov/entities-status.json) · Store page: https://www.sandbase.ai/model/sam-gov/entities-status
