# OFAC Sanctions Source Status API: pricing, parameters and code examples

`ofac/source-status` · data API · OFAC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Before `records_list` or `records_changes`, to decide whether the list moved (compare publication_id / sha256 with the last run) and to hand the SDN bulk file to a downloader.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "bulk_file": {
    "delta_name": "2026-12-10_delta.xml",
    "etag": "\"2f59661ec16d0841fe99849320ee65d4\"",
    "file_name": "SDN_ENHANCED.XML",
    "fits_single_fetch": false,
    "s3_publication_id": 1120,
    "sha256": "ab93cd3490aa1cdea9855c19690a81e6295de24b4c25d5bb0eee4c3488b658e7",
    "sha384": "aa4771c6f1701bfff628f9b10782a0358138812b6fac722877ce1052b156e7c8eb5ef006fbcc43da630b7be712ab2f99",
    "sha512": "c5312304a2f06817ebe9316e4c2c05bc555daab2dac5604f7dd8047adf35f37f198f3e08474442742125ed0ef58e105a3fa1c96a5cdf7846777f08b8e1fe812e",
    "size": 111185990,
    "url": "https://sanctionslistservice.ofac.treas.gov/api/PublicationPreview/exports/SDN_ENHANCED.XML",
    "zip_file_name": "SDN_ENHANCED.ZIP",
    "zip_size": 6851844,
    "zip_url": "https://sanctionslistservice.ofac.treas.gov/api/PublicationPreview/exports/SDN_ENHANCED.ZIP"
  },
  "content_hash": "sha256:ab93cd3490aa1cdea9855c19690a81e6295de24b4c25d5bb0eee4c3488b658e7",
  "data_as_of": "2026-12-10T00:00:00-05:00",
  "files": [
    {
      "description": "Compressed XML version of the SDN list that conforms to the enhanced data standard",
      "download_link": "Published/579a0602-bb3e-4924-9658-a13ac60313bc/2026-12-09/30d36ec1-0acc-4973-92aa-0a45691fda91/SDN_ENHANCED.ZIP",
      "external": false,
      "file_name": "SDN_ENHANCED.ZIP",
      "last_updated": "2026-12-10T00:00:00",
      "sha256": null,
      "sha384": null,
      "sha512": null,
      "size": 6851844,
      "url": "https://sanctionslistservice.ofac.treas.gov/api/PublicationPreview/exports/SDN_ENHANCED.ZIP"
    }
  ],
  "list": "sdn",
  "list_last_updated": "2026-12-10T00:00:00",
  "list_name": "SDN List",
  "observed_at_ms": 1797196992508,
  "publication_id": 1120,
  "publish_date": "12/10/2026",
  "published_at": "2026-12-10T10:01:51.207152",
  "record_count": 19635,
  "retrieved_at": "2026-12-13T21:23:11Z",
  "source_url": "https://sanctionslistservice.ofac.treas.gov/api/PublicationPreview/SdnList"
}
```

### Notes

- Data comes from OFAC Sanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ofac/source-status.json`](../../../catalog/models/ofac/source-status.json) · Store page: https://www.sandbase.ai/model/ofac/source-status
