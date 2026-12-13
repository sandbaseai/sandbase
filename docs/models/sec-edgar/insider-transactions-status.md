# SEC EDGAR Insider Transactions Status API: pricing, parameters and code examples

`sec-edgar/insider-transactions-status` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To learn which quarters exist and whether a quarter was re-posted before insider_transactions_list, or to hand the file URL to a downstream that reads the ZIP itself.

## Pricing

- **$0.01 per call** (USD)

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

Version check of one quarterly insider transactions data set (Forms 3/4/5, YYYYqN_form345.zip): the ZIP URL as linked on the SEC's data-sets page (never templated; the path moved in 2026Q2), Last-Modified, Content-Length and the publication id derived from them, plus every quarter the page offers. With include_hash the ZIP (8 to 15 MB) is downloaded for its SHA-256, table list and SUBMISSION row count. Without a quarter, the newest.

### When to use

To learn which quarters exist and whether a quarter was re-posted before insider_transactions_list, or to hand the file URL to a downstream that reads the ZIP itself.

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

### Notes

- Data comes from SEC EDGAR through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/insider-transactions-status.json`](../../../catalog/models/sec-edgar/insider-transactions-status.json) · Store page: https://www.sandbase.ai/model/sec-edgar/insider-transactions-status
