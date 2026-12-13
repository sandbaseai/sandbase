# SEC EDGAR Companies Status API: pricing, parameters and code examples

`sec-edgar/companies-status` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Before a bulk run of companies_list, or to detect that the ticker index changed.

## Pricing

- **$0.01 per call** (USD)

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

Version check of the companies source: fetches company_tickers_exchange.json (about 10,400 ticker rows, 8,000 CIKs), returns its Last-Modified, size, SHA-256 (the publisher posts no hash or ETag; this hash is the publication_id companies_list pins) and record counts, plus the headers of the bulk submissions.zip as a hand-off (never downloaded).

### When to use

Before a bulk run of companies_list, or to detect that the ticker index changed.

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

### Notes

- Data comes from SEC EDGAR through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/companies-status.json`](../../../catalog/models/sec-edgar/companies-status.json) · Store page: https://www.sandbase.ai/model/sec-edgar/companies-status
