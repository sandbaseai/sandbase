# Companies House Psc Status API: pricing, parameters and code examples

`companies-house/psc-status` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Before loading or refreshing a copy of the whole PSC register, to learn which daily snapshot is current, fetch its part files elsewhere and check the totals.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/psc-status"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/psc-status', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("companies-house/psc-status", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "companies-house/psc-status", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/companies-house/psc-status` with the body above minus `model`.

## Details

PSC bulk snapshot version check (source/status) from download.companieshouse.gov.uk/en_pscdata.html: the snapshot date, the single-file snapshot and the N numbered parts with Content-Length, ETag and Last-Modified (HEAD), and the register totals (persons_of_significant_control_count, statements_count, exemptions_count, generated_at) read from the last line of the last part, which is downloaded and inflated. Parts 1 to N-1 (31 to 80 MB compressed, hundreds of MB inflated) and the 2.5 GB single file are beyond what one call may fetch and hold, so their URLs and validators are the hand-off; they are never downloaded. publication_id is <snapshot_date>:<last part ETag>.

### When to use

Before loading or refreshing a copy of the whole PSC register, to learn which daily snapshot is current, fetch its part files elsewhere and check the totals. Per-company PSC reads stay on persons_with_significant_control.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/psc-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "full_snapshot": {
    "etag": "c6bf84a64ba02ce3c71a7ea8c0778604-320",
    "file_url": "https://download.companieshouse.gov.uk/persons-with-significant-control-snapshot-2026-12-12.zip",
    "last_modified": "Sat, 12 Dec 2026 07:28:24 GMT",
    "size_bytes": 2682181219
  },
  "generated_at": "2026-12-12T07:11:38Z",
  "latest_part": {
    "entry_name": "psc-snapshot-2026-12-12_33of33.txt",
    "etag": "9e781370cf4a34e7ee092516a8996113-2",
    "file_url": "https://download.companieshouse.gov.uk/psc-snapshot-2026-12-12_33of33.zip",
    "index": 33,
    "last_modified": "Sat, 12 Dec 2026 07:28:23 GMT",
    "record_count": 249152,
    "size_bytes": 16395248,
    "uncompressed_bytes": 86730063
  },
  "observed_at_ms": 1797128937035,
  "page_last_updated": "12/12/2026 07:28hrs",
  "part_count": 33,
  "parts": [
    {
      "etag": "b8f8b7065cb58c3bc8570f82ca86fdb3-11",
      "file_url": "https://download.companieshouse.gov.uk/psc-snapshot-2026-12-12_1of33.zip",
      "index": 1,
      "last_modified": "Sat, 12 Dec 2026 07:21:09 GMT",
      "size_bytes": 86635945
    }
  ],
  "publication_id": "2026-12-12:9e781370cf4a34e7ee092516a8996113-2",
  "retrieved_at": "2026-12-13T02:28:57Z",
  "snapshot_date": "2026-12-12",
  "source_url": "https://download.companieshouse.gov.uk/en_pscdata.html",
  "totals": {
    "exemptions_count": 109,
    "generated_at": "2026-12-12T07:11:38Z",
    "persons_of_significant_control_count": 15306484,
    "statements_count": 942559
  }
}
```

### Notes

- Data comes from Companies House through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/psc-status.json`](../../../catalog/models/companies-house/psc-status.json) · Store page: https://www.sandbase.ai/model/companies-house/psc-status
