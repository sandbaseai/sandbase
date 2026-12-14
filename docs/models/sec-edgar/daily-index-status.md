# SEC EDGAR Daily Index Status API: pricing, parameters and code examples

`sec-edgar/daily-index-status` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To learn which day's index exists before daily_index_list, or to pin a publication.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/daily-index-status"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/daily-index-status', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/daily-index-status", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/daily-index-status", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sec-edgar/daily-index-status` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string |  | Business day (YYYY-MM-DD). Default: the newest published day. Files appear at about 22:00 US Eastern; weekends and federal holidays have none. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

Returns version metadata, verification hashes, and row counts for a single SEC EDGAR daily filings index. It accepts an optional business date in YYYY-MM-DD format and defaults to the most recently published index. It also provides the status of the quarterly full-index rebuild to track file removals.

### Use cases

- Check whether the daily index for a specific filing date has been generated before triggering data extraction.
- Pin and verify the integrity of an index file version using its publication ID, ETag, and SHA-256 hash.
- Inspect the total row count and distinct record count for a specific business day's filings.
- Retrieve metadata for the weekly full-index rebuild to detect filing deletions and corrections.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/daily-index-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `date` | string | No | Business day (YYYY-MM-DD). Default: the newest published day. Files appear at about 22:00 US Eastern; weekends and federal holidays have none. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "available_dates_in_quarter": [
    "2026-10-01"
  ],
  "content_hash": "5cd9b86ee474361db8a971c2ffe75c51ae300266f606370d30d359771f374018",
  "date": "2026-12-11",
  "directory_last_modified_et": "12/11/2026 10:07:17 PM",
  "etag": "dba788820904113a9f67d59b8fab5f00",
  "file_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/index.20261211.json",
  "full_index": {
    "etag": "9b564fc9fb94f802a9e9b8a22de0a1dc",
    "last_modified": "2026-12-12T08:52:54Z",
    "size_bytes": 20851989,
    "url": "https://www.sec.gov/Archives/edgar/full-index/2026/QTR4/master.idx"
  },
  "hash_source": "sha256_of_body",
  "latest_available_date": "2026-12-11",
  "observed_at_ms": 1797128950922,
  "publication_id": "dba788820904113a9f67d59b8fab5f00",
  "published_at": "2026-12-12T03:07:17Z",
  "quarter_listing_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/index.json",
  "record_count": 2677,
  "removals_note": "Daily files only add filings; deletions and corrections appear in the weekly full-index rebuild (full_index), which the downstream must diff.",
  "row_count": 4120,
  "size_bytes": 990485,
  "source_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/index.20261211.json"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `date` | The filing business date represented by this index, formatted as YYYY-MM-DD. |
| `publication_id` | The unique publication identifier matching the S3 ETag of the index file. |
| `content_hash` | The SHA-256 hash string calculated over the body of the index file. |
| `size_bytes` | The size of the daily index file measured in bytes. |
| `row_count` | The total number of rows contained in the daily index file. |
| `record_count` | The count of distinct filings represented in the daily index. |
| `available_dates_in_quarter[]` | An array of YYYY-MM-DD strings representing all published daily index dates in the current quarter. |
| `full_index.url` | The direct URL to the quarter's weekly full-index master file used to reconcile removals and revisions. |
| `published_at` | The timestamp when the daily index was published, formatted as an ISO 8601 UTC string. |

### Notes

- The date parameter must match the YYYY-MM-DD format; if omitted, the endpoint defaults to the latest published business day.
- Daily files generally appear around 22:00 US Eastern on business days and are not generated on weekends or US federal holidays.
- Filing removals and corrections do not appear in daily indices; diff against the weekly full index or fetch filing rows via [sec-edgar/daily-index-list](/apis/sec-edgar/daily-index-list) and [sec-edgar/daily-index-get](/apis/sec-edgar/daily-index-get).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/daily-index-status.json`](../../../catalog/models/sec-edgar/daily-index-status.json) · Store page: https://www.sandbase.ai/model/sec-edgar/daily-index-status
