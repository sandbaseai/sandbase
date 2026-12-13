# Companies House Psc Latest Part API: pricing, parameters and code examples

`companies-house/psc-latest-part` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To collect the statements, exemptions and late PSC filings in the latest daily snapshot part.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/psc-latest-part"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/psc-latest-part', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("companies-house/psc-latest-part", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "companies-house/psc-latest-part", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/companies-house/psc-latest-part` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Records per page, default 250.  |
| `cursor` | string |  | next_cursor from a previous page (<offset>@<publication_id>). A cursor issued for an earlier publication fails with invalid_input, issue code publication_changed: restart without a cursor.  |

## Details

Records (records/list) of the last PSC snapshot part only, which carries PSC statements, exemptions and late filings: paged JSON-lines records with the totals line skipped. Each page re-downloads the part (about 5 MB) and checks its ETag against the cursor; a cursor issued for an earlier publication fails with invalid_input at /cursor, issue code publication_changed. PSC records follow persons_with_significant_control (name, kind, notified_on, ceased_on, registration_number, nature_of_control with a derived percentage band); dates of birth keep month and year only, and usual residential addresses and identity verification details are never returned.

### When to use

To collect the statements, exemptions and late PSC filings in the latest daily snapshot part. The other parts are hand-offs listed by psc_status.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/psc-latest-part" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | next_cursor from a previous page (<offset>@<publication_id>). A cursor issued for an earlier publication fails with invalid_input, issue code publication_changed: restart without a cursor. |
| `limit` | number | No | Records per page, default 250. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "etag": "9e781370cf4a34e7ee092516a8996113-2",
  "generated_at": "2026-12-12T07:11:38Z",
  "last_modified": "Sat, 12 Dec 2026 07:28:23 GMT",
  "next_cursor": "250@2026-12-12:9e781370cf4a34e7ee092516a8996113-2",
  "observed_at_ms": 1797128935637,
  "offset": 0,
  "part_count": 33,
  "part_index": 33,
  "publication_id": "2026-12-12:9e781370cf4a34e7ee092516a8996113-2",
  "records": [
    {
      "ceased_on": "2024-12-01",
      "company_number": "OE008213",
      "etag": "d2151bb2c39459c4f08a5acb75aee92d6bc5aa92",
      "linked_psc_name": null,
      "notified_on": "2023-12-01",
      "publication_id": "2026-12-12:9e781370cf4a34e7ee092516a8996113-2",
      "record_type": "statement",
      "restrictions_notice_withdrawal_reason": null,
      "retrieved_at": "2026-12-13T02:28:55Z",
      "source_kind": "persons-with-significant-control-statement",
      "source_record_id": "/company/OE008213/persons-with-significant-control-statements/o3z3WD-ON7dKZh6LzWMY__CTVDE",
      "source_url": "https://download.companieshouse.gov.uk/psc-snapshot-2026-12-12_33of33.zip",
      "statement": "all-beneficial-owners-identified"
    }
  ],
  "retrieved_at": "2026-12-13T02:28:55Z",
  "returned": 250,
  "size_bytes": 16395248,
  "snapshot_date": "2026-12-12",
  "source_url": "https://download.companieshouse.gov.uk/psc-snapshot-2026-12-12_33of33.zip",
  "total_records": 249152
}
```

### Notes

- Data comes from Companies House through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/psc-latest-part.json`](../../../catalog/models/companies-house/psc-latest-part.json) · Store page: https://www.sandbase.ai/model/companies-house/psc-latest-part
