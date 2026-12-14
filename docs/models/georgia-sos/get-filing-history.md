# Georgia Corporations Get Filing History API: pricing, parameters and code examples

`georgia-sos/get-filing-history` · data API · Georgia Secretary of State · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

With a business_id from search_businesses, to list an entity's filings and annual registrations.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "georgia-sos/get-filing-history", "business_id": "567669"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('georgia-sos/get-filing-history', {'business_id': '567669'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("georgia-sos/get-filing-history", {
  "business_id": "567669"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "georgia-sos/get-filing-history", sandbase.Params{
	"business_id": "567669",
})
```

Same call via the path form: `POST /v1/api/georgia-sos/get-filing-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page of 25 filings.  |
| `business_id` | string | yes | The site's internal numeric business id from search_businesses. Pattern: ^[0-9]{1,12}$.  |

## Details

The Georgia Corporations Get Filing History API returns the chronological list of public corporate filings and annual registrations for an entity registered in Georgia. It requires an internal numeric entity identifier (`business_id`) and accepts an optional page number. Results include filing numbers, filing types, effective dates, and flags indicating document availability.

### Use cases

- Auditing an entity's corporate history from initial formation through subsequent amendments or mergers.
- Verifying whether an organization has consistently filed its mandatory annual registrations across consecutive years.
- Identifying state filing reference numbers needed to request certified copies of legal records.
- Checking whether downloadable document files are associated with specific historical filings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/georgia-sos/get-filing-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"business_id": "567669"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `business_id` | string | Yes | The site's internal numeric business id from search_businesses. Pattern: ^[0-9]{1,12}$. |
| `page` | number | No | 1-based page of 25 filings. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "business_id": "567669",
  "filings": [
    {
      "effective_date": null,
      "filed_at": "1967-05-10T00:00:00",
      "filing_no": "769727",
      "filing_number": "00769727",
      "filing_type": "Business Formation",
      "has_document_link": true
    }
  ],
  "observed_at_ms": 1797167796156,
  "page": 1,
  "source_url": "https://ecorp.sos.ga.gov/BusinessSearch/BusinessFilings",
  "total_pages": 2,
  "total_records": 33
}
```

### Response fields

| Field | Meaning |
|---|---|
| `business_id` | Internal numeric identifier for the business entity assigned by the Georgia Secretary of State. |
| `filings[].filing_number` | Padded alphanumeric filing identification number assigned to the document. |
| `filings[].filing_no` | Raw unpadded filing identifier. |
| `filings[].filing_type` | Category or description of the filing, such as 'Business Formation' or 'Annual Registration (YYYY)'. |
| `filings[].filed_at` | ISO 8601 timestamp recording when the filing was submitted. |
| `filings[].effective_date` | Legal effective date of the filing formatted as YYYY-MM-DD, or null if none is specified. |
| `filings[].has_document_link` | Boolean indicating whether the state portal associates a downloadable document with this filing. |
| `page` | Current 1-based page number of the returned results. |
| `total_records` | Total count of filing records available for the entity. |
| `total_pages` | Total number of pages calculated at 25 filings per page. |

### Notes

- Obtain the required `business_id` using [georgia-sos/search-businesses](/apis/georgia-sos/search-businesses) or [georgia-sos/get-business](/apis/georgia-sos/get-business).
- Results return up to 25 records per page, sorted in ascending chronological order (oldest filings first).
- The API reports whether a document link exists via `has_document_link`, but does not download or return the underlying file contents.
- Providing an unknown or invalid `business_id` results in a not found response.
- Data comes from Georgia Corporations and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/georgia-sos/get-filing-history.json`](../../../catalog/models/georgia-sos/get-filing-history.json) · Store page: https://www.sandbase.ai/model/georgia-sos/get-filing-history
