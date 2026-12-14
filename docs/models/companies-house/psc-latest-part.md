# Companies House Psc Latest Part API: pricing, parameters and code examples

`companies-house/psc-latest-part` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To collect the statements, exemptions and late PSC filings in the latest daily snapshot part.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API retrieves paginated records from the final partition of the latest Persons with Significant Control (PSC) snapshot, covering PSC statements, exemptions, and late filings. Requests accept an optional pagination cursor and an optional page limit. It provides access to bulk status changes without requiring a full archive download.

### Use cases

- Monitor newly filed PSC statements such as beneficial ownership declarations across registered entities.
- Identify companies that have recently applied or reported statutory PSC exemptions.
- Ingest late-filed control notifications and cessation updates into an internal compliance database.
- Audit historical cessation dates on corporate control statements for overseas entities.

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

### Response fields

| Field | Meaning |
|---|---|
| `next_cursor` | Pagination token formatted as <offset>@<publication_id> to pass into the subsequent request. |
| `publication_id` | Identifier combining the snapshot date and publication ETag for the current release. |
| `total_records` | Total count of records contained within this snapshot partition. |
| `records[].company_number` | The registration number of the company associated with the PSC record. |
| `records[].record_type` | Classification of the entry, such as statement or individual PSC entry. |
| `records[].statement` | The standard PSC statement key describing the company's status, such as all-beneficial-owners-identified. |
| `records[].notified_on` | The date the statement or PSC status came into effect, in YYYY-MM-DD format. |
| `records[].ceased_on` | The date the statement or PSC status ceased, in YYYY-MM-DD format, or null if still active. |
| `records[].source_record_id` | The Companies House registry URI path corresponding to this specific statement. |

### Notes

- Pagination is controlled using the `cursor` parameter; if a new daily publication is issued during pagination, an existing cursor will fail with an `invalid_input` error and code `publication_changed`.
- Results default to 250 records per page and can be adjusted using the `limit` query parameter.
- For earlier snapshot parts, consult [companies-house/psc-status](/apis/companies-house/psc-status), or look up specific company entities directly using [companies-house/persons-with-significant-control](/apis/companies-house/persons-with-significant-control).
- Data comes from Companies House and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/psc-latest-part.json`](../../../catalog/models/companies-house/psc-latest-part.json) · Store page: https://www.sandbase.ai/model/companies-house/psc-latest-part
