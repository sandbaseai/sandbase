# SEC EDGAR Companies Status API: pricing, parameters and code examples

`sec-edgar/companies-status` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Before a bulk run of companies_list, or to detect that the ticker index changed.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/companies-status"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/companies-status', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/companies-status", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/companies-status", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sec-edgar/companies-status` with the body above minus `model`.

## Details

This endpoint returns current version metadata, file size, SHA-256 hashes, and record counts for the SEC EDGAR company tickers exchange file, alongside HTTP header metadata for bulk submissions. It requires no request parameters. Use this data to detect whether the SEC reference index has changed before running downstream synchronization jobs.

### Use cases

- Check whether the upstream company tickers directory has changed before initiating an ingestion job.
- Obtain the publication_id hash required to pin downstream queries in sec-edgar/companies-list.
- Inspect current distribution counts of reporting companies across listing exchanges like NYSE or CBOE.
- Track update timestamps and file sizes for the SEC EDGAR bulk submissions archive without downloading the full payload.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/companies-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "bulk_submissions": {
    "etag": "0d4133dcd0d0eda77031202678dc1426-189",
    "last_modified": "2026-12-12T05:58:52Z",
    "size_bytes": 1585130406,
    "url": "https://www.sec.gov/Archives/edgar/daily-index/bulkdata/submissions.zip"
  },
  "content_hash": "d32a0bdcf3627b78ad54445932ff5a2c8b680877a2414e3cf34dae57a2f357f1",
  "exchanges": [
    {
      "count": 149,
      "exchange": "(none)"
    }
  ],
  "file_url": "https://www.sec.gov/files/company_tickers_exchange.json",
  "hash_source": "sha256_of_body",
  "last_modified": "Tue, 08 Dec 2026 22:22:11 GMT",
  "observed_at_ms": 1797128947058,
  "publication_id": "d32a0bdcf3627b78ad54445932ff5a2c8b680877a2414e3cf34dae57a2f357f1",
  "published_at": "2026-12-08T22:22:11Z",
  "record_count": 7953,
  "size_bytes": 518671,
  "source_url": "https://www.sec.gov/files/company_tickers_exchange.json",
  "ticker_count": 10338
}
```

### Response fields

| Field | Meaning |
|---|---|
| `publication_id` | The SHA-256 hash of the company ticker exchange file body, used as a stable release identifier. |
| `record_count` | The total number of unique company CIK entities present in the index file. |
| `ticker_count` | The total count of individual ticker records mapped across all reporting entities. |
| `exchanges[].exchange` | The market exchange symbol or identifier associated with the company group. |
| `exchanges[].count` | The number of company records listed under the specified exchange. |
| `last_modified` | The HTTP Last-Modified timestamp returned by the SEC server in RFC 1123 format. |
| `size_bytes` | The uncompressed size of the company tickers exchange file, measured in bytes. |
| `bulk_submissions.last_modified` | The ISO 8601 UTC timestamp indicating when the bulk submissions archive was last modified. |
| `bulk_submissions.size_bytes` | The total size of the SEC bulk submissions zip archive in bytes. |

### Notes

- This endpoint takes an empty JSON object `{}` as its request body and returns a single status object.
- The `publication_id` matches `content_hash` and can be passed to [sec-edgar/companies-list](/apis/sec-edgar/companies-list) to ensure data consistency during bulk pagination.
- The `bulk_submissions` object provides header inspection only; it does not trigger a download of the target ZIP file.
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/companies-status.json`](../../../catalog/models/sec-edgar/companies-status.json) · Store page: https://www.sandbase.ai/model/sec-edgar/companies-status
