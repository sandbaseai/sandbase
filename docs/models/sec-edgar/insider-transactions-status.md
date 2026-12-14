# SEC EDGAR Insider Transactions Status API: pricing, parameters and code examples

`sec-edgar/insider-transactions-status` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To learn which quarters exist and whether a quarter was re-posted before insider_transactions_list, or to hand the file URL to a downstream that reads the ZIP itself.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/insider-transactions-status"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/insider-transactions-status', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/insider-transactions-status", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/insider-transactions-status", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sec-edgar/insider-transactions-status` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `quarter` | string |  | Quarter label as in the file name (2026q3). Default: the newest quarter linked on the page. Pattern: ^[0-9]{4}[qQ][1-4]$.  |
| `include_hash` | boolean |  | Download the ZIP and report content_hash, tables and record_count (default false: HEAD only).  |

## Details

This endpoint returns status metadata, file URLs, publication timestamps, and file sizes for quarterly SEC EDGAR insider transaction data sets (Forms 3, 4, and 5). It takes an optional quarter identifier and an optional boolean flag to download and inspect archive contents. When no quarter is provided, the API defaults to the most recently published quarter.

### Use cases

- Check which quarterly insider transaction data sets are currently published and available for download.
- Detect whether a quarterly archive has been updated or re-posted before pulling records via insider transaction query endpoints.
- Retrieve the exact download URL and file size to ingest the raw quarterly ZIP archive into internal storage pipelines.
- Inspect the SHA-256 hash and internal table row counts of a quarterly archive to verify file integrity.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/insider-transactions-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `include_hash` | boolean | No | Download the ZIP and report content_hash, tables and record_count (default false: HEAD only). |
| `quarter` | string | No | Quarter label as in the file name (2026q3). Default: the newest quarter linked on the page. Pattern: ^[0-9]{4}[qQ][1-4]$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "available_quarters": [
    "2026q3"
  ],
  "content_hash": null,
  "discovery_url": "https://www.sec.gov/data-research/sec-markets-data/insider-transactions-data-sets",
  "file_url": "https://www.sec.gov/files/datastandardsinnovation/data/insider-transactions-data-sets/2026q3_form345.zip",
  "hash_source": null,
  "latest_quarter": "2026q3",
  "observed_at_ms": 1797128956840,
  "publication_id": "2026q3/2026-10-07T15:48:02Z/8660776",
  "published_at": "2026-10-07T15:48:02Z",
  "quarter": "2026q3",
  "readme_url": "https://www.sec.gov/files/insider_transactions_readme.pdf",
  "record_count": null,
  "record_count_table": null,
  "size_bytes": 8660776,
  "size_label": "8.26 MB",
  "source_url": "https://www.sec.gov/files/datastandardsinnovation/data/insider-transactions-data-sets/2026q3_form345.zip",
  "tables": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `available_quarters` | List of quarterly data set identifiers currently published and available on the SEC data sets page, formatted as YYYYqN. |
| `latest_quarter` | The quarter identifier for the most recent data set found on the source page. |
| `quarter` | The quarter identifier evaluated for this response, matching the requested quarter or defaulting to the latest. |
| `file_url` | Direct URL to download the quarterly ZIP archive containing Forms 3, 4, and 5 data. |
| `published_at` | Last-Modified timestamp of the data set file reported by the host server, in ISO 8601 UTC format. |
| `publication_id` | Unique composite identifier constructed from the quarter, publication timestamp, and file size in bytes. |
| `size_bytes` | Total size of the compressed quarterly ZIP file in bytes. |
| `content_hash` | SHA-256 hash of the quarterly archive, populated only when include_hash is set to true. |
| `readme_url` | Direct URL to the official SEC documentation PDF explaining the data set schema and layout. |

### Notes

- The quarter parameter must match the case-insensitive format ^[0-9]{4}[qQ][1-4]$ (e.g., 2026q3).
- By default, the endpoint performs a HEAD request; setting include_hash to true downloads the 8 to 15 MB ZIP to compute content_hash, tables, and record_count.
- Check this endpoint to verify publication versions before querying granular rows with [sec-edgar/insider-transactions-list](/apis/sec-edgar/insider-transactions-list) or [sec-edgar/insider-transactions-get](/apis/sec-edgar/insider-transactions-get).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/insider-transactions-status.json`](../../../catalog/models/sec-edgar/insider-transactions-status.json) · Store page: https://www.sandbase.ai/model/sec-edgar/insider-transactions-status
