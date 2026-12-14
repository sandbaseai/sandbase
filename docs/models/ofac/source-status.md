# OFAC Sanctions Source Status API: pricing, parameters and code examples

`ofac/source-status` · data API · OFAC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Before `records_list` or `records_changes`, to decide whether the list moved (compare publication_id / sha256 with the last run) and to hand the SDN bulk file to a downloader.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ofac/source-status", "list": "sdn"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ofac/source-status', {'list': 'sdn'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ofac/source-status", {
  "list": "sdn"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ofac/source-status", sandbase.Params{
	"list": "sdn",
})
```

Same call via the path form: `POST /v1/api/ofac/source-status` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `list` | string | yes | Which OFAC list: `sdn` (Specially Designated Nationals, export files SDN_ENHANCED.XML / SDN.XML) or `consolidated` (the Consolidated non-SDN list: SSI, FSE, CAPTA, PLC, MBS, CMIC..., export files CONS_ENHANCED.XML /…  |

## Details

Cheap version check of one OFAC list for collectors: the latest publication (GET /changes/history/{year}: publicationID and datePublished), the export catalogue (POST /api/PublicationPreview/SdnList or /ConsolidatedList: every file with size, lastUpdated and OFAC's posted SHA-256 / SHA-384 / SHA-512, the hashes shown under 'File Signatures' on sanctionslist.ofac.treas.gov), the legacy XML header read with a 2 KB Range request (publshInformation Publish_Date and Record_Count) and the Enhanced XML object's S3 metadata read with a 4 KB Range request (x-amz-meta-publication-id, ETag, byte size, dataAsOf). `bulk_file` is the hand-off for the SDN list (110 MB, above the 32 MiB fetch cap): URL, size, posted SHA-256, publication id; `fits_single_fetch` says whether one fetch can read it. Four requests, no file download.

### When to use

Before `records_list` or `records_changes`, to decide whether the list moved (compare publication_id / sha256 with the last run) and to hand the SDN bulk file to a downloader.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ofac/source-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"list": "sdn"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `list` | string | Yes | Which OFAC list: `sdn` (Specially Designated Nationals, export files SDN_ENHANCED.XML / SDN.XML) or `consolidated` (the Consolidated non-SDN list: SSI, FSE, CAPTA, PLC, MBS, CMIC..., export files CONS_ENHANCED.XML / CONSOLIDATED.XML). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "bulk_file": {
    "delta_name": "2026-10-15_delta.xml",
    "etag": "\"c3c6cc83b5526fc19c9b638ea999313f\"",
    "file_name": "CONS_ENHANCED.XML",
    "fits_single_fetch": true,
    "s3_publication_id": 1054,
    "sha256": "bcba5118a5ca4b643ee47311864a3333d76875454ed5b82d3198b38e3679da18",
    "sha384": "e22b6a7efb5104fbf68beb49f82db02717613658ffa93bab3da490ec00d32b9477d015d4dca968b322671048cf7ce17c",
    "sha512": "73fd1a932369de62660984780f2c42e3a7c21d3a4149d95def8096f710cb673a969d27439ae154491393ab56ab173cd5ffc8c118c3bb2a636b4d6afb1d96d2ad",
    "size": 3829359,
    "url": "https://sanctionslistservice.ofac.treas.gov/api/PublicationPreview/exports/CONS_ENHANCED.XML",
    "zip_file_name": "CONS_ENHANCED.ZIP",
    "zip_size": 220934,
    "zip_url": "https://sanctionslistservice.ofac.treas.gov/api/PublicationPreview/exports/CONS_ENHANCED.ZIP"
  },
  "content_hash": "sha256:bcba5118a5ca4b643ee47311864a3333d76875454ed5b82d3198b38e3679da18",
  "data_as_of": "2026-09-14T00:00:00",
  "files": [
    {
      "description": "Compressed XML version of the Consolidated Sanctions List that conforms to the enhanced data standard",
      "download_link": "Published/b4ccfc9a-f3cd-4ba0-8a0e-be09e84b4581/2026-10-15/717f0934-c28b-4824-bcb9-7060a8fae1af/CONS_ENHANCED.ZIP",
      "external": false,
      "file_name": "CONS_ENHANCED.ZIP",
      "last_updated": "2026-09-14T00:00:00",
      "sha256": null,
      "sha384": null,
      "sha512": null,
      "size": 220934,
      "url": "https://sanctionslistservice.ofac.treas.gov/api/PublicationPreview/exports/CONS_ENHANCED.ZIP"
    }
  ],
  "list": "consolidated",
  "list_last_updated": "2026-09-14T00:00:00",
  "list_name": "Consolidated List",
  "observed_at_ms": 1792279336522,
  "publication_id": 1054,
  "publish_date": "09/14/2026",
  "published_at": "2026-10-15T12:34:27.87183",
  "record_count": 481,
  "retrieved_at": "2026-10-17T23:22:13Z",
  "source_url": "https://sanctionslistservice.ofac.treas.gov/api/PublicationPreview/ConsolidatedList"
}
```

### Notes

- Data comes from OFAC Sanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ofac/source-status.json`](../../../catalog/models/ofac/source-status.json) · Store page: https://www.sandbase.ai/model/ofac/source-status
