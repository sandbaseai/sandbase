# SEC EDGAR Ownership 13D13G Status API: pricing, parameters and code examples

`sec-edgar/ownership-13d13g-status` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To learn which day's index exists and how many 13D/13G filings it holds before ownership_13d13g_list, or to pin a publication.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/ownership-13d13g-status"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/ownership-13d13g-status', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/ownership-13d13g-status", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/ownership-13d13g-status", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sec-edgar/ownership-13d13g-status` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string |  | Business day (YYYY-MM-DD). Default: the newest published day. Files appear at about 22:00 US Eastern; weekends and federal holidays have none. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

Version check of one day's Schedule 13D/13G publication: the EDGAR daily index master.YYYYMMDD.idx, or index.YYYYMMDD.json from 2026-12-07 (publication_id = its S3 ETag) with Last-Modified, size, SHA-256, the 13D/13G row and distinct-filing counts split by form type and by structured (SCHEDULE 13D/13G, XML since 2024-12-18) versus legacy (SC 13D/13G), and the days available in the quarter. Without a date, the newest published day.

### When to use

To learn which day's index exists and how many 13D/13G filings it holds before ownership_13d13g_list, or to pin a publication.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/ownership-13d13g-status" \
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
  "by_form": {
    "SCHEDULE 13D": 3,
    "SCHEDULE 13D/A": 18,
    "SCHEDULE 13G": 6,
    "SCHEDULE 13G/A": 8
  },
  "content_hash": "5cd9b86ee474361db8a971c2ffe75c51ae300266f606370d30d359771f374018",
  "date": "2026-12-11",
  "directory_last_modified_et": "12/11/2026 10:07:17 PM",
  "etag": "dba788820904113a9f67d59b8fab5f00",
  "file_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/index.20261211.json",
  "hash_source": "sha256_of_body",
  "index_row_count": 4120,
  "latest_available_date": "2026-12-11",
  "legacy_count": 0,
  "observed_at_ms": 1797128959205,
  "publication_id": "dba788820904113a9f67d59b8fab5f00",
  "published_at": "2026-12-12T03:07:17Z",
  "quarter_listing_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/index.json",
  "record_count": 35,
  "row_count": 70,
  "size_bytes": 990485,
  "source_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/index.20261211.json",
  "structured_count": 35,
  "structured_since": "2024-12-18"
}
```

### Notes

- Data comes from SEC EDGAR through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/ownership-13d13g-status.json`](../../../catalog/models/sec-edgar/ownership-13d13g-status.json) · Store page: https://www.sandbase.ai/model/sec-edgar/ownership-13d13g-status
