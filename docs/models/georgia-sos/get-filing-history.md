# Georgia Corporations Get Filing History API: pricing, parameters and code examples

`georgia-sos/get-filing-history` · data API · Georgia Secretary of State · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

With a business_id from search_businesses, to list an entity's filings and annual registrations.

## Pricing

- **$0.01 per call** (USD)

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

Filing history of one entity (POST /BusinessSearch/BusinessFilings for page 1, the /BusinessSearch/BusinessFiling pager for later pages), 25 filings per page, oldest first as the site orders them: display filing number, filing date and time, effective date, filing type (e.g. Business Formation, Annual Registration (2020), Survivor) and whether the site offers a document link. The documents themselves (FilingDocuments / DownloadFile) are gated behind the site's search session and are not retrieved. An unknown business_id is reported as not_found (the site renders an empty grid for it, so an empty page 1 is re-checked against the entity record).

### When to use

With a business_id from search_businesses, to list an entity's filings and annual registrations.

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

### Notes

- Data comes from Georgia Corporations through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/georgia-sos/get-filing-history.json`](../../../catalog/models/georgia-sos/get-filing-history.json) · Store page: https://www.sandbase.ai/model/georgia-sos/get-filing-history
